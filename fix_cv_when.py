import json
p = '/downloads/site/cv.json'
d = json.load(open(p))
for slug, cv in d['cvs'].items():
    for r in cv['roles']:
        if r['role'].startswith('Team Leader - Festival'):
            print(slug, 'when', r['when'], '->', 'Jan 2026 - Dec 2026')
            r['when'] = 'Jan 2026 - Dec 2026'
json.dump(d, open(p, 'w'), indent=2, ensure_ascii=False)
open(p, 'a').write('\n')
print('done')
