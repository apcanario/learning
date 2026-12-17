import re,sys,json,collections
ROOT='/home/claude/learning/courses'
FILED={'egypt':4,'persia':5,'norse':4,'celts':4}
def load(c):
    t=open(f'{ROOT}/{c}/briefs.md').read()
    parts=re.split(r'^## (.+)$',t,flags=re.M)
    d=collections.OrderedDict()
    for i in range(1,len(parts),2): d[parts[i].strip()]=parts[i+1].strip()
    return d
def items(b):
    m=re.search(r'Cover:(.*?)(?:Not here:|Deliverable:|$)',b,re.S)
    cov=m.group(1) if m else b
    # split on semicolons outside parentheses
    out=[];depth=0;cur=''
    for ch in cov:
        if ch=='(':depth+=1
        elif ch==')':depth=max(0,depth-1)
        if ch==';' and depth==0: out.append(cur.strip());cur=''
        else: cur+=ch
    if cur.strip(): out.append(cur.strip())
    return out
if __name__=='__main__':
    for c in FILED:
        d=load(c); codes=[k for k in d if k!='Preamble']
        ns=[len(items(d[k])) for k in codes]; ws=[len(d[k].split()) for k in codes]
        print(c,len(codes),'briefs; items mean',round(sum(ns)/len(ns),1),'dist',sorted(collections.Counter(ns).items()),'words mean',round(sum(ws)/len(ws)))
        print('  search-on:',[k for k in codes if 'Search before writing' in d[k]][:12])
