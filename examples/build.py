import json,glob
data=[]
for f in sorted(glob.glob('./batch*.json')):
    data+=json.load(open(f))
ids=[d['id'] for d in data]
assert len(ids)==len(set(ids)), [i for i in ids if ids.count(i)>1]
req=['id','short','full','category','objective','launched','ministry','deadline','extended','beneficiaries','target','facts','source']
for d in data:
    for k in req: assert d.get(k), (d.get('short'),k)
MAP={'Agriculture & Allied':'Agriculture','Employment & Skills':'Employment','Women & Children':'Women','Women':'Women','Social Security & Pension':'Social Security','Credit & MSME':'MSME & Business','Industry & Manufacturing':'MSME & Business','Digital Payments':'Financial Inclusion','Digital Finance':'Financial Inclusion','Digital Infrastructure':'Digital','Digital & Governance':'Digital','Food Processing':'Agriculture','Food & Welfare':'Social Security','Energy & Environment':'Energy','Regional Development':'Rural Development','Sports':'Education','Social Inclusion':'Social Security'}
for d in data: d['category']=MAP.get(d['category'],d['category'])
tpl=open('./template.html').read()
html=tpl.replace('/*__DATA__*/[]', json.dumps(data,ensure_ascii=False))
open('./deploy/schemes.html','w').write(html)
bene=sum('not officially' not in d['beneficiaries'].lower() for d in data)
targ=sum('not officially' not in d['target'].lower() for d in data)
print(len(data),'schemes; beneficiaries stated',bene,'target stated',targ)
from collections import Counter; print(Counter(d['category'] for d in data))
