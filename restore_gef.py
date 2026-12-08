import json

p = '/downloads/site/content.json'
c = json.load(open(p))
items = c['experience']['items']

team_text = ("Promoted to Team Leader of Festival Management, Operations & Coordination, directing large-scale event "
             "operations for a global summit featuring 10,000+ delegates and representatives from 70+ countries. "
             "Orchestrated on-ground logistics across 12 concurrent tracks, enforcing high-level VIP protocol and "
             "ensuring seamless crowd dynamics. Led real-time crisis management to eliminate operational bottlenecks "
             "and maintain strict schedule adherence for global business leaders. Awarded Outstanding Operations & "
             "Coordination Contribution, GEF 2026, by the Global Entrepreneurship Festival Board.")

vice_text = ("Co-directed the initial operational planning and scheduling across 12 concurrent tracks, laying the "
             "logistical foundation for the global summit. Managed on-ground volunteer crews and facilitated VIP "
             "logistics, consistently meeting high-pressure execution milestones that led to a direct promotion "
             "to Team Leader.")

# find the Team Leader entry, rewrite it, and put the Vice entry straight after it
out = []
for e in items:
    if e['role'].startswith('Team Leader - Festival'):
        e['role'] = 'Team Leader - Festival Management, Operations & Coordination'
        e['when'] = 'Jan 2026 - Dec 2026'
        e['org'] = 'Global Entrepreneurship Festival · Seasonal · Hybrid, Cairo'
        e['text'] = team_text
        out.append(e)
        out.append({
            'role': 'Vice Team Leader - Event Management',
            'when': 'Jan 2026 - Nov 2026',
            'org': 'Global Entrepreneurship Festival · Seasonal · Hybrid, Cairo',
            'text': vice_text,
        })
    else:
        out.append(e)

c['experience']['items'] = out
json.dump(c, open(p, 'w'), indent=2, ensure_ascii=False)
open(p, 'a').write('\n')

for i, e in enumerate(c['experience']['items']):
    print(i, '|', e['role'], '|', e['when'])
print()
for kw in ['10,000+ delegates', '70+ countries', '12 concurrent tracks']:
    hit = kw in team_text
    print(kw, 'in Team Leader text:', hit)
