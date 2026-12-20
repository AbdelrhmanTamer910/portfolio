#!/usr/bin/env node
// Generates index.html from content.json.
// Pages CMS edits content.json; this script bakes the values into the single
// self-contained page so a save in the editor changes what visitors see.
const fs = require('fs');
const crypto = require('crypto');
const path = require('path');

const root = __dirname;
const content = JSON.parse(fs.readFileSync(path.join(root, 'content.json'), 'utf8'));
const head = fs.readFileSync(path.join(root, 'template.head.html'), 'utf8');
const body = fs.readFileSync(path.join(root, 'template.body.html'), 'utf8');
const css = fs.readFileSync(path.join(root, 'assets/site.css'), 'utf8');

// One Cloudflare Web Analytics beacon for the whole site. The token lives in
// content.json so every page gets the same one and no page can drift.
const beaconToken = content.meta && content.meta.cf_beacon_token;
if (!beaconToken) throw new Error('content.json is missing meta.cf_beacon_token');
const beacon = "<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"" + beaconToken + "\"}'></script>";
// Cloudflare Pages injects its own copy of this same beacon into the directory-index
// pages it serves (it does not inject into the homepage, 404.html or the cv/*.html
// files). Those pages must not carry a second copy, or one page load counts twice.
// If Cloudflare ever stops injecting there, remove the page from this list.
const CF_INJECTED_PAGES = new Set(['cx-diagnostic-case-study/index.html', 'privacy/index.html']);
function withBeacon(html, pagePath) {
  if (CF_INJECTED_PAGES.has(pagePath)) return html;
  if (html.includes('data-cf-beacon')) {
    throw new Error('a page template already carries a Cloudflare beacon; remove it and let build.js add it');
  }
  return html.replace(/<\/body>/i, beacon + '\n</body>');
}

function esc(s) {
  return String(s)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

function lookup(obj, keyPath) {
  // supports a.b[0].c
  return keyPath.split(/\.|\[(\d+)\]\.?/).filter(Boolean).reduce((acc, k) => {
    if (acc === undefined || acc === null) return undefined;
    return acc[k];
  }, obj);
}

const sm = body.match(/<script>([\s\S]*?)<\/script>/);
const jsHash = sm ? crypto.createHash('sha256').update(sm[1], 'utf8').digest('base64') : '';

const ld = {
  '@context': 'https://schema.org',
  '@type': 'Person',
  name: content.meta.name,
  alternateName: ['Abdelrhman Diab', 'Abdelrhman Tamer', 'Abdelrahman Diab',
    'عبدالرحمن تامر دياب', 'عبدالرحمن دياب'],
  jobTitle: content.hero.role || 'E-commerce Operations Specialist',
  url: 'https://abdelrhman-diab.pages.dev/',
  image: 'https://abdelrhman-diab.pages.dev/assets/og.jpg',
  email: 'mailto:' + content.meta.email,
  address: { '@type': 'PostalAddress', addressLocality: 'Cairo', addressCountry: 'EG' },
  sameAs: [content.meta.linkedin],
  knowsLanguage: ['ar', 'en'],
  knowsAbout: [
    'Shopify store operations',
    'Marketplace operations',
    'Logistics and carrier negotiation',
    'Customer experience and support systems',
    'Event operations',
    'Content and account coordination'
  ]
};
const ldJson = JSON.stringify(ld);
const ldHash = crypto.createHash('sha256').update(ldJson, 'utf8').digest('base64');

const withEach = (tpl) => tpl.replace(/\{\{#each ([^}]+)\}\}([\s\S]*?)\{\{\/each\}\}/g, (m, key, inner) => {
  const arr = lookup(content, key.trim());
  if (!Array.isArray(arr)) return '';
  return arr.map((item) => inner.replace(/\{\{([^}]+)\}\}/g, (mm, k) => {
    const v = lookup(item, k.trim());
    return v === undefined || v === null ? '' : esc(v);
  })).join('');
});

const html = withEach(head + body).replace(/\{\{([^}]+)\}\}/g, (m, key) => {
  if (key === 'CSS') return css;
  if (key === 'JS_HASH') return jsHash;
  if (key === 'LD_HASH') return ldHash;
  if (key === 'LD_JSON') return ldJson;
  if (key.startsWith('img:')) {
    const file = path.join(root, key.slice(4));
    const mime = file.endsWith('.png') ? 'image/png' : 'image/jpeg';
    return 'data:' + mime + ';base64,' + fs.readFileSync(file).toString('base64');
  }
  const v = lookup(content, key);
  return v === undefined || v === null ? '' : esc(v);
});

fs.writeFileSync(path.join(root, 'index.html'), withBeacon(html, 'index.html'));

// ---- case study page (no JavaScript at all) ----
const casePath = path.join(root, 'template.case.html');
if (fs.existsSync(casePath)) {
  const caseTpl = fs.readFileSync(casePath, 'utf8');
  const caseCss = fs.existsSync(path.join(root, 'assets/case.css'))
    ? fs.readFileSync(path.join(root, 'assets/case.css'), 'utf8') : '';
  const caseHtml = caseTpl.replace(/\{\{([^}]+)\}\}/g, (m, key) => {
    if (key === 'CSS') return css + '\n' + caseCss;
    const v = lookup(content, key);
    return v === undefined || v === null ? '' : esc(v);
  });
  fs.mkdirSync(path.join(root, 'cx-diagnostic-case-study'), { recursive: true });
  fs.writeFileSync(path.join(root, 'cx-diagnostic-case-study/index.html'), withBeacon(caseHtml, 'cx-diagnostic-case-study/index.html'));
}

// ---- privacy page (no JavaScript of its own) ----
const privPath = path.join(root, 'template.privacy.html');
if (fs.existsSync(privPath)) {
  const privTpl = fs.readFileSync(privPath, 'utf8');
  const privCss = fs.existsSync(path.join(root, 'assets/case.css'))
    ? fs.readFileSync(path.join(root, 'assets/case.css'), 'utf8') : '';
  const privHtml = privTpl.replace(/\{\{([^}]+)\}\}/g, (m, key) => {
    if (key === 'CSS') return css + '\n' + privCss;
    const v = lookup(content, key);
    return v === undefined || v === null ? '' : esc(v);
  });
  fs.mkdirSync(path.join(root, 'privacy'), { recursive: true });
  fs.writeFileSync(path.join(root, 'privacy/index.html'), withBeacon(privHtml, 'privacy/index.html'));
}
// ---- 404 page ----
const nfPath = path.join(root, 'template.404.html');
if (fs.existsSync(nfPath)) {
  fs.writeFileSync(path.join(root, '404.html'), withBeacon(fs.readFileSync(nfPath, 'utf8'), '404.html'));
}

console.log('built index.html', html.length, 'bytes');
