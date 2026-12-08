import re

t = '/downloads/site/template.body.html'
s = open(t).read()
lines = s.split('\n')
idx = [i for i, l in enumerate(lines) if 'experience.items[' in l]
print('fixed-index lines:', len(idx), 'range', idx[0], idx[-1])
indent = re.match(r'\s*', lines[idx[0]]).group(0)
block = ('{{#each experience.items}}<details class="cardx"><summary><span class="t">{{role}}</span>'
         '<span class="s">{{when}} · {{org}}</span></summary><div class="cardx-body"><p>{{text}}</p>'
         '</div></details>{{/each}}')
lines[idx[0]:idx[-1] + 1] = [indent + block]
open(t, 'w').write('\n'.join(lines))
print('replaced with an each loop')
