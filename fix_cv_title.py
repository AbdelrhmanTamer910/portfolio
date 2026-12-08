import json
p = '/downloads/site/cv.json'
d = json.load(open(p))
for slug, cv in d['cvs'].items():
    for r in cv['roles']:
        if r['role'] == 'Festival Operations Lead':
            r['role'] = 'Team Leader - Festival Management, Operations & Coordination'
            print(slug, '->', r['role'], '|', r['when'])
json.dump(d, open(p, 'w'), indent=2, ensure_ascii=False)
open(p, 'a').write('\n')
print('cv.json updated')
