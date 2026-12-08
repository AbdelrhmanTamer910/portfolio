import json, re

# ---- content.json ----
p = '/downloads/site/content.json'
c = json.load(open(p))

for w in c['work']['items']:
    if w.get('tag', '').startswith('Pizza Bob'):
        print('work tag:', w['tag'], '->', 'Pizza Bob · CX & PR · Nov 2025 – Jul 2026')
        w['tag'] = 'Pizza Bob · CX & PR · Nov 2025 – Jul 2026'

for e in c['experience']['items']:
    if 'Pizza Bob' in e['org']:
        print('experience:', e['role'], e['when'], '->', 'Nov 2025 – Jul 2026')
        e['when'] = 'Nov 2025 – Jul 2026'

for s in c['caseStudies']['items']:
    if 'Pizza Bob' in s.get('tag', ''):
        print('case tag:', s['tag'], '->', 'Pizza Bob · Customer experience · Nov 2025 – Jul 2026')
        s['tag'] = 'Pizza Bob · Customer experience · Nov 2025 – Jul 2026'

edu = c['education']['items'][0]
print('education:', edu['programme'])
edu['programme'] = 'Higher National Diploma, Nursing Practice · Sep 2023 – Aug 2025 · Grade: In Progress'

json.dump(c, open(p, 'w'), indent=2, ensure_ascii=False)
open(p, 'a').write('\n')

# ---- case study page header ----
t = '/downloads/site/template.case.html'
s = open(t).read()
old = '<li>December 2025 – May 2026</li>'
assert old in s
s = s.replace(old, '<li>November 2025 – July 2026</li>')
open(t, 'w').write(s)
print('case header updated')

# ---- cv.json ----
p = '/downloads/site/cv.json'
d = json.load(open(p))
d['shared']['education'] = ("America 103: Language & Culture Program, The American University in Cairo with the U.S. "
                            "Embassy in Cairo (2024). Diploma in General Nursing, Health Technical Institute, Cairo "
                            "(Sep 2023 - Aug 2025, in progress).")
n = 0
for slug, cv in d['cvs'].items():
    for r in cv['roles']:
        if r['when'] == 'Dec 2025 - May 2026' and 'Erabi' in r['org']:
            r['when'] = 'Nov 2025 - Jul 2026'
            n += 1
            print('cv', slug, r['role'], '->', r['when'])
json.dump(d, open(p, 'w'), indent=2, ensure_ascii=False)
open(p, 'a').write('\n')
print('cv roles updated:', n)

# ---- cv-general.json ----
p = '/downloads/site/cv-general.json'
g = json.load(open(p))
for r in g['roles']:
    if r['when'] == 'Dec 2025 - May 2026' and 'Erabi' in r['org']:
        r['when'] = 'Nov 2025 - Jul 2026'
        print('general', r['role'], '->', r['when'])
json.dump(g, open(p, 'w'), indent=2, ensure_ascii=False)
open(p, 'a').write('\n')
print('done')
