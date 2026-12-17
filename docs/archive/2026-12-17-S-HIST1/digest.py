import glob,re,os,sys,json
ROOT='/home/claude/learning/courses'
N=int(sys.argv[1]) if len(sys.argv)>1 else 20
def wc(s): return len(s.split())
def clean(s):
    s=re.sub(r'\s*\[[a-z :,\'-]+\]','',s)           # grade tags
    s=re.sub(r'\s*\([^()]{0,90}\b(1[5-9]|20)\d\d[a-z]?[^()]{0,40}\)','',s)  # (Author 2014)
    return s
def digest(path):
    L=open(path).read().split('\n'); out=[]; i=0
    # skip front matter
    if L[0]=='---':
        j=L.index('---',1); out.append(f'[front matter {wc(" ".join(L[:j+1]))}w]'); i=j+1
    tail=None
    while i<len(L):
        l=L[i]
        if l.startswith('## '):
            h=l[3:].lower()
            tail = 'S' if h.startswith('sources') else 'U' if h.startswith('unsure') else 'T' if h.startswith('self-test') else 'C' if h.startswith('carry') else None
            # section words
            j=i+1
            while j<len(L) and not L[j].startswith('## '): j+=1
            out.append(f'\n{i+1} {l}  [{wc(" ".join(L[i+1:j]))}w]')
            if tail in('S','U','T'):
                n=sum(1 for x in L[i+1:j] if re.match(r'^(\d+\.|- )',x))
                out.append(f'   ({n} items)'); i=j; continue
            i+=1; continue
        if l.startswith('### '): out.append(f'{i+1} {l}'); i+=1; continue
        if l.startswith('```'):
            j=i+1
            while not L[j].startswith('```'): j+=1
            blk='\n'.join(L[i+1:j]); k=re.search(r'"kind"\s*:\s*"(\w+)"',blk); cap=re.search(r'"caption"\s*:\s*"(.{0,110})',blk)
            out.append(f'{i+1}-{j+1} FIG {k.group(1) if k else l} {wc(blk)}w cap: {cap.group(1) if cap else ""}'); i=j+1; continue
        if l.startswith('|'):
            j=i
            while j<len(L) and L[j].startswith('|'): j+=1
            out.append(f'{i+1}-{j} TABLE {j-i-2} rows {wc(" ".join(L[i:j]))}w head: {L[i][:150]}'); i=j; continue
        if l.strip():
            w=wc(l); c=clean(l).split()
            tag='DISPUTE ' if l.startswith('**Where sources disagree') else ''
            n=N+6 if tag else N
            out.append(f'{i+1} {tag}{w}w: '+' '.join(c[:n]))
        i+=1
    return '\n'.join(out)
for cr,pre in(('egypt','EG'),('persia','PE'),('norse','NS'),('celts','CE')):
    for f in sorted(glob.glob(f'{ROOT}/{cr}/{pre}[0-9]*.md')):
        code=re.search(pre+r'\d+',os.path.basename(f)).group(0)
        open(f'/home/claude/work/dig-{code}.txt','w').write(digest(f))
