# EVIDENCE.md — 출처 등록부

본 리포트의 **모든 수치**는 이 문서에 행으로 등록된다. 여기에 행이 없는 수치는 `REPORT.md`와 아티팩트에 등장할 수 없다.

조사 기준일: **2026-07-28**

---

## 증거 등급 정의

| 태그 | 의미 | 결론 사용 |
|---|---|---|
| `[M]` | **실측** — 독립 제3자가 측정 조건을 명시하고 측정 | 가능 |
| `[T]` | **조사기관 추적치** — Omdia, TrendForce, Counterpoint 등 | 가능 (기관·시점 병기 필수) |
| `[V]` | **제조사 주장** — 마케팅 수치, 미검증 | **불가** |
| `[E]` | **우리 추정** — 출처 없이 도출 | 가능 (반드시 `[E]` 표기) |
| `[X]` | **확인 실패** — 조사했으나 근거를 찾지 못함 | **불가** |

---

## 1. 기술 구조 (Part I)

| ID | 수치/주장 | 등급 | 출처 | 비고 |
|---|---|---|---|---|
| E-01 | Samsung Micro RGB = 100μm 미만 RGB LED 개별 발광, 색변환 불필요 | `[V]` | [Samsung Newsroom](https://news.samsung.com/global/samsung-launches-world-first-micro-rgb-setting-new-standard-for-premium-tv-technology), [Samsung US 가이드](https://www.samsung.com/us/tvs/tv-buying-guide/what-is-micro-rgb/) | 제조사 자체 설명 |
| E-02 | RGB Mini LED는 통상 100~400μm, Micro RGB는 100μm 미만 | `[V]` | [Trusted Reviews](https://www.trustedreviews.com/explainer/what-is-micro-rgb) | 크기 구간 구분 |
| E-03 | Sony True RGB = 수천 개 독립 제어 RGB LED, RGB Backlight Master Drive Pro, 색당 22-bit 구동 | `[V]` | [Sony/Residential Systems](https://www.residentialsystems.com/resources/sony-true-rgb-led-delivers-two-decades-of-advancement), [Audio Advice](https://www.audioadvice.com/blogs/expert-advice/sony-bravia-2026-true-rgb-overview) | |
| E-04 | Sony 주장: Bravia 9 II 색 볼륨이 초대 Bravia 9의 2배, Bravia 8 II OLED의 4배 | `[V]` | [What Hi-Fi?](https://www.whathifi.com/tv-home-cinema/televisions/sony-2026-tv-lineup-everything-you-need-to-know-about-the-new-bravia-tvs) | 측정 조건 미공개 |
| E-05 | **TCL SQD-miniLED = 청색 Mini LED + "Super QD" 색변환 유지.** RGB LED로 가지 않고 QD 성능 향상으로 BT.2020 100% 주장 | `[V]` | [FlatpanelsHD](https://www.flatpanelshd.com/news.php?subaction=showfull&id=1767625960), [HDTVTest](https://www.hdtvtest.co.uk/news/tcl-unveils-super-quantum-dot-mini-led-tv-flagship-for-2026) | **구조 확인은 신뢰 가능, 100% BT.2020은 주장** |
| E-06 | Mini LED 백라이트 표준 구조: 청색 LED → QD로 적·녹 변환 후 LCD 도달 | `[M]`/기술 서술 | [FlatpanelsHD](https://www.flatpanelshd.com/news.php?subaction=showfull&id=1767625960), [What Hi-Fi?](https://www.whathifi.com/tv-home-cinema/televisions/rgb-mini-led-all-you-need-to-know-about-the-tv-panel-tech-that-could-defeat-oled) | 물리 구조, 논쟁 없음 |
| E-07 | **RGB Mini LED는 QDEF(Quantum Dot Enhancement Film) 색변환 계층을 불필요하게 만든다** | 기술 서술 | [What Hi-Fi?](https://www.whathifi.com/tv-home-cinema/televisions/rgb-mini-led-all-you-need-to-know-about-the-tv-panel-tech-that-could-defeat-oled), [ecoustics](https://www.ecoustics.com/ask-an-expert/wtf/rgb-miniled/) | **본 리포트 핵심 전제** |
| E-08 | Hisense RGB MiniLED evo = **RGB + 시안(Cyan) 4원색 백라이트** (116UXS) | `[V]` | [FlatpanelsHD](https://www.flatpanelshd.com/news.php?subaction=showfull&id=1767637121), [Forbes](https://www.forbes.com/sites/johnarcher/2026/01/05/hisense-adds-ground-breaking-fourth-sub-pixel-color-to-new-rgb-miniled-and-microled-tvs/) | |
| E-09 | Hisense RGBY MicroLED = **황색 서브픽셀 추가**로 500~600nm 스펙트럼 공백 보정, 163" | `[V]` | [Hisense](https://www.hisense-usa.com/post/hisense-unveils-industry-first-rgby-microled-display-at-ces-2026), [Interesting Engineering](https://interestingengineering.com/ces-2026/hisense-rgb-miniled-rgby-microled-ces-2026) | 자발광 |
| E-10 | LG Hyper Radiant Color = Primary RGB Tandem 2.0 패널 + Brightness Booster Ultra, 일반 OLED 대비 3.9배 휘도 | `[V]` | [LG 보도자료](https://www.prnewswire.com/news-releases/lg-announces-pricing-and-availability-for-2026-flagship-tv-models-302704161.html), [LG](https://www.lg.com/content/lge/my/en/tv-soundbars/why-lg-oled-evo) | 자발광, 우리 함량 0 |
| E-11 | BOE RGBX = RGB Mini LED 백라이트 LCD, BT.2020 130% | `[T]` | [Omdia Display Dynamics 2026-05](https://omdia.tech.informa.com/om145336/display-dynamics--may-2026-boe-developed-the-rgbx-lcd-tv-with-rgb-mini-led-backlight-to-achieve-a-130-bt2020-color-gamut) | 초록만 확인 |
| E-12 | **RGB Mini LED의 색 헤일로(크로스토크): 인접 존 간 색 번짐으로 경계에 원치 않는 색조 발생. 헤일로 저감 조정은 백라이트 균일도를 해치고 열 관리 부담을 키움** | 기술 서술/`[M]` | [AVS Forum "The problem(s) with RGB mini-LED backlights"](https://www.avsforum.com/threads/the-problem-s-with-rgb-mini-led-backlights.3332203/), [MDPI Mini-LED Backlight: Advances and Future Perspectives](https://www.mdpi.com/2073-4352/14/11/922) | **G14b 핵심 근거. TCL 마케팅과 독립적으로 확인됨** |
| E-13 | LCD는 축외 25~30°부터 색포화·명암 저하. 일부 Mini LED 실측에서는 60° 이내 색편차가 육안 식별 불가 | `[M]` | [MDPI](https://www.mdpi.com/2076-3417/12/3/1239) | 노트북 패널 대상 연구 포함, TV 일반화 주의 |

---

## 2. 주장 대 실측 (Part I-6)

### TCL X11L (SQD-miniLED) — 주장 `[V]` 10,000 nits

| ID | 측정 조건 | 값 | 등급 | 출처 |
|---|---|---|---|---|
| E-20 | 제조사 주장 | 10,000 nits | `[V]` | [TCL](https://us.tcl.com/blogs/press-releases/tcl-unveils-x11l-series-sqd-mini-led-tv-at-ces-2026-delivering-ultimate-performance-with-an-all-new-level-of-accurate-color) |
| E-21 | 고유 지속 피크 | 약 4,500 nits | `[M]` | [FlatpanelsHD 리뷰](https://www.flatpanelshd.com/review.php?subaction=showfull&id=1781866966) |
| E-22 | HDR 10% 윈도우 | 5,369 nits | `[M]` | [HomeTechnologyReview](https://hometechnologyreview.com/tcl-x11l-review-best-mini-led-ever-by-a-lot/) |
| E-23 | HDR 100% 풀필드 | **904 nits** | `[M]` | [HomeTechnologyReview](https://hometechnologyreview.com/tcl-x11l-review-best-mini-led-ever-by-a-lot/) |
| E-24 | 초단시간 소면적 부스트 | 약 10,900 nits | `[M]` | [Notebookcheck](https://www.notebookcheck.net/TCL-X11L-SQD-peaks-at-almost-11-000-nits-surpassing-HDR10-standards.1296017.0.html) |
| E-25 | SDR Standard 10% / 100% | 1,958 / 669 nits | `[M]` | [ecoustics](https://www.ecoustics.com/reviews/tcl-x11l-sqd-mini-led-tv/) |
| E-26 | 디밍존 | 14,400~20,736 (크기별) | `[V]` | [TCL](https://www.tcl.com/global/en/tvs/x11l) |

> **해석**: 주장 10,000 nits와 지속 실측 904 nits(풀필드) 사이에 **약 11배** 차이. 네 값 모두 "사실"이며 측정 조건이 다를 뿐이다. **측정 조건 없는 nits는 수치가 아니다.**

### Samsung R95H (Micro RGB) — 실측

| ID | 측정 조건 | 값 | 등급 | 출처 |
|---|---|---|---|---|
| E-30 | HDR Filmmaker 10% 윈도우 | **1,541 ~ 2,300 nits — 리뷰어 간 편차 큼** (ecoustics 1,541 및 2,039, Tom's Guide 약 1,700~1,800, 타 매체 약 2,300) | `[M]` | [ecoustics 리뷰](https://www.ecoustics.com/reviews/samsung-r95h/), [ecoustics Quick Take](https://www.ecoustics.com/reviews/samsung-r95h-micro-rgb-tv/), [Tom's Guide](https://www.tomsguide.com/tvs/samsungs-new-micro-rgb-tv-is-finally-here-for-usd3-200-but-id-rather-buy-this-oled-instead) |
| E-31 | HDR Filmmaker 100% | 639 nits | `[M]` | [ecoustics](https://www.ecoustics.com/reviews/samsung-r95h/) |
| E-32 | HDR Standard 10% 윈도우 | 2,223 nits | `[M]` | [ecoustics](https://www.ecoustics.com/reviews/samsung-r95h/) |
| E-33 | HDR Standard 100% | 654 nits | `[M]` | [ecoustics](https://www.ecoustics.com/reviews/samsung-r95h/) |
| E-34 | BT.2020 커버리지 (Filmmaker) | **93.3%** | `[M]` | [ecoustics](https://www.ecoustics.com/reviews/samsung-r95h/) |
| E-35 | DCI-P3 커버리지 | 147.9% | `[M]` | [ecoustics](https://www.ecoustics.com/reviews/samsung-r95h/) |
| E-36 | BT.2020 (별도 측정) | 약 92% | `[M]` | [Tom's Guide](https://www.tomsguide.com/tvs/samsungs-new-micro-rgb-tv-is-finally-here-for-usd3-200-but-id-rather-buy-this-oled-instead) |

> **핵심 대비 (편차를 감안해도 방향은 유지된다)**: R95H의 10% 윈도우 실측은 리뷰어에 따라 1,541~2,300 nits로 흩어지지만, **어느 값을 취해도 X11L(SQD)의 5,369 nits보다 낮다** — 대략 2배 이상 차이. **RGB 직접발광 구조가 자동으로 휘도 우위를 주지 않는다.** BT.2020도 실측 93.3%로 업계의 "100% BT.2020" 주장류와 거리가 있다.
>
> 다만 **동일 기관이 같은 제품에 대해 1,541과 2,039를 함께 보고**하는 등 측정 재현성 자체가 낮다. 단일 값 인용은 부적절하며 본 리포트는 범위로 표기한다.

---

## 3. 가격·포지셔닝 (Part III)

| ID | 수치 | 등급 | 출처 |
|---|---|---|---|
| E-40 | TCL X11L (SQD, **공식 플래그십**): 75" $6,999 / 85" $7,999 / 98" $9,999 | `[T]` 소매가 | [TechRadar](https://www.techradar.com/televisions/tcl-launches-next-gen-sqd-mini-led-tv-at-ces-the-best-tv-in-the-market-for-2026), [TCL US](https://us.tcl.com/products/tcl-x11l-85) |
| E-41 | **TCL RM9L (RGB Mini LED) — 시점별로 가격이 다르다.** ⓐ 사전예약 런칭가: 85" $8,000부터, 115" $30,000까지. ⓑ **현재 TCL 공식몰 기준: 85" 정가 $7,999.99 / 할인가 $4,999.99, 98" $7,999.99, 115" $19,999.99** | `[T]` 소매가 | [AV NIRVANA](https://www.avnirvana.com/threads/tcl-rm9l-launches-with-rgb-backlighting-6-000-nits-and-a-bold-price-tag.16733/), [TCL US](https://us.tcl.com/products/rm9l-series-4k-uhd-hdr-rgb-mini-led-smart-tv-with-google-tv), [Best Buy 85RM9L](https://www.bestbuy.com/product/tcl-85-class-rm9l-series-4k-uhd-hdr-rgb-mini-led-smart-tv-with-google-tv-2026/J36QYTH8S6) |
| E-41b | RM9L 주장 피크 휘도: 9,000 nits (일부 보도 6,000 nits) | `[V]` | 상동 — **보도 간 불일치** |
| E-42 | Samsung Micro RGB 2026: 55" R85H **$1,599**부터, 85" R95H $6,499, 115" MR95F $29,999 | `[T]` 소매가 | [TechRadar](https://www.techradar.com/audio/turntables/samsung-has-revealed-its-2026-micro-rgb-tv-pricing-and-its-a-major-surprise-compared-to-its-lg-oled-and-hisense-rivals), [Notebookcheck](https://www.notebookcheck.net/Samsung-Micro-RGB-TV-lineup-2026-Pricing-specs-and-features-detailed.1276385.0.html) |
| E-43 | TCL Q9M (저가 RGB): 2,000 nits, 2,880 존 (98") | `[V]` | [FlatpanelsHD](https://www.flatpanelshd.com/news.php?subaction=showfull&id=1767625960) |
| E-44 | 베스트셀러 가격대: TCL QM6K 55" $397, Insignia 32" $69.99 | `[T]` 소매가 | [Tom's Guide](https://www.tomsguide.com/deals/best-black-friday-tv-deals), [TechRadar](https://www.techradar.com/seasonal-sales/amazon-has-a-huge-tv-sale-with-black-friday-prices-4k-qled-and-oled-tvs-from-usd69-99) |
| E-45 | 국내 75" Mini LED 스탠드형: LG 189만원 / Samsung 167만원 / Hisense 147만원 (중국산 12~22% 저렴) | `[T]` | [인사이트코리아](https://www.insightkorea.co.kr/news/articleView.html?idxno=246278) |

> **⚠ E-40 vs E-41 — 검증 과정에서 결론이 뒤집힌 항목.** 최초 조사에서는 "RGB(RM9L)가 SQD 플래그십(X11L)보다 비싸다"로 읽혔으나, **교차 검증 결과 이는 사전예약 런칭가 기준이었다.** 동일 85인치에서 현재 정가는 RM9L $7,999.99 vs X11L $7,999로 **사실상 동일**하고, 할인 시 RM9L이 $4,999.99로 **더 싸다.**
>
> → 따라서 **"TCL이 원가 때문에 RGB를 배제했다"는 해석은 성립하지 않는다.** TCL의 SQD 플래그십 지정은 원가 판정이 아니라 **포지셔닝 결정**으로 보는 것이 현재 증거에 부합한다. 쟁점 1의 판정을 이에 맞춰 수정했다.

---

## 4. 물량·성장 궤적 (Part IV)

| ID | 수치 | 등급 | 출처 | 비고 |
|---|---|---|---|---|
| E-50 | OLED TV 출하: 2026~2030 연 **약 690만 대로 정체**. 전체 TV 시장 점유율은 2026년 10대 중반 → 2030년 **9%**로 하락 | `[T]` Omdia, 2026-06 | [TechTimes](https://www.techtimes.com/articles/319239/20260629/oled-tv-shipments-stall-69-million-through-2030-mini-led-rgb-led-surge.htm) | **1차 출처 [Omdia PR](https://omdia.tech.informa.com/pr/2026/june/rgb-led-tvs-forecast-to-account-for-13percent-of-global-revenue-by-2030) 접근 차단(403) → 2차 매체 인용** |
| E-51 | Mini LED 출하: 2026년 1,800만 대 미만 → 2030년 약 3,000만 대 (**+60% 이상**) | `[T]` Omdia, 2026-06 | 상동 | |
| E-52 | RGB LED 출하: 2026년 110만 대 → 2030년 710만 대 (**+500% 이상**) | `[T]` Omdia, 2026-06 | 상동 | 절대량은 2030년에도 전체의 약 3.6% |
| E-53 | 매출 비중 2030년: Mini LED **24%**, RGB LED **3% → 13%** | `[T]` Omdia, 2026-06 | 상동 | |
| E-54 | 2030년 85"+ 비중: Mini LED 24%, RGB LED 18%, **OLED 0.2%(약 1,066대)** | `[T]` Omdia, 2026-06 | 상동 | **초대형에서 OLED는 사실상 부재** |
| E-55 | OLED: 전체 물량의 8.6%, 금액의 18.5% | `[T]` | [BigGo](https://finance.biggo.com/news/5542d93e-26b7-4712-9eef-45d3fa82f5c7) | 2025~2026 기준 |
| E-56 | Mini LED 백라이트 TV 시장 2026년 약 +40% | `[T]` Omdia | [Omdia Display Dynamics](https://omdia.tech.informa.com/om129748/display-dynamics--may-2025-hisense-samsung-sony-and-tcl-will-introduce-rgb-mini-led-backlight-tvs-in-2025-and-2026) | |
| E-57 | Mini LED 전체 침투율 2026년 **11.9%**, 출하 2,000만 대 초과 | `[E]`/저신뢰 | [Made-in-China Insights](https://insights.made-in-china.com/Mini-Led-Future-Market-Forecast_yTtALfVKOxIj.html) | **방법론 미공개. E-51(Omdia)과 병기 시 주의** |
| E-58 | 전체 TV 시장 2026년 1억 9,481만 대 (**-0.6% YoY**) | `[T]` TrendForce, 2026-01 | [TrendForce](https://www.trendforce.com/presscenter/news/20260129-12904.html) | 하향 조정된 수치 |
| E-59 | 서브 $1,000 TV가 1,000존 이상 로컬디밍을 일상적으로 탑재. 75" 144Hz Mini LED가 $800 미만 | `[E]`/저신뢰 | [Smart TV Comparisons](https://smarttvcomparisons.com/best-mini-led-tvs/) | **리뷰 매체 관찰, 조사기관 데이터 아님. G1은 정량적으로 미해결** |

---

## 5. 시장 구조·점유율 (Part III)

| ID | 수치 | 등급 | 출처 |
|---|---|---|---|
| E-60 | Q1 2026 출하 점유율: Samsung 19.1%, TCL 16.3%, Hisense 15.1% | `[T]` | [TechTimes](https://www.techtimes.com/articles/317084/20260525/global-tv-market-share-q1-2026-samsung-leads-tcl-surges-memory-costs-threaten-prices.htm) |
| E-61 | Q1 2026 YoY 출하 성장: TCL +11.3%, Samsung +4% | `[T]` | 상동 |
| E-62 | 2025 매출 점유율: Samsung 29.1%, TCL 13.1%, Hisense 10.9% | `[T]` | [BigGo](https://finance.biggo.com/news/r4CXzJwBQ45Y7dX68bcS) |
| E-63 | TCL+Hisense 합산 출하 점유율(25%)이 Samsung+LG(24%)를 2년 연속 추월 | `[T]` | 상동 |
| E-64 | 한국 2사 합산 출하 점유율 33.4%(2020) → 28.6%(2025). 중국 2사 18.8% → 26.5% | `[T]` | [이코노미스트](https://economist.co.kr/article/view/ecn202509030040) |
| E-65 | Samsung Q1 2026 OLED TV 매출 점유율 40.1% | `[T]` | [TechTimes](https://www.techtimes.com/articles/317774/20260606/samsung-tv-market-share-hits-313-q1-oled-tops-5-million-units-ai-rolls-entry-level.htm) |

### ⚠ 상충 기록 (규칙 4) — 아래는 어느 쪽도 결론에 사용하지 않는다

| ID | 상충 내용 |
|---|---|
| C-01 | **2025 Hisense 출하 점유율**: 10% ([Statista 계열](https://www.statista.com/statistics/1266988/global-leading-manufacturers-tv-market-share-sales-volume/)) vs 12% ([카운터포인트 인용 국내 보도](https://korea.counterpointresearch.com/)) |
| C-02 | **2025 매출 점유율 데이터셋 불일치**: (Samsung 29.1 / TCL 13.1 / Hisense 10.9) vs (Samsung 28.3 / LG 16.1 / TCL 12.4 / Hisense 10.5 / Sony 5.4). 후자 출처 [뉴시스](https://www.newsis.com/view/NISX20250520_0003182611) |
| C-03 | **Samsung 출하 점유율**: Q1 2026 19.1% vs 별도 보고 16.8%. 기간·기준(출하 vs 매출)·조사기관 상이 가능성 |
| C-04 | **Samsung Display–BOE ITC 결과**: ① 15년(정확히는 14년 8개월) 수입금지 확정 ② ITC가 침해는 인정했으나 수입금지는 기각 ③ 양사가 소송 전부 종결 합의 — **세 가지 보도가 병존.** 시점 차이(예비판정 → 최종판정 → 합의)로 설명될 가능성이 높으나 확정 불가 |

---

## 6. 부품·공급망 경제성 (Part III-11, Part IV)

| ID | 수치 | 등급 | 출처 |
|---|---|---|---|
| E-70 | 패널이 TV BOM의 **40~50%**. 2026년 1월 패널가 상승 | `[T]` | [Omdia](https://omdia.tech.informa.com/om143770/tv-memory-price-increases-present-a-challenge-for-tv-brands-in-2026) |
| E-71 | TV용 DRAM이 BOM의 2.5~3% → **6~7%** | `[T]` Omdia | 상동 |
| E-72 | 4GB DDR4 계약가 1년새 4배 이상, 1Q26 QoQ **+60% 이상** | `[T]` | 상동, [TrendForce](https://www.trendforce.com/presscenter/news/20260129-12904.html) |
| E-73 | **65" Mini LED가 1,000존 이상에 Mini LED 칩 10만 개 이상 필요.** 전사·본딩과 다수 드라이버 IC가 원가 상승 주범 | 기술 서술 | [LEDinside](https://www.ledinside.com/news/2020/7/miniled_backlight_cost) |
| E-74 | 원가 절감 레버: 수동행렬→**능동행렬(AM) 구동**, 전사 수율 개선, 고효율 드라이버 IC, 단층 알루미늄 기판, 고전압 LED 칩(직렬 수·PCB 배선 감소) | 기술 서술 | [LEDinside](https://www.ledinside.com/intelligence/2024/8/2024_08_29_miniled), [LEDinside](https://ledinside.com/news/2020/7/miniled_cost_future) |
| E-75 | BOE + TCL CSOT가 2026년 TV 패널 시장 **72% 초과** 지배 예상 | `[T]` | [China Daily](https://govt.chinadaily.com.cn/s/202510/16/WS68f7073d498e23165e0693e8/display-panel-makers-expand-with-edge-in-oled.html), [Asianda](https://www.asianda.com/top-10-tv-panel-manufacturers-in-the-world/) |
| E-76 | BOE 2025년 TV 패널 출하 6,700만 대 초과 (1위) | `[T]` | 상동 |
| E-77 | **Mini LED 백라이트 기판 주요 제조사: BOE, TCL CSOT, Foshan NationStar, Refond Optoelectronics, Jufei Optoelectronics** | `[T]` | [openPR/시장조사](https://www.openpr.com/news/2561939/mini-led-backlight-substrate-market-brief-analysis) |
| E-78 | Samsung은 단일 LCD 패널 공급사 비중을 **30% 미만**으로 제한하는 내부 규정 보유 | `[T]` | [KED Global](https://www.kedglobal.com/electronics/newsView/ked202307170010) |
| E-79 | **ITC 수입금지는 OLED 패널·모듈·관련 부품에 한정. LCD 부품에는 미적용** | `[T]` | [OLED-Info](https://www.oled-info.com/us-itc-ban-import-boes-amoled-panels-us-almost-15-years), [SVC](https://www.svconline.com/proav-today/samsung-display-sues-boe) |
| E-80 | Samsung Display QD-OLED "Penta Tandem": 4,500 nits, 수명 2배 주장 / LG Display Tandem WOLED: 2025년 4,000 nits 주장 | `[V]` | [FlatpanelsHD](https://www.flatpanelshd.com/news.php?subaction=showfull&id=1767420486), [TFTCentral](https://tftcentral.co.uk/news/oled-tv-panels-to-reach-4500-nits-peak-brightness-in-2026) |

### ⚠ 확인 실패 `[X]`

| ID | 항목 | 조사 결과 |
|---|---|---|
| X-01 | **구조별 세트당 부품 함량가(달러)** — 백라이트 BOM, 광학필름 단가 | 공개 자료에 **존재하지 않음.** LEDinside·TrendForce 유료 리포트 영역. 칩 수(E-73)는 확보했으나 금액 환산 불가 |
| X-02 | **가격대별 Mini LED 출하 믹스 정량 데이터** (G1) | 조사기관 데이터 미확보. 리뷰 매체 관찰(E-59)만 존재 |
| X-03 | **세트사 공급사 다변화 정책이 백라이트 부품까지 적용되는지** (G4) | 확인 불가. E-78은 **패널** 조달 정책이며 부품단 적용 여부는 근거 없음 |
| X-04 | **BOE/CSOT/HKC의 백라이트 외부 조달 vs 내재화 비율** (G7) | 확인 불가. E-77은 제조사 목록일 뿐 조달 구조가 아님 |

---

## 7. 소비자 증거 (Part II)

| ID | 수치/관찰 | 등급 | 출처 |
|---|---|---|---|
| E-90 | OLED/QLED/QNED/ULED/QD-OLED/Micro RGB 명칭 혼란이 광범위. QLED가 가장 오해받는 용어 | 정성 관찰 | [Consumer Reports](https://www.consumerreports.org/electronics-computers/tvs/qled-vs-oled-and-qd-oled-which-tv-tech-is-right-for-you-a6691090566/), [What Hi-Fi?](https://www.whathifi.com/tv-home-cinema/televisions/adventures-in-av-brace-yourselves-were-entering-a-new-era-of-tv-tech-confusion) |
| E-91 | 소비자 페인포인트: 가격, 기능 혼란, 소프트웨어/OS 품질, 내구성 | 정성 관찰 | [Grand View](https://www.grandviewresearch.com/industry-analysis/television-market-report) |
| E-92 | 매장 데모/스토어 모드가 휘도·채도를 최대로 설정. 강한 매장 조명이 인지 휘도·명암을 증폭 | 정성 관찰 | [Tab-TV](https://www.tab-tv.com/how-to-turn-on-demo-mode-retail-mode-or-store-mode-on-samsung-tv/), [The Big Screen Store](https://thebigscreenstore.com/blogs/news/why-tv-looks-better-in-store) |
| E-93 | Tizen/webOS 광고·앱스토어 매출이 **하드웨어 총이익의 15~25%에 상당** | `[E]`/저신뢰 | [dataintelo](https://dataintelo.com/report/tv-operating-systems-licensing-market) — 방법론 미공개 |
| E-94 | LG 2024년 webOS 서비스 매출 약 **22억 달러** | `[T]` | [Amra & Elma](https://www.amraandelma.com/web-os-marketing-statistics/) |

### ⚠ 확인 실패 `[X]`

| ID | 항목 | 조사 결과 |
|---|---|---|
| X-10 | **소비자가 TV 기술 용어를 이해하지 못한다는 정량 설문** | 정성 관찰은 다수, **정량 데이터 없음** |
| X-11 | **백라이트 구조가 가격·화면크기와 독립적으로 구매 결정에 미치는 영향** | 해당 변수를 분리한 공개 데이터셋 **부재** |
| X-12 | **오염 주의**: "TV purchase drivers" 검색은 *TV에 나오는 광고*의 구매 유발 효과 조사를 반환한다. TV 수상기 구매와 무관 | 규칙 6 적용 |

---

## 8. 세그먼트 (Part V)

### B2B / 사이니지 / 호텔TV

| ID | 수치 | 등급 | 출처 |
|---|---|---|---|
| E-100 | 커머셜 디스플레이 수명 정격 **50,000시간 이상**, 16/7 또는 24/7 구동. 소비자 TV는 일 4~6시간 전제 | `[T]`/벤더 | [Data Projections](https://www.dataprojections.com/About/Insights/do-i-really-need-a-24-7-display/), [AG Neovo](https://www.agneovo.com/en_us/insight/commercial-display-or-consumer-tv-a-professional-buyers-guide) |
| E-101 | 소비자 TV는 **번인 보증 없음**, 상업 사용 시 보증 무효. 커머셜은 3~5년 보증 | `[T]`/벤더 | 상동 |
| E-102 | 소비자 TV 250~350 nits vs 커머셜 250~700+ nits | `[T]`/벤더 | 상동 |
| E-103 | 사이니지 출하 Q1 2026 +2.8% YoY | `[E]`/저신뢰 | [CrownTV](https://www.crowntv-us.com/resources/digital-signage-statistics/) |

> **주의 (규칙 6)**: E-100~E-103의 출처는 상당수가 커머셜 디스플레이 **벤더 또는 제휴 커머스 콘텐츠**다. 사양 차이의 방향성은 신뢰할 수 있으나 구체 수치는 마케팅 편향 가능성이 있다.

### 국내(한국)

| ID | 항목 | 등급 | 결과 |
|---|---|---|---|
| X-20 | **한국 내수 TV 연간 판매 대수** | `[X]` | **확인 실패.** 한국어 검색은 한국 브랜드의 *글로벌* 수치만 반환 |
| X-21 | **국내 브랜드별 점유율** | `[X]` | **확인 실패이자 그 자체로 시사적**: 삼성은 GfK 기준 국내 77"+ 점유율 약 60%를 주장하고, LG는 자사 베스트샵·구독 판매가 미반영이라며 삼성 점유율이 LG의 1/3 수준이라고 반박. **두 당사자가 서로 다른 측정 기준으로 상반된 주장을 하며, 중립 데이터가 공개되지 않는다.** 출처: [네이트/한경](https://news.nate.com/view/20250408n02647) |

---

## 9. 미검증 폐기 항목 (규칙 8)

| 항목 | 처리 |
|---|---|
| "BOE가 LG전자 TV LCD 구매의 44%" | **폐기.** 재검색에서 확인되지 않음. 확인된 것은 "LG전자가 BOE LCD의 최대 구매처"라는 정성 서술뿐 ([HDTVTest](https://www.hdtvtest.co.uk/news/lg-electronics-in-talks-with-boe-over-huge-lcd-panel-purchase)) |
| "Samsung 단일 공급사 상한 30~35%" | **수정.** 확인된 값은 **"30% 미만"** (E-78) |
| "Samsung의 BOE 조달 비중 10.9%" | **사용 금지.** 2023년 1분기 수치로 현재와 무관 |
| Grand View / Accio / Alibaba / Expert Market Research 계열 시장 규모 수치 | **결론 근거 불가** (규칙 6). 배경 서술에만 제한 사용 |
