import json
c = json.load(open('/downloads/site/content.json'))

def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, path + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, '%s[%d]' % (path, i))
    elif isinstance(o, str) and 'Vice' in o:
        print(path, '=>', o[:220])

walk(c)
print()
for i, e in enumerate(c['experience']['items']):
    print(i, '|', e['role'], '|', e['when'], '|', e['org'])
