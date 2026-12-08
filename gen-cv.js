#!/usr/bin/env node
// Generates one tailored CV page and one PDF per service, from cv.json.
// Every line comes from cv.json, which holds only facts that trace to his CV
// or the site content. Nothing is generated, padded or inferred here.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const root = __dirname;
const data = JSON.parse(fs.readFileSync(path.join(root, 'cv.json'), 'utf8'));
const generalPath = path.join(root, 'cv-general.json');
if (fs.existsSync(generalPath)) {
  data.cvs['cv-general'] = JSON.parse(fs.readFileSync(generalPath, 'utf8'));
}
const outDir = path.join(root, 'cv');
fs.mkdirSync(outDir, { recursive: true });

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const css = `
@page { size: A4; margin: 14mm 13mm; }
* { box-sizing: border-box; }
body { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; color: #14181d; font-size: 10.4pt; line-height: 1.5; margin: 0; }
h1 { font-size: 21pt; margin: 0 0 2px; letter-spacing: -.01em; }
.head { border-bottom: 2px solid #14181d; padding-bottom: 7px; margin-bottom: 11px; }
.role { font-size: 9.4pt; color: #0f5748; font-weight: 600; margin: 0 0 6px; }
.contact { font-size: 8.6pt; color: #3a434d; margin: 0; }
h2 { font-size: 10pt; text-transform: uppercase; letter-spacing: .09em; color: #0f5748; margin: 15px 0 6px; border-bottom: 1px solid #d8d2c6; padding-bottom: 2px; }
p { margin: 0 0 6px; }
ul { margin: 0 0 6px; padding-left: 14px; }
li { margin-bottom: 3px; }
.job { margin-bottom: 11px; page-break-inside: avoid; }
.job .top { font-weight: 700; font-size: 9.8pt; }
.job .when { float: right; font-weight: 400; color: #5f6a75; font-size: 8.8pt; }
.job .org { color: #0f5748; font-weight: 600; font-size: 9pt; margin-bottom: 2px; }
.foot { margin-top: 10px; font-size: 8.6pt; color: #3a434d; }
a { color: #0f5748; text-decoration: none; }
`;

let count = 0;
for (const [slug, cv] of Object.entries(data.cvs)) {
  const roles = cv.roles.map((r) => `
    <div class="job">
      <div class="top"><span class="when">${esc(r.when)}</span>${esc(r.role)}</div>
      <div class="org">${esc(r.org)}</div>
      <ul>${r.points.map((p) => `<li>${esc(p)}</li>`).join('')}</ul>
    </div>`).join('');

  const html = `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>${esc(data.meta.name)} — ${esc(cv.title)}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>${css}</style></head>
<body>
  <div class="head">
    <h1>${esc(data.meta.name)}</h1>
    <p class="role">${esc(cv.headline)}</p>
    <p class="contact">${esc(data.meta.location)} &middot; ${esc(data.meta.phone)} &middot; ${esc(data.meta.email)} &middot; ${esc(data.meta.linkedin)}</p>
  </div>

  <h2>Summary</h2>
  <p>${esc(cv.summary)}</p>

  <h2>What I have done in this area</h2>
  <ul>${cv.core.map((c) => `<li>${esc(c)}</li>`).join('')}</ul>

  <h2>Experience</h2>
  ${roles}

  <h2>Tools</h2>
  <p>${esc(cv.tools)}</p>

  <h2>Education &amp; awards</h2>
  <p>${esc(data.shared.education)}</p>
  <p>${esc(data.shared.awards)}</p>

  <p class="foot">${esc(data.meta.languages)} &middot; Full portfolio: https://abdelrhman-diab.pages.dev</p>
</body></html>`;

  fs.writeFileSync(path.join(outDir, slug + '.html'), html);
  execFileSync('wkhtmltopdf', ['--quiet', '--enable-local-file-access', path.join(outDir, slug + '.html'), path.join(outDir, slug + '.pdf')], { stdio: 'inherit' });
  const size = fs.statSync(path.join(outDir, slug + '.pdf')).size;
  console.log(slug, size + ' bytes');
  count++;
}
console.log('generated', count, 'tailored CVs');
