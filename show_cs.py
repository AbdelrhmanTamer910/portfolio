import json
c = json.load(open('/downloads/site/content.json'))
print(json.dumps(c['caseStudies'], indent=1)[:1600])
print('--- education ---')
print(json.dumps(c['education']['items'], indent=1)[:900])
