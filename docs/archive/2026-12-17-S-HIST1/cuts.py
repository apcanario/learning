"""S-HIST1 Part 1: the cut lists as data, with the words each saves counted from the filed files.
(lines, action, keep, what): action R = to the course reference page (notes/reference.md); N = to the module's records
file (notes/records-<code>.md); T = trimmed in place to `keep` words, the original paragraph saved in the records file."""
import re,glob,os,json,sys
ROOT='/home/claude/learning/courses'
LIMIT=5000
C={
'EG1':[((21,23),'T',160,'the Palermo Stone'),((40,40),'T',90,'the cultic lists'),((96,96),'T',90,'the gods and spirits before the kings'),((158,158),'T',100,'the French expedition'),((27,27),'N',0,'the complaint about the modern edition of the annals (a note on a source)'),
 ((44,44),'T',120,'the Turin list'),((66,66),'T',140,'private self-presentations'),
 ((74,74),'T',30,'why the towns are lost: EG2 lines 80 to 103 carry it; keep the pointer'),
 ((114,114),'T',120,'Herodotus: EG31 treats book 2 in full'),((126,128),'T',200,'Strabo and Plutarch'),
 ((160,160),'N',0,'dispute box on the publication years of the Description (two records differ; no argument rests on it)'),
 ((162,164),'T',100,'collecting and the British occupation: the brief asks for an outline'),
 ((174,174),'T',50,'the radiocarbon programme: EG3 lines 120 to 124 carry it'),
 ((181,181),'N',0,'dispute box Huni to Radjedef and its figure (lines 183 to 188): repeated in EG3 line 134'),
 ((190,196),'N',0,'"Where the open, reliable material is": a record of where sources were read'),
 ((211,212),'T',100,'the Budge and press-announcement traps'),((216,216),'T',60,'how to use the key')],
'EG2':[((217,271),'R',310,'the gazetteer (49 rows): the module keeps a pointer and a table of the 12 sites to place'),
 ((82,103),'T',350,'the floodplain and the lost towns: not in the brief; EG1 points here, so the argument stays, shortened'),
 ((109,117),'N',0,'the phase table of the humid period: the timeline figure after it shows the same five phases'),
 ((55,55),'N',0,'the note on how the months column was inferred'),
 ((63,65),'T',150,'the nilometers'),((144,144),'T',150,'the Fayum: the Ptolemaic reclamation and Strabo\'s details (the cut flag F30 lists)'),
 ((150,150),'T',150,'the oases'),((166,175),'N',0,'the stone table (the cut flag F30 lists); the prose before it names the stones'),
 ((181,183),'T',200,'gold, copper and gems'),((189,189),'T',50,'tin: what the one opened source does not say'),
 ((193,193),'T',140,'the roads'),((199,201),'T',200,'Nubia and Kush: EG14 and EG28 treat them'),((209,209),'T',130,'the Levant')],
'EG3':[((59,59),'T',100,'the civil year'),((174,174),'T',80,'what a co-regency is'),((206,244),'R',200,'the anchor-date table (31 rows) and its timeline: the module keeps the ten dates to memorise'),
 ((17,17),'T',50,'the dynasties as Manetho\'s scheme: EG1 carries it'),((35,35),'T',100,'the five points on the spine table'),
 ((37,37),'T',40,'where the table ends'),((39,39),'N',0,'dispute box on how Philae ended: not in the brief; EG35 treats it'),
 ((48,48),'T',60,'the biennial count'),((51,51),'T',80,'the king lists: EG1 carries them'),
 ((63,65),'T',240,'the Sothic cycle and Censorinus'),((90,90),'T',100,'the Ebers calendar'),((100,100),'T',120,'the two reigns that carry the New Kingdom'),
 ((106,108),'T',150,'the Babylonian and Hittite links'),((126,126),'T',150,'the early state programme'),((132,132),'T',130,'the Old and Middle Kingdom programme'),
 ((136,136),'T',80,'the claim under examination'),((140,140),'T',60,'high and low'),((178,180),'T',100,'the three co-regencies'),
 ((188,190),'T',180,'the first fixed year'),((202,202),'T',90,'why the UEE'),((204,204),'N',0,'the note on EG1 and EG2 written before the convention')],
'EG4':[((15,15),'T',30,'the opening note on grades and the UEE table'),((17,17),'T',160,'the Fayum'),
 ((21,21),'T',180,'Merimde: the seasons two reports give differently go to the records'),
 ((57,57),'T',100,'why her years do not match the UEE table'),((96,98),'T',280,'HK6'),((104,106),'T',180,'Tomb 100'),
 ((112,114),'T',200,'HK29A'),((118,120),'T',180,'the breweries'),((152,152),'T',80,'tomb U-j'),((168,170),'T',170,'the labels'),
 ((186,186),'T',100,'the claim under examination on Qustul'),((194,194),'T',100,'Egyptians in the southern Levant'),
 ((200,200),'T',110,'the serekh names'),((204,204),'T',80,'the claim under examination on a sudden civilisation')],
'PE1':[((15,15),'T',25,'the opening note'),((86,103),'R',160,'the table of outside observers (12 rows): PE18\'s deliverable is this table; the module keeps five lines'),
 ((29,29),'T',130,'the Fortification tablets: PE14 treats the archives'),((35,35),'N',0,'dispute box on when the tablets were found and lent (two records differ)'),
 ((37,37),'T',30,'the return of tablets, the court case and the press reports (a record of custody)'),
 ((41,45),'T',180,'Babylonian documents'),((49,49),'T',150,'Aramaic documents'),((53,53),'T',100,'seals, reliefs and buildings'),
 ((70,70),'T',80,'Kerdir'),((74,74),'T',80,'seals, bullae and silver'),((80,82),'T',140,'neighbours who wrote'),
 ((111,111),'N',0,'dispute box on the Median empire: PE5 line 133 is its home; keep a pointer'),
 ((115,115),'N',0,'dispute box on the date of Justin\'s epitome'),((119,119),'T',60,'the Bible'),((129,129),'T',160,'the Avesta: PE36 treats it'),
 ((167,167),'T',70,'the Achaemenid History Workshops'),((173,179),'N',0,'"Where the open, reliable material is": a record'),
 ((185,191),'N',0,'the seven grades as a list: the grade key table at lines 214 to 222 states each grade again with its test and example'),
 ((193,193),'T',80,'the three rules of the key'),((202,202),'T',70,'the Cyrus Cylinder trap: PE8 treats it')],
'PE2':[((15,15),'T',25,'the opening note'),((169,196),'R',260,'the gazetteer (20 rows): the module keeps a table of the 12 places to place'),
 ((198,218),'R',30,'the table of name forms (15 rows)'),((157,167),'R',80,'the rules for writing names: a convention; the module keeps a summary'),
 ((154,154),'T',110,'the claim under examination'),((108,109),'T',160,'Avestan and Median'),((63,63),'T',90,'the luminescence method'),((132,132),'T',160,'Iran and Eranshahr')],
'PE3':[((15,15),'T',25,'the opening note'),((247,286),'R',200,'the anchor-date table (32 rows) and its timeline: the module keeps the ten dates to memorise'),
 ((52,72),'R',60,'the Achaemenid king list (13 rows) and the two notes on it'),((106,119),'R',40,'the list of Alexander and the Seleucids (8 rows) and its note'),
 ((131,152),'R',50,'the Arsacid king list (16 rows) and its note'),((178,209),'R',50,'the Sasanian king list (26 rows) and its note'),
 ((82,82),'T',80,'the claim under examination on Xerxes'),((211,211),'T',60,'Malalas on Kavad')],
'PE4':[((15,15),'T',25,'the opening note'),((56,56),'T',90,'the reception of the decipherment as read on one day (a record of a search)'),
 ((86,86),'N',0,'the World Heritage listing'),((99,99),'T',30,'the sources of the table, written as a paragraph')],
'PE5':[((19,19),'T',100,'what the linguists infer'),((43,45),'T',200,'the first mentions of the Medes and of Parsua'),((15,15),'T',25,'the opening note'),((25,27),'T',170,'what archaeology can show'),((33,35),'T',200,'ancient DNA'),((37,37),'T',70,'the claim under examination'),
 ((47,47),'T',80,'Parsua and the Persians: PE2 carries it'),((57,57),'T',120,'provinces and horses'),((61,63),'T',180,'Esarhaddon and Kashtaritu'),
 ((67,69),'T',200,'the succession treaty'),((81,83),'T',180,'the chronicle year by year'),((85,85),'T',80,'Umman-manda'),
 ((95,95),'T',150,'Herodotus\'s story retold'),((111,111),'T',70,'the names'),((119,119),'T',120,'where the story came from'),((125,125),'T',50,'the dates of Cyaxares and Astyages: PE3 carries them'),
 ((131,131),'T',90,'the 2003 volume that was not opened (a record of what was read)'),((147,147),'T',150,'Ecbatana'),((151,151),'T',150,'Tepe Nush-i Jan'),((155,155),'T',130,'Godin Tepe')],
'NS1':[((135,137),'N',0,'"Where the open, reliable material is": a record'),
 ((145,151),'N',0,'the seven grades as a list: the grade key table at lines 173 to 181 states each again with its test and example'),
 ((189,189),'N',0,'the lead-in to the second timeline'),((121,121),'T',50,'the archaeological turn that no opened source narrates'),
 ((159,159),'T',90,'the horned helmet: NS4 and NS53 treat it'),((67,67),'T',150,'the Frankish annals'),((17,17),'T',80,'the size of the gap')],
'NS2':[((120,161),'R',250,'the gazetteer (28 rows) and its timeline: the module keeps a table of the 12 places to place'),
 ((163,193),'R',25,'the table of name forms (25 rows)'),((105,114),'R',80,'the eight rules for names: a convention; the module keeps a summary')],
'NS3':[((171,216),'R',200,'the anchor-date table (38 rows) and its timeline: the module keeps the ten dates to memorise'),
 ((105,148),'R',240,'the king lists of Denmark, Norway and Sweden (20 rows) and their notes; the Stiklestad dispute box stays')],
'NS4':[((17,17),'T',120,'the periods'),((50,50),'T',100,'no text names a Bronze Age god'),((54,54),'T',100,'the claim under examination'),
 ((82,82),'T',110,'the Hjortspring weapons'),((86,88),'T',190,'Illerup'),((94,96),'T',230,'Nydam'),((108,108),'T',130,'Hoby'),((110,112),'T',200,'Gudme'),
 ((122,122),'T',100,'Tacitus as a witness'),((136,136),'T',150,'Nerthus: three temptations'),((140,140),'T',90,'the gods under Roman names')],
'CE1':[((166,180),'N',0,'"Where the open, reliable material is": a record'),
 ((188,194),'N',0,'the seven grades as a list: the grade key table at lines 285 to 293 states each again with its test and example'),
 ((196,196),'T',60,'the note on objects and practice'),((252,257),'T',300,'the six traps'),((259,259),'N',0,'the lead-in to the matrix'),
 ((67,79),'T',700,'the thirteen writers: CE10\'s deliverable is the table of the writers; here each keeps his date and his side'),
 ((44,47),'T',420,'the four bodies of inscriptions'),((38,38),'T',70,'the Melsonby announcement'),((59,61),'T',200,'the laboratory'),
 ((91,91),'T',170,'the manuscripts and their scribes: CE27 treats them; the guides to saying with no source go to the records'),
 ((93,93),'T',80,'Welsh manuscripts'),((97,97),'T',100,'the two dates of a text: CE3 carries it'),((101,103),'T',170,'annals, laws and saints\' lives'),
 ((150,154),'T',180,'from the humanists to the philologists'),((162,164),'T',40,'two dispute boxes (the word Celt; where the languages arose): CE2 line 119 and CE4 are their homes')],
'CE2':[((175,204),'R',250,'the gazetteer (22 rows): the module keeps a table of the 12 places to place'),
 ((206,222),'R',20,'the table of the languages (13 rows): the timeline figure shows the same order'),((224,269),'R',30,'the table of name forms (40 rows) and its note')],
'CE3':[((184,224),'R',200,'the anchor-date table (33 rows) and its timeline: the module keeps the ten dates to memorise'),
 ((169,182),'R',300,'the twelve rules of the convention: copied to the reference page; the module keeps them shortened'),
 ((23,26),'T',150,'the phase dates as a list: the figure after them shows the same'),((32,32),'T',150,'the British and Irish schemes'),
 ((163,163),'T',120,'radiocarbon and the Hallstatt plateau: CE1 line 59 carries it')],
'CE4':[((31,31),'T',130,'what the old model rested on'),((41,41),'T',120,'Iberia'),((53,53),'T',120,'Cunliffe\'s move west'),((57,57),'T',110,'Tartessian'),((61,61),'T',100,'Koch in 2025'),
 ((96,98),'T',190,'Bell Beaker ancestry and the warning from Iberia'),((102,106),'T',250,'Patterson and others 2022: the list of peer reviewers goes to the records'),
 ((112,118),'T',380,'McColl and others 2026: the note on reception goes to the records')],
}
COURSE={'EG':'egypt','PE':'persia','NS':'norse','CE':'celts'}
GR=r'(?:attested|later tradition|consensus|contested|scientific|announced|conjecture|unsourced)'
def path(code): return glob.glob(f'{ROOT}/{COURSE[code[:2]]}/{code}-*.md')[0]
def wc(s): return len(s.split())
def analyse(code):
    L=open(path(code)).read().split('\n')
    end=next(i for i,l in enumerate(L) if l.startswith('## Self-test'))
    start=next(i for i,l in enumerate(L) if l.startswith('## '))
    fig=set(); inf=False
    for i,l in enumerate(L):
        if l.startswith('```'): fig.add(i); inf=not inf; continue
        if inf: fig.add(i)
    counted=lambda i: start<=i<end and i not in fig
    body=sum(wc(L[i]) for i in range(len(L)) if counted(i))
    used=set(); rows=[]
    for (a,b),act,keep,what in C[code]:
        idx=[i for i in range(a-1,b) if counted(i)]
        assert not (set(idx)&used),(code,a,b)
        used|=set(idx); w=sum(wc(L[i]) for i in idx)
        assert w>keep,(code,a,b,w,keep)
        rows.append((f'{a}' if a==b else f'{a} to {b}',act,w,keep,w-keep,what))
    # mechanical savings outside the listed lines
    d=t=s=li=0; nd=nt=0
    for i in range(len(L)):
        if not counted(i) or i in used: continue
        l=L[i]
        if l.startswith('**Where sources disagree.**') and wc(l)>90: d+=wc(l)-90; nd+=1
        elif not l.startswith('|'):
            for m in re.finditer(r'\*?[\[(]'+GR+r'[^\]\)]{0,200}[\])]\*?',l):
                if wc(m.group(0))>4: t+=wc(m.group(0))-4; nt+=1
            if i+2<len(L) and wc(l)<=25 and l.strip() and (L[i+1].startswith('```') or (not L[i+1].strip() and L[i+2].startswith('```'))) and re.search(r'figure|timeline|tree|line\b|side by side|drawn|below',l,re.I): li+=wc(l)
    return dict(code=code,body=body,rows=rows,listed=sum(r[4] for r in rows),disp=d,nd=nd,tags=t,nt=nt,lead=li)
if __name__=='__main__':
    out={}
    for code in C:
        a=analyse(code); after=a['body']-a['listed']-a['disp']-a['tags']-a['lead']; a['after']=after; out[code]=a
        print(f"{code}: body {a['body']} listed -{a['listed']} disputes>90 -{a['disp']} ({a['nd']}) tags>4w -{a['tags']} ({a['nt']}) lead-ins -{a['lead']} => {after} {'OK' if after<=LIMIT else 'OVER by '+str(after-LIMIT)}")
    json.dump(out,open('/home/claude/work/cuts.json','w'),indent=0)
