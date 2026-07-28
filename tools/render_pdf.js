const { chromium } = require('/tmp/claude-0/-home-user-My-projects/f3ecf731-d6e2-54cb-8819-ad521710f6f6/scratchpad/node_modules/playwright-core');
const path = require('path');
(async () => {
  const src = path.resolve(process.argv[2]);
  const out = path.resolve(process.argv[3]);
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage();
  await p.goto('file://' + src, { waitUntil: 'networkidle' });
  await p.emulateMedia({ media: 'print' });
  await p.pdf({
    path: out, format: 'A4', printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: `<div style="width:100%;font-size:7.5pt;color:#6B7280;
      font-family:'Noto Sans KR',sans-serif;padding:0 17mm;display:flex;
      justify-content:space-between;">
      <span>TV 기술 경쟁력 조사 · 백라이트·광학필름 관점</span>
      <span class="pageNumber"></span></div>`,
    margin: { top:'19mm', bottom:'21mm', left:'17mm', right:'17mm' },
  });
  await b.close();
  console.log('PDF ->', out);
})();
