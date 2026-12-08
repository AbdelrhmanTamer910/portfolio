import json, re
c = json.load(open('/downloads/site/content.json'))

def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, path + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, '%s[%d]' % (path, i))
    elif isinstance(o, str):
        if re.search(r'solution|fifteen|seventy|\b15\b|\b75\b|eleven|Pizza Bob|2027', o, re.I):
            print(path, '=>', o[:260])

walk(c)
