import json, re

# ---- 1. content: one Team Leader entry, exact LinkedIn title and dates ----
p = '/downloads/site/content.json'
c = json.load(open(p))
items = c['experience']['items']
before = len(items)
c['experience']['items'] = [e for e in items if not e['role'].startswith('Vice Team Leader')]
print('experience entries:', before, '->', len(c['experience']['items']))

for e in c['experience']['items']:
    if 'Global Entrepreneurship Festival' in e['org']:
        e['role'] = 'Team Leader - Festival Management, Operations & Coordination'
        e['when'] = 'Jan 2026 - Dec 2026'
        e['text'] = ("Directed on-ground operations for 10,000+ delegates, 200+ investors and delegations from "
                     "70+ countries across 12 concurrent tracks at the JW Marriott Cairo over three days, with "
                     "VIP protocol and real-time crisis management.")
        print('role now:', e['role'], '|', e['when'])

for w in c['work']['items']:
    if 'Festival' in str(w.get('title')):
        w['text'] = ("Team Leader of festival management, operations and coordination for a summit hosting "
                     "10,000+ delegates, 200+ investors and delegations from 70+ countries, with 12 concurrent "
                     "tracks at the JW Marriott Cairo. Ran on-ground logistics, VIP protocol and live crisis management.")
        print('work card updated')

json.dump(c, open(p, 'w'), indent=2, ensure_ascii=False)
open(p, 'a').write('\n')

# ---- 2. template: drive the experience list from the data, not fixed indices ----
t = '/downloads/site/template.body.html'
s = open(t).read()
lines = s.split('\n')
idx = [i for i, l in enumerate(lines) if 'experience.items[' in l]
print('template lines with fixed indices:', len(idx), idx[:3], idx[-3:] if idx else [])
assert idx == list(range(idx[0], idx[0] + len(idx))), 'experience lines are not contiguous'
indent = re.match(r'\s*', lines[idx[0]]).group(0)
block = ('{{#each experience.items}}<details class="cardx"><summary><span class="t">{{role}}</span>'
         '<span class="s">{{when}} · {{org}}</span></summary><div class="cardx-body"><p>{{text}}</p>'
         '</div></details>{{/each}}')
lines[idx[0]:idx[-1] + 1] = [indent + block]
open(t, 'w').write('\n'.join(lines))
print('template now uses an each loop')
