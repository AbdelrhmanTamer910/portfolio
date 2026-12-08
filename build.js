#!/usr/bin/env node
// Generates index.html from content.json.
// Pages CMS edits content.json; this script bakes the values into the single
// self-contained page so a save in the editor changes what visitors see.
const fs = require('fs');
const path = require('path');

const root = __dirname;
const content = JSON.parse(fs.readFileSync(path.join(root, 'content.json'), 'utf8'));
const head = fs.readFileSync(path.join(root, 'template.head.html'), 'utf8');
const body = fs.readFileSync(path.join(root, 'template.body.html'), 'utf8');
const css = fs.readFileSync(path.join(root, 'assets/site.css'), 'utf8');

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

const html = (head + body).replace(/\{\{([^}]+)\}\}/g, (m, key) => {
  if (key === 'CSS') return css;
  if (key.startsWith('img:')) {
    const file = path.join(root, key.slice(4));
    const mime = file.endsWith('.png') ? 'image/png' : 'image/jpeg';
    return 'data:' + mime + ';base64,' + fs.readFileSync(file).toString('base64');
  }
  const v = lookup(content, key);
  return v === undefined || v === null ? '' : esc(v);
});

fs.writeFileSync(path.join(root, 'index.html'), html);
console.log('built index.html', html.length, 'bytes');
