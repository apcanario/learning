import re,html,statistics as st,sys,json
sys.path.insert(0,'.')
from briefs import *
def split(cov):
    out=[];depth=0;cur=''
    for ch in cov:
        if ch=='(':depth+=1
        elif ch==')':depth=max(0,depth-1)
        if ch==';' and depth==0: out.append(cur.strip());cur=''
        else: cur+=ch
    if cur.strip(): out.append(cur.strip())
    return out
ref={}
for c,f in(('greece','/home/claude/learning/courses/greece/inputs/greek-syllabus.html'),('rome','/home/claude/learning/courses/rome/inputs/roman-syllabus.html')):
    t=open(f).read()
    pres=[html.unescape(re.sub(r'<[^>]+>','',x)) for x in re.findall(r'<pre[^>]*>(.*?)</pre>',t,flags=re.S)]
    ws=sorted(len(p.split()) for p in pres); it=sorted(len(split(p)) for p in pres)
    q=lambda a,p:a[min(len(a)-1,int(len(a)*p))]
    print(c,len(pres),'words mean',round(st.mean(ws)),'p90',q(ws,.9),'max',ws[-1],'| items mean',round(st.mean(it),1),'p90',q(it,.9),'max',it[-1])
rows=[]
for c,n in FILED.items():
    d=load(c); codes=[k for k in d if k!='Preamble']
    for i,k in enumerate(codes):
        b=d[k]; rows.append(dict(course=c,code=k,filed=i<n,words=len(b.split()),items=len(items(b)),
            deliv=(re.search(r'Deliverable:(.*)$',b,re.S).group(1).strip() if 'Deliverable:' in b else ''),search='Search before writing' in b))
json.dump(rows,open('brief-width.json','w'),indent=0)
un=[r for r in rows if not r['filed']]
print('unwritten',len(un))
for c in FILED:
    u=[r for r in un if r['course']==c]
    print(c,len(u),'words mean',round(st.mean(r['words'] for r in u)),'items mean',round(st.mean(r['items'] for r in u),1),
      '| >230w:',[r['code'] for r in u if r['words']>230],'| >=13 items:',[(r['code'],r['items']) for r in u if r['items']>=13],
      '| table deliverable:',len([r for r in u if re.search(r'table|list|guide|gazetteer|catalogue|map|matrix|timeline|glossary|key|sheet|chart|index',r['deliv'],re.I)]))
