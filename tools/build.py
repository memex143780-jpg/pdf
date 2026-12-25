# python3 tools/build.py : src/ -> index.html
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent; SRC=ROOT/'src'
s=''.join(open(SRC/f,encoding='utf8').read() for f in('bios1.txt','bios2.txt'))
C=[]
def sp(x): a,_,b=x.rpartition('@'); return [a,b] if a else [b,'']
for blk in re.split(r'^#',s,flags=re.M)[1:]:
    L=blk.strip().split('\n'); id,name,laqab,kunya,tribe,cats,g=L[0].split('|')
    c=dict(id=id,name=name,laqab=laqab,kunya=kunya,tribe=tribe,cats=cats.split(','),g=g,facts=[],quiz=[])
    if id in('abubakr','umar','khalid'): c['cats'].append('kuttab')
    for l in L[1:]:
        k,v=l.split(':',1)
        if k=='f': c['facts'].append(sp(v))
        elif k=='q':
            q=v.split('|'); assert len(q)==5 and len(set(q))==5,(id,v); c['quiz'].append(dict(q=q[0],o=q[1:]))
        elif k in('nasab','born','died','s'): c[k]=sp(v)
        else: c[k]=v
    assert len(c['quiz'])==5,id; assert all(f[1] for f in c['facts']),id; assert c['s'][1] and c['nasab'][1] and c['died'][1],id
    C.append(c)
H=json.load(open(SRC/'hadith.json',encoding='utf8')); ids={c['id'] for c in C}
for h in H: assert set(h['c'])<=ids,h['id']
print(len(C),len(H),{k:sum(k in c['cats'] for c in C) for k in 'rashidun ashara sabiqun muhajirun ansar ruwat ulama qada kuttab sahabiyyat ummahat'.split()})
print([c['id'] for c in C if not any(c['id'] in h['c'] for h in H)])
d='const COMPANIONS = '+json.dumps(C,ensure_ascii=False,indent=0)+';\nconst HADITHS = '+json.dumps(H,ensure_ascii=False,indent=0)+';'
t=(SRC/'template.html').read_text(encoding='utf8')
(ROOT/'index.html').write_text(t.replace('/*DATA*/',d),encoding='utf8')
