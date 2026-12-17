import re,glob,os,json
ROOT='/home/claude/learning/courses'
GR=r'(?:attested|later tradition|consensus|contested|scientific|announced|conjecture|unsourced|the course|this module|inference)'
def body(path):
    t=open(path).read(); t=re.sub(r'^---\n.*?\n---\n','',t,flags=re.S)
    i=t.find('\n## Self-test'); t=t[:i]
    t=re.sub(r'```.*?```','',t,flags=re.S)
    return t
res={}
for cr,pre in(('egypt','EG'),('persia','PE'),('norse','NS'),('celts','CE'),('greece',''),('rome','')):
    fs=sorted(glob.glob(f'{ROOT}/{cr}/{pre}[0-9]*.md'))
    if not pre: fs=fs[10:14]
    for f in fs:
        b=body(f); n=len(b.split())
        grades=re.findall(r'\*?[\[(]'+GR+r'[^\]\)]{0,200}[\])]\*?',b)
        g=sum(len(x.split()) for x in grades)
        b2=b
        for x in grades: b2=b2.replace(x,'')
        cites=re.findall(r'\([^()]*(?:\b(?:1[5-9]|20)\d\d[a-z]?\b|trans\.|EIr|UEE|ed\.|\bp\. ?\d|\d\.\d)[^()]*\)',b2)
        c=sum(len(x.split()) for x in cites)
        sents=re.split(r'(?<=[.!?])\s+',b)
        st=[s for s in sents if re.search(r'not opened|unsourced|no opened source|was not read|were not read|not read in|this module\'s searches|as read on|could not be opened|no source opened|not sourced in this module|rests on no opened|was not found|only parts read|read as an? abstract|abstract only|is not checked',s,re.I)]
        code=os.path.basename(f).split('-')[0]
        res[f'{cr}:{code}']=(n,len(grades),g,len(cites),c,len(st),sum(len(s.split()) for s in st))
        print(f'{cr}:{code:5} body {n:5}  grades {len(grades):3} = {g:4}w  cites {len(cites):3} = {c:4}w  status-sentences {len(st):2} = {sum(len(s.split()) for s in st):4}w  apparatus share {round(100*(g+c)/n)}%')
json.dump(res,open('/home/claude/work/apparatus.json','w'))
