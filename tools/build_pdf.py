#!/usr/bin/env python3
"""REPORT.md + EVIDENCE.md → 인쇄용 단일 HTML (Chromium print-to-PDF 입력).

의존성 없음. 리포트에서 실제로 쓰는 마크다운 문법만 처리한다:
헤딩, 표, 굵게/기울임, 인라인코드, 링크, 인용, 목록, 수평선, 코드블록.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ── 증거 등급 배지: `[M]` `[T]` `[V]` `[E]` `[X]` 및 `[E-12]` 같은 참조 ──
GRADE_CLASS = {"M": "m", "T": "t", "V": "v", "E": "e", "X": "x"}


def inline(text: str) -> str:
    """인라인 마크다운 → HTML. 코드 스팬을 먼저 떼어내 내부가 변형되지 않게 한다."""
    spans: list[str] = []

    def stash(m: re.Match) -> str:
        spans.append(m.group(1))
        return f"\x00{len(spans) - 1}\x00"

    text = re.sub(r"`([^`]+)`", stash, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)",
                  r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"~~([^~]+)~~", r"<del>\1</del>", text)

    def unstash(m: re.Match) -> str:
        raw = spans[int(m.group(1))]
        esc = html.escape(raw, quote=False)
        # 증거 등급 표기를 배지로
        g = re.fullmatch(r"\[([MTVEX])\]", raw)
        if g:
            return f'<span class="g g-{GRADE_CLASS[g.group(1)]}">{g.group(1)}</span>'
        ref = re.fullmatch(r"\[([EXC])-[\d,\s\w-]+\]", raw)
        if ref:
            return f'<span class="ref">{esc}</span>'
        return f"<code>{esc}</code>"

    return re.sub(r"\x00(\d+)\x00", unstash, text)


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def convert(md: str, idprefix: str) -> tuple[str, list[tuple[int, str, str]]]:
    """마크다운 → HTML 본문과 목차 항목 리스트를 반환."""
    out: list[str] = []
    toc: list[tuple[int, str, str]] = []
    lines = md.split("\n")
    i = 0
    n = len(lines)
    slug_n = 0

    while i < n:
        ln = lines[i]

        # 코드블록
        if ln.startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].startswith("```"):
                buf.append(html.escape(lines[i], quote=False))
                i += 1
            i += 1
            out.append("<pre><code>" + "\n".join(buf) + "</code></pre>")
            continue

        # 표
        if ln.strip().startswith("|") and i + 1 < n and re.match(
                r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            head = split_row(ln)
            aligns = []
            for spec in split_row(lines[i + 1]):
                if spec.startswith(":") and spec.endswith(":"):
                    aligns.append("center")
                elif spec.endswith(":"):
                    aligns.append("right")
                else:
                    aligns.append("left")
            i += 2
            body = []
            while i < n and lines[i].strip().startswith("|"):
                body.append(split_row(lines[i]))
                i += 1
            t = ['<div class="tw"><table><thead><tr>']
            for k, c in enumerate(head):
                a = aligns[k] if k < len(aligns) else "left"
                t.append(f'<th style="text-align:{a}">{inline(c)}</th>')
            t.append("</tr></thead><tbody>")
            for row in body:
                t.append("<tr>")
                for k, c in enumerate(row):
                    a = aligns[k] if k < len(aligns) else "left"
                    t.append(f'<td style="text-align:{a}">{inline(c)}</td>')
                t.append("</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue

        # 헤딩
        h = re.match(r"^(#{1,6})\s+(.*)$", ln)
        if h:
            lvl = len(h.group(1))
            txt = h.group(2).strip()
            slug_n += 1
            sid = f"{idprefix}{slug_n}"
            if lvl <= 3:
                toc.append((lvl, re.sub(r"[*`]", "", txt), sid))
            cls = ' class="brk"' if lvl <= 2 else ""
            out.append(f'<h{lvl} id="{sid}"{cls}>{inline(txt)}</h{lvl}>')
            i += 1
            continue

        # 수평선
        if re.match(r"^\s*---+\s*$", ln):
            out.append('<hr>')
            i += 1
            continue

        # 인용
        if ln.startswith(">"):
            buf = []
            while i < n and lines[i].startswith(">"):
                buf.append(lines[i].lstrip(">").strip())
                i += 1
            paras = "\n".join(buf).split("\n\n")
            inner = "".join(
                f"<p>{inline(p.replace(chr(10), ' '))}</p>" for p in paras if p.strip())
            out.append(f"<blockquote>{inner}</blockquote>")
            continue

        # 목록
        lm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", ln)
        if lm:
            ordered = bool(re.match(r"^\d+\.$", lm.group(2)))
            tag = "ol" if ordered else "ul"
            items = []
            while i < n:
                m2 = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i])
                if not m2:
                    # 목록 항목의 이어지는 줄
                    if items and lines[i].startswith("  ") and lines[i].strip():
                        items[-1] += " " + lines[i].strip()
                        i += 1
                        continue
                    break
                items.append(m2.group(3))
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items)
                       + f"</{tag}>")
            continue

        # 빈 줄
        if not ln.strip():
            i += 1
            continue

        # 문단
        buf = [ln]
        i += 1
        while i < n and lines[i].strip() and not re.match(
                r"^(#{1,6}\s|\s*[-*]\s|\s*\d+\.\s|>|\||```|\s*---+\s*$)", lines[i]):
            buf.append(lines[i])
            i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")

    return "\n".join(out), toc


def stack_figure() -> str:
    """적층 구조 단면도 — 인쇄용 (아티팩트 V7의 흑백 친화 버전)."""
    cols = [
        ("일반 Mini LED", "색변환 · 본류", [
            ("LCD 패널", ""), ("QD 색변환 필름", "ours"),
            ("확산·프리즘 필름", "ours"), ("청색 Mini LED 어레이", "oursb")],
         "백라이트 ✓ · 필름 ✓", "conv"),
        ("TCL SQD-miniLED", "색변환 · 고도화", [
            ("LCD 패널", ""), ("Super QD 색변환 필름", "ours"),
            ("확산·프리즘 필름", "ours"), ("청색 Mini LED 어레이", "oursb")],
         "백라이트 ✓ · 필름 ✓✓", "conv"),
        ("RGB Mini LED", "직접발광 100–400μm", [
            ("LCD 패널", ""), ("QD 색변환 필름", "gone"),
            ("혼색·균일도 계층 ?", "q"), ("RGB LED 어레이", "oursb")],
         "백라이트 ✓✓ · 필름 0", "rgb"),
        ("Samsung Micro RGB", "직접발광 &lt;100μm", [
            ("LCD 패널", ""), ("QD 색변환 필름", "gone"),
            ("혼색·균일도 계층 ?", "q"), ("Micro RGB 어레이", "oursb")],
         "백라이트 ✓✓ · 필름 0", "rgb"),
        ("OLED · MicroLED", "자발광", [
            ("자발광 픽셀", "emis"), ("백라이트 없음", "gone"),
            ("광학필름 없음", "gone")],
         "우리 함량 0", "zero"),
    ]
    parts = ['<figure class="fig"><figcaption class="fig-cap">'
             '<strong>그림 1.</strong> 구조별 적층 단면과 우리 부품의 위치 — '
             '아래에서 위로 = 광원에서 화면 방향. 점선 취소선 = 구조적으로 제거되는 계층'
             '</figcaption><div class="stacks">']
    for name, tag, layers, foot, fc in cols:
        parts.append('<div class="stk">')
        parts.append(f'<div class="stk-n">{name}</div><div class="stk-t">{tag}</div>')
        parts.append('<div class="lys">')
        for label, cls in layers:
            parts.append(f'<div class="ly {cls}">{label}</div>')
        parts.append("</div>")
        parts.append(f'<div class="stk-f f-{fc}">{foot}</div>')
        parts.append("</div>")
    parts.append("</div></figure>")
    return "".join(parts)


def bar_figure() -> str:
    """주장 대 실측 — 인쇄용."""
    rows = [
        ("제조사 주장", "V", 10000, 91.5, "claim"),
        ("초단시간 소면적 부스트", "M", 10900, 100, ""),
        ("HDR 10% 윈도우", "M", 5369, 49.3, ""),
        ("고유 지속 피크", "M", 4500, 41.3, ""),
        ("HDR 100% 풀필드", "M", 904, 8.3, ""),
    ]
    p = ['<figure class="fig"><figcaption class="fig-cap">'
         '<strong>그림 2.</strong> TCL X11L — 주장 대 실측 피크 휘도 (단위 nits). '
         '다섯 값 모두 사실이며 측정 조건만 다르다'
         '</figcaption><div class="bars">']
    for lab, g, val, pct, cls in rows:
        p.append(
            f'<div class="brow"><div class="blab">{lab} '
            f'<span class="g g-{GRADE_CLASS[g]}">{g}</span></div>'
            f'<div class="btrk"><div class="bfil {cls}" style="width:{pct}%"></div></div>'
            f'<div class="bval">{val:,}</div></div>')
    p.append("</div></figure>")
    return p


def traj_figure() -> str:
    rows = [
        ("Mini LED", "색변환 유지 · 우리 함량 최대", 60, 100,
         "18.0 → 30.0 · +12.0 순증", "conv"),
        ("RGB LED", "필름 함량 0", 3.7, 23.7,
         "1.1 → 7.1 · +6.0 순증 · 전체의 3.6%", "rgb"),
        ("OLED", "우리 함량 0", 23, 23,
         "6.9 → 6.9 · 순증 0 · 점유율 9%로 하락", "emis"),
    ]
    p = ['<figure class="fig"><figcaption class="fig-cap">'
         '<strong>그림 3.</strong> 구조별 출하 궤적 2026 → 2030 (단위 백만 대). '
         '진한 구간 = 2026년, 연한 연장 = 2030년까지의 증가분 · Omdia 2026-06'
         '</figcaption><div class="trajs">']
    for name, sub, a, b, note, c in rows:
        p.append(
            f'<div class="trow"><div class="tname">{name}<small>{sub}</small></div>'
            f'<div class="tplot"><div class="tb tb-{c} ghost" style="width:{b}%"></div>'
            f'<div class="tb tb-{c}" style="width:{a}%"></div>'
            f'<div class="tnote">{note}</div></div></div>')
    p.append("</div></figure>")
    return "".join(p)


CSS = """
@page { size:A4; margin:19mm 17mm 21mm; }
@page :first { margin:0; }
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact; print-color-adjust:exact}
body{
  margin:0; font-family:"Noto Sans KR","DejaVu Sans",sans-serif;
  font-size:9.6pt; line-height:1.62; color:#1B1E24; background:#fff;
  word-break:keep-all; overflow-wrap:anywhere;
}
:root{
  --conv:#B26F1E; --rgb:#4356C4; --emis:#95436180; --emisc:#954361;
  --zero:#B03740; --rule:#D6D9DF; --muted:#666D7A; --soft:#F4F5F7;
}

/* ── 표지 ── */
.cover{
  height:297mm; padding:34mm 24mm 22mm; display:flex; flex-direction:column;
  page-break-after:always; border-top:9mm solid #1B1E24;
}
.cover .kicker{font-size:8.5pt; letter-spacing:.19em; color:var(--muted); font-weight:700; text-transform:uppercase}
.cover h1{font-size:27pt; line-height:1.28; margin:15mm 0 0; font-weight:700; letter-spacing:-.02em}
.cover .sub{font-size:11.5pt; line-height:1.6; color:#3C424E; margin-top:9mm; max-width:132mm}
.cover .spacer{flex:1}
.cover .facts{border-top:1px solid var(--rule); padding-top:6mm; display:grid; grid-template-columns:1fr 1fr; gap:4mm 10mm; font-size:8.8pt}
.cover .facts b{display:block; font-size:7.6pt; letter-spacing:.1em; color:var(--muted); text-transform:uppercase; margin-bottom:1mm}

/* ── 목차 ── */
.toc{page-break-after:always}
.toc h2{font-size:15pt; margin:0 0 6mm; padding-bottom:3mm; border-bottom:2px solid #1B1E24}
.toc ol{list-style:none; padding:0; margin:0; column-count:2; column-gap:9mm; column-fill:auto}
.toc li{display:flex; align-items:baseline; gap:1.5mm; padding:.7mm 0; font-size:8.4pt;
        break-inside:avoid; -webkit-column-break-inside:avoid}
.toc li.l1{font-weight:700; margin-top:2.6mm; font-size:9.2pt}
.toc li.l2{font-weight:700; margin-top:2.2mm; font-size:8.8pt}
.toc li.l3{padding-left:4.5mm; color:#414753; font-size:8.1pt}
.toc .dots{flex:1; border-bottom:1px dotted #C2C7D0; transform:translateY(-2px); min-width:3mm}
.toc a{color:inherit; text-decoration:none}
.toc .apxline{font-weight:700; margin-top:3.4mm; font-size:9.2pt; padding-top:2mm; border-top:1px solid var(--rule)}

/* ── 본문 ── */
h1,h2,h3,h4{line-height:1.34; margin:0 0 2.6mm; font-weight:700; letter-spacing:-.01em}
h1{font-size:17pt; margin-top:0; padding-bottom:2.6mm; border-bottom:2px solid #1B1E24}
h2{font-size:13.2pt; margin-top:9mm; padding-bottom:1.8mm; border-bottom:1px solid var(--rule)}
h3{font-size:10.8pt; margin-top:6.5mm}
h4{font-size:9.9pt; margin-top:5mm; color:#333944}
h1.brk{page-break-before:always}
h2,h3,h4{page-break-after:avoid}
p{margin:0 0 2.7mm; text-align:justify}
strong{font-weight:700; color:#0E1116}
a{color:#2C4CB0; text-decoration:none; word-break:break-all}
hr{border:none; border-top:1px solid var(--rule); margin:6mm 0}
ul,ol{margin:0 0 3mm; padding-left:5.5mm}
li{margin-bottom:1.2mm}
blockquote{
  margin:3.4mm 0; padding:2.8mm 4mm; background:var(--soft);
  border-left:2.5pt solid var(--rgb); page-break-inside:avoid;
}
blockquote p{margin:0 0 1.6mm; text-align:left}
blockquote p:last-child{margin:0}
pre{background:var(--soft); padding:3mm; font-size:8.2pt; overflow:hidden; white-space:pre-wrap; border-radius:1mm}
code{font-family:"DejaVu Sans Mono",monospace; font-size:8.5pt; background:var(--soft); padding:.3mm 1mm; border-radius:.8mm}

/* 증거 등급 배지 */
.g{
  display:inline-block; font-size:7.2pt; font-weight:700; padding:.2mm 1.3mm;
  border:.6pt solid currentColor; border-radius:.9mm; vertical-align:.6mm; line-height:1.5;
}
.g-m{color:var(--conv)} .g-t{color:#3B6E4A} .g-v{color:var(--zero)}
.g-e{color:var(--muted)} .g-x{color:var(--zero)}
.ref{font-size:7.6pt; color:var(--muted); font-family:"DejaVu Sans Mono",monospace; white-space:nowrap}

/* 표 */
.tw{margin:3.2mm 0; page-break-inside:auto}
table{border-collapse:collapse; width:100%; font-size:8.5pt}
th,td{border:.5pt solid var(--rule); padding:1.5mm 2mm; vertical-align:top; line-height:1.48}
th{background:#EDEFF3; font-weight:700; font-size:8pt}
tr{page-break-inside:avoid}
thead{display:table-header-group}

/* 그림 공통 */
.fig{margin:5mm 0; padding:4mm; border:.5pt solid var(--rule); border-radius:1.4mm; page-break-inside:avoid}
.fig-cap{font-size:8.3pt; color:#3C424E; margin-bottom:3.4mm; line-height:1.5}

/* 적층 단면도 */
.stacks{display:grid; grid-template-columns:repeat(5,1fr); gap:2mm}
.stk-n{font-size:8pt; font-weight:700; line-height:1.32; min-height:2.7em}
.stk-t{font-size:7pt; color:var(--muted); margin-bottom:1.6mm}
.lys{display:flex; flex-direction:column; gap:.7mm}
.ly{font-size:6.9pt; padding:1.4mm 1.2mm; background:#EFF1F4; border:.5pt solid transparent; line-height:1.28; border-radius:.6mm}
.ly.ours{background:#FBF2E3; border-color:var(--conv); font-weight:700}
.ly.oursb{background:#ECEEFA; border-color:var(--rgb); font-weight:700}
.ly.q{background:#fff; border:.5pt dotted var(--rgb); color:var(--rgb)}
.ly.gone{background:#fff; border:.5pt dashed var(--zero); color:var(--zero); text-decoration:line-through; font-weight:600}
.ly.emis{background:#F7EDF1; border-color:var(--emisc); font-weight:700}
.stk-f{margin-top:1.8mm; padding-top:1.2mm; border-top:.5pt solid var(--rule); font-size:7pt; font-weight:700}
.f-conv{color:var(--conv)} .f-rgb{color:var(--rgb)} .f-zero{color:var(--zero)}

/* 막대 */
.bars{display:flex; flex-direction:column; gap:1.9mm}
.brow{display:grid; grid-template-columns:46mm 1fr 15mm; gap:2.6mm; align-items:center}
.blab{font-size:7.9pt; text-align:right; line-height:1.3}
.btrk{background:#EFF1F4; height:4.6mm; border-radius:.6mm; overflow:hidden}
.bfil{height:100%; background:var(--conv)}
.bfil.claim{background:var(--zero)}
.bval{font-size:8.2pt; font-weight:700; text-align:right; font-family:"DejaVu Sans Mono",monospace}

/* 궤적 */
.trajs{display:flex; flex-direction:column; gap:3.4mm}
.trow{display:grid; grid-template-columns:34mm 1fr; gap:3mm; align-items:center}
.tname{font-size:8.4pt; font-weight:700; line-height:1.3}
.tname small{display:block; font-weight:400; color:var(--muted); font-size:7.1pt}
.tplot{position:relative; height:10mm}
.tb{position:absolute; top:1.4mm; height:3.6mm; border-radius:.6mm}
.tb.ghost{opacity:.3}
.tb-conv{background:var(--conv)} .tb-rgb{background:var(--rgb)} .tb-emis{background:var(--emisc)}
.tnote{position:absolute; top:6mm; font-size:7.3pt; color:#414753; font-family:"DejaVu Sans Mono",monospace}

.apx{page-break-before:always}
"""


def build() -> str:
    report = (ROOT / "REPORT.md").read_text(encoding="utf-8")
    evidence = (ROOT / "EVIDENCE.md").read_text(encoding="utf-8")

    # 리포트 상단 메타 줄은 표지로 옮기므로 본문에서 제거
    report = re.sub(r"^# .*\n+\*\*조사 기준일\*\*.*\n", "", report, count=1)
    evidence = re.sub(r"^# .*\n", "", evidence, count=1)

    rep_html, rep_toc = convert(report, "r")
    evi_html, evi_toc = convert(evidence, "e")

    # 그림 삽입 — 해당 절 헤딩 바로 뒤에. 절 번호로 매칭하고 누락 시 즉시 실패시킨다.
    for sec, fig in (("I-1", stack_figure()),
                     ("I-4", "".join(bar_figure())),
                     ("IV-3", traj_figure())):
        pat = re.compile(r'(<h3 id="r\d+">' + re.escape(sec) + r'\.[^<]*</h3>)')
        m = pat.search(rep_html)
        if not m:
            raise SystemExit(f"그림 삽입 실패: {sec} 절 헤딩을 찾지 못했습니다")
        rep_html = rep_html[:m.end()] + fig + rep_html[m.end():]

    def toc_html(entries, max_level=3):
        out = []
        for lvl, txt, sid in entries:
            if lvl == 1 or lvl > max_level:
                continue
            out.append(f'<li class="l{lvl}"><a href="#{sid}">{html.escape(txt)}</a>'
                       f'<span class="dots"></span></li>')
        return "".join(out)

    return f"""<!doctype html><html lang="ko"><head><meta charset="utf-8">
<title>TV 기술 경쟁력 조사 — 백라이트·광학필름 관점</title><style>{CSS}</style></head><body>

<section class="cover">
  <div class="kicker">2026 경쟁 기술 분석 · 백라이트 &amp; 광학필름</div>
  <h1>업계는 두 노선으로 갈렸고,<br>그 분기가 우리 두 사업을<br>정반대로 움직인다</h1>
  <div class="sub">
    RGB 직접발광은 색변환 필름을 <strong>구조적으로 제거</strong>한다.
    TCL의 SQD만이 색변환을 유지·고도화한다.<br><br>
    2026년 글로벌 TV 브랜드의 기술 홍보 포인트를 적층 구조 수준으로 분해하고,
    무엇이 실제 판매로 이어지는지를 검증 가능한 근거로만 판정한 뒤,
    백라이트·광학필름 공급사가 집중할 기술을 정리한다.
  </div>
  <div class="spacer"></div>
  <div class="facts">
    <div><b>조사 기준일</b>2026년 7월 28일</div>
    <div><b>분석 관점</b>백라이트(Mini/RGB LED) · 광학필름 공급사</div>
    <div><b>증거 규율</b>제조사 주장은 결론 근거에서 배제 · 확인 불가 항목 9건 공백 명시</div>
    <div><b>구성</b>본문 Part I–VII · 쟁점 8건 토론 · 부록 증거 등록부</div>
  </div>
</section>

<section class="toc">
  <h2>목차</h2>
  <ol>{toc_html(rep_toc)}
  <li class="apxline"><a href="#evi">부록. 증거 등록부</a><span class="dots"></span></li>
  {toc_html(evi_toc, max_level=2)}</ol>
</section>

<main>{rep_html}</main>

<section class="apx">
  <h1 id="evi">부록. 증거 등록부</h1>
  <p>본 리포트의 모든 수치는 아래에 행으로 등록되어 있다. 여기에 행이 없는 수치는 본문에 등장하지 않는다.</p>
  {evi_html}
</section>

</body></html>"""


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / "report.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(), encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size:,} bytes)")
