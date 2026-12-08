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

const MONTHS = {Jan:'January',Feb:'February',Mar:'March',Apr:'April',May:'May',Jun:'June',Jul:'July',Aug:'August',Sep:'September',Oct:'October',Nov:'November',Dec:'December'};
function fullDate(s) {
  return String(s).replace(/\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b/g, (m) => MONTHS[m]);
}
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const css = `
@page { size: A4; margin: 14mm 13mm; }
* { box-sizing: border-box; }
body { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; color: #14181d; font-size: 10.2pt; line-height: 1.45; margin: 0; }
h1 { font-size: 21pt; margin: 0 0 2px; letter-spacing: -.01em; }
.head { border-bottom: 2px solid #14181d; padding-bottom: 6px; margin-bottom: 9px; }
.role { font-size: 9.4pt; color: #0f5748; font-weight: 600; margin: 0 0 6px; }
.contact { font-size: 8.6pt; color: #3a434d; margin: 0; }
h2 { font-size: 10pt; text-transform: uppercase; letter-spacing: .09em; color: #0f5748; margin: 11px 0 5px; border-bottom: 1px solid #d8d2c6; padding-bottom: 2px; }
p { margin: 0 0 6px; }
ul { margin: 0 0 6px; padding-left: 0; list-style: none; }
li { margin-bottom: 2px; padding-left: 12px; text-indent: -12px; }
.job { margin-bottom: 8px; page-break-inside: avoid; }
.job .top { font-weight: 700; font-size: 9.8pt; }
.job .when { float: none; display: block; font-weight: 400; color: #5f6a75; font-size: 8.8pt; margin: 1px 0 3px; }
.job .org { color: #0f5748; font-weight: 600; font-size: 9pt; margin-bottom: 2px; }
.foot { margin-top: 7px; font-size: 8.4pt; color: #3a434d; }
a { color: #0f5748; text-decoration: none; }
`;

let count = 0;
for (const [slug, cv] of Object.entries(data.cvs)) {
  const roles = cv.roles.map((r) => `
    <div class="job">
      <div class="top">${esc(r.role)}</div>
      <div class="org">${esc(r.org)}</div>
      <div class="when">${esc(fullDate(r.when))}</div>
      <ul>${r.points.map((p) => `<li>• ${esc(p)}</li>`).join('')}</ul>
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
    <p class="contact">${esc(data.meta.location)}<br>${esc(data.meta.phone)}<br>${esc(data.meta.email)}<br>${esc(data.meta.linkedin)}</p>
  </div>

  <h2>Summary</h2>
  <p>${esc(cv.summary)}</p>

  <h2>Skills</h2>
  <p>${esc(cv.skills || "")}</p>

  <h2>Key achievements</h2>
  <ul>${cv.core.map((c) => `<li>• ${esc(c)}</li>`).join('')}</ul>

  <h2>Experience</h2>
  ${roles}

  <h2>Tools</h2>
  <p>${esc(cv.tools)}</p>

  <h2>Education</h2>
  <p>${esc(data.shared.education)}</p>

  <h2>Certifications &amp; awards</h2>
  <p>${esc(data.shared.awards)}</p>

  <p class="foot">${esc(data.meta.languages)} &middot; Full portfolio: https://abdelrhman-diab.pages.dev</p>
</body></html>`;

  fs.writeFileSync(path.join(outDir, slug + '.html'), html);
  execFileSync('wkhtmltopdf', ['--quiet', '--enable-local-file-access', '-T', '11mm', '-B', '11mm', '-L', '13mm', '-R', '13mm', path.join(outDir, slug + '.html'), path.join(outDir, slug + '.pdf')], { stdio: 'inherit' });
  const size = fs.statSync(path.join(outDir, slug + '.pdf')).size;
  console.log(slug, size + ' bytes');
  count++;
}
console.log('generated', count, 'tailored CVs');
