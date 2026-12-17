import json,sys,re,statistics as st
sys.path.insert(0,'/home/claude/work')
import cuts
from cuts import C,analyse,LIMIT
cnt=json.load(open('/home/claude/work/counts.json')); app=json.load(open('/home/claude/work/apparatus.json'))
old=json.load(open('/home/claude/work/old-briefs.json')); bw=json.load(open('/home/claude/work/brief-width.json'))
from weights import W
f=lambda n:f'{n:,}'
A={c:analyse(c) for c in C}
for c in A: A[c]['after']=A[c]['body']-A[c]['listed']-A[c]['disp']-A[c]['tags']-A[c]['lead']
CN={'EG':('egypt','Egypt',78),'PE':('persia','Persia',65),'NS':('norse','Norse',67),'CE':('celts','Celts',61)}
out=[]
# 3.1 count table
out.append('| Module | Whole file | Front matter | Body prose | Tables | Figure blocks | Dispute boxes | Self-test | Carry forward | Sources | Unsure list | Reading words (the new count) |\n|---|---|---|---|---|---|---|---|---|---|---|---|')
for k,c in cnt.items():
    out.append(f"| {k} | {f(c['total'])} | {f(c['front'])} | {f(c['prose']+c['headings'])} | {f(c['tables'])} | {f(c['figures'])} ({c['n_fig']}) | {f(c['disputes'])} ({c['n_dis']}) | {f(c['selftest'])} | {f(c['carry'])} | {f(c['sources'])} | {f(c['unsure'])} | {f(A[k]['body'])} |")
for pre,(cid,name,n) in CN.items():
    ks=[k for k in cnt if k.startswith(pre)]
    m=lambda key:round(st.mean(cnt[k][key] for k in ks))
    out.append(f"| **{name}, mean of {len(ks)}** | {f(m('total'))} | {f(m('front'))} | {f(round(st.mean(cnt[k]['prose']+cnt[k]['headings'] for k in ks)))} | {f(m('tables'))} | {f(m('figures'))} | {f(m('disputes'))} | {f(m('selftest'))} | {f(m('carry'))} | {f(m('sources'))} | {f(m('unsure'))} | {f(round(st.mean(A[k]['body'] for k in ks)))} |")
T1='\n'.join(out)
# apparatus table
out=['| Module | Grade tags | Words in them | Citations in brackets | Words in them | Share of the body |\n|---|---|---|---|---|---|']
for k in cnt:
    cid=CN[k[:2]][0]; n,ng,g,nc,c,ns,sw=app[f'{cid}:{k}']
    out.append(f'| {k} | {ng} | {f(g)} | {nc} | {f(c)} | {round(100*(g+c)/n)}% |')
T2='\n'.join(out)
# cut lists
ACT={'R':'reference page','N':'records file','T':'kept, shortened'}
out=[]
for k in C:
    a=A[k]
    out.append(f"\n#### {k} · {f(a['body'])} reading words now, {f(a['after'])} after the list\n")
    out.append('| Lines | Passage | Destination | Words now | Words kept | Words saved |\n|---|---|---|---|---|---|')
    for ln,act,w,keep,sv,what in sorted(a['rows'],key=lambda r:int(r[0].split()[0])):
        out.append(f'| {ln} | {what[0].upper()+what[1:]} | {ACT[act]} | {f(w)} | {f(keep)} | {f(sv)} |')
    if a['disp']: out.append(f"| all other | {a['nd']} dispute boxes over 90 words, each cut to 90 | kept, shortened | | | {f(a['disp'])} |")
    if a['tags']: out.append(f"| all other | {a['nt']} grade tags over four words, each cut to four | records file | | | {f(a['tags'])} |")
    if a['lead']: out.append(f"| all other | Sentences that only introduce a figure | cut (records file) | | | {f(a['lead'])} |")
    out.append(f"| | **Total saved** | | | | **{f(a['body']-a['after'])}** |")
T3='\n'.join(out)
# summary before/after per module
out=['| Module | Reading words now | To the reference page | To the records file | Shortened in place | After | Whole file now | Whole file after (estimate) |\n|---|---|---|---|---|---|---|---|']
tot={}
for k in C:
    a=A[k]; r=sum(x[4] for x in a['rows'] if x[1]=='R'); n=sum(x[4] for x in a['rows'] if x[1]=='N')+a['tags']+a['lead']; t=sum(x[4] for x in a['rows'] if x[1]=='T')+a['disp']
    c=cnt[k]; wf=c['total']-(a['body']-a['after'])-max(0,c['front']-150)
    tot[k]=(a['body'],a['after'],c['total'],wf)
    out.append(f"| {k} | {f(a['body'])} | {f(r)} | {f(n)} | {f(t)} | {f(a['after'])} | {f(c['total'])} | {f(wf)} |")
T4='\n'.join(out)
# projections
out=['| Course | Modules | Whole-file words a module now (mean of the filed) | Course at that rate | Whole-file words a module after | Course after | Reading page a module now | after | Change |\n|---|---|---|---|---|---|---|---|---|']
proj={}
for pre,(cid,name,n) in CN.items():
    ks=[k for k in cnt if k.startswith(pre)]
    now=st.mean(cnt[k]['total'] for k in ks); aft=st.mean(tot[k][3] for k in ks)
    rp_now=st.mean(tot[k][0]+cnt[k]['selftest']+cnt[k]['carry'] for k in ks); rp_aft=st.mean(tot[k][1]+cnt[k]['selftest']+cnt[k]['carry'] for k in ks)
    proj[name]=(n,now,aft,rp_now,rp_aft)
    out.append(f"| {name} | {n} | {f(round(now))} | {f(round(now*n,-3))} | {f(round(aft))} | {f(round(aft*n,-3))} | {f(round(rp_now))} | {f(round(rp_aft))} | {round(100*(aft/now-1))}% |")
T5='\n'.join(out)
# old briefs
out=[]
for (c,k),w in W.items():
    out.append(f"**{k}** (old text, as filed before this row):\n\n> {old[k]}\n\nAdded, before `Deliverable:`:\n\n> {w}\n")
T6='\n'.join(out)
# brief marks
wide={k for (_,k) in W}
out=['| Course | Unwritten briefs | Mean words | Mean items | Largest (words) | Largest (items) | Fits | Fits, its table to the reference page | Too wide: Weight line added | Split | Modules after |\n|---|---|---|---|---|---|---|---|---|---|---|']
REF=re.compile(r'field guide|gazetteer|site and museum guide|hour-by-hour|every ancient passage|table of every|forty-two|uniliteral|table of the major pyramids|year-by-year',re.I)
marks={}
for pre,(cid,name,n) in CN.items():
    u=[r for r in bw if r['course']==cid and not r['filed']]
    tw=[r['code'] for r in u if r['code'] in wide]
    rf=[r['code'] for r in u if r['code'] not in wide and REF.search(r['deliv'])]
    fit=[r['code'] for r in u if r['code'] not in wide and r['code'] not in rf]
    marks[name]=(fit,rf,tw)
    out.append(f"| {name} | {len(u)} | {round(st.mean(r['words'] for r in u))} | {st.mean(r['items'] for r in u):.1f} | {max(r['words'] for r in u)} | {max(r['items'] for r in u)} | {len(fit)} | {len(rf)} | {len(tw)} | 0 | {n} |")
T7='\n'.join(out)
T8='\n'.join(f"- **{name}.** Too wide, Weight line added: {', '.join(tw) or 'none'}. Fits, with its deliverable table on the reference page if it passes 600 words: {', '.join(rf) or 'none'}. Fits: the other {len(fit)} ({fit[0]} to {fit[-1]}, less those named)." for name,(fit,rf,tw) in marks.items())
json.dump(dict(T1=T1,T2=T2,T3=T3,T4=T4,T5=T5,T6=T6,T7=T7,T8=T8,proj=proj,tot=tot),open('/home/claude/work/tables.json','w'))
print(T4);print(T5);print(T7);print(T8)
