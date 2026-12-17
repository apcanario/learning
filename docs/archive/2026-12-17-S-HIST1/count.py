import glob,re,sys,json,os
ROOT='/home/claude/learning/courses'
def wc(s): return len(s.split())
def parts(path):
    t=open(path).read()
    total=wc(t)
    m=re.match(r'^---\n(.*?)\n---\n',t,re.S)
    fm=m.group(0) if m else ''
    body=t[len(fm):]
    c=dict(front=wc(fm),prose=0,tables=0,figures=0,disputes=0,selftest=0,carry=0,sources=0,unsure=0,headings=0)
    sec='body';infig=False;ntab=0;nfig=0;ndis=0
    for l in body.split('\n'):
        if l.startswith('```'):
            if infig: infig=False; c['figures']+=wc(l); continue
            infig=True; nfig+=1; c['figures']+=wc(l); continue
        if infig: c['figures']+=wc(l); continue
        if l.startswith('## '):
            h=l[3:].strip().lower()
            if h.startswith('self-test'): sec='selftest'
            elif h.startswith('carry forward'): sec='carry'
            elif h.startswith('sources'): sec='sources'
            elif h.startswith('unsure'): sec='unsure'
            elif sec in('sources','unsure','selftest','carry'): sec='body' if sec in('selftest','carry') and False else sec2(h,sec)
            else: sec='body'
        if sec!='body': c[sec]+=wc(l); continue
        if l.startswith('#'): c['headings']+=wc(l); continue
        if l.startswith('|'): c['tables']+=wc(l); continue
        if l.startswith('**Where sources disagree.**'): c['disputes']+=wc(l); ndis+=1; continue
        c['prose']+=wc(l)
    c['total']=total; c['n_fig']=nfig; c['n_dis']=ndis
    assert sum(c[k] for k in('front','prose','tables','figures','disputes','selftest','carry','sources','unsure','headings'))==total,(path)
    return c
def sec2(h,sec):
    # an unknown ## after the tail sections: report it
    print('!! section after tail:',h,file=sys.stderr); return 'body'
if __name__=='__main__':
    rows={}
    for cr,pre in(('egypt','EG'),('persia','PE'),('norse','NS'),('celts','CE')):
        for f in sorted(glob.glob(f'{ROOT}/{cr}/{pre}[0-9]*.md'),key=lambda p:int(re.search(pre+r'(\d+)',p).group(1))):
            rows[re.search(pre+r'\d+',os.path.basename(f)).group(0)]=parts(f)
    json.dump(rows,open('/home/claude/work/counts.json','w'),indent=1)
    cols=['total','front','prose','tables','figures','disputes','selftest','carry','sources','unsure','headings','n_fig','n_dis']
    print('| mod | '+' | '.join(cols)+' | body* |')
    for k,c in rows.items():
        b=c['prose']+c['tables']+c['figures']+c['disputes']+c['headings']
        print(f'| {k} | '+' | '.join(str(c[x]) for x in cols)+f' | {b} |')
