import json,re
from hs import db,n
BK={'b':'bukhari','m':'muslim','t':'tirmidhi','d':'abudawud','i':'ibnmajah'}
AR={'b':'البخاري','m':'مسلم','t':'الترمذي','d':'أبو داود','i':'ابن ماجه'}
def cands(r):
    b,x=BK[r[0]],int(r[1:]); return [h for h in db[b] if int(float(h.get('arabicnumber',h['hadithnumber'])))==x]
def cut(t,s,e):
    w=[x for x in t.split() if n(x).strip()]; k=[n(x).strip() for x in w]; s=n(s).split(); e=n(e).split()
    for i in range(len(k)):
        if k[i:i+len(s)]==s:
            for j in range(i+(0 if s!=e else 0),len(k)):
                if k[j:j+len(e)]==e: return ' '.join(w[i:j+len(e)])
H=[]
if 1:
    for l in open(__import__('pathlib').Path(__file__).resolve().parent.parent/'src/hspec.txt',encoding='utf8').read().strip().split('\n'):
        id,r,also,nar,cs,s,e,top,ben=l.split('|'); m=None
        for h in cands(r):
            m=cut(h['text'],s,e)
            if m: break
        if not m: print('!!',id,r,[h['text'][-500:] for h in cands(r)][:2]); continue
        m=re.sub('[\u200b-\u200f\u202a-\u202e"]','',m); m=re.sub(r'\s+ـ\s+',' – ',m); m=re.sub(r'\s+([،.؛])',r'\1',re.sub(r'\s+',' ',m)).strip(' .،'); m=m.replace('صلى الله عليه وسلم','ﷺ').replace('\ufffd\ufffdَلاَ','وَلاَ')
        g=[x for x in h.get('grades',[]) if x['name']=='Al-Albani']
        rs=[r]+([also] if also else [])
        if also:
            a=[x for x in cands(also) if n(' '.join(s.split()[:2])) in n(x['text'])or n(e) in n(x['text'])]
            if not a: print('?? also',id,also,[x['text'][-250:] for x in cands(also)][:2])
        if r[0] in 'bm': gr='متفق عليه' if also else 'صحيح'
        else:
            t=n(h['text']); tg=re.findall(r'هذا حديث ((?:حسن|صحيح|غريب|\s)+)',t); gr={'Sahih':'صححه الألباني','Hasan':'حسنه الألباني'}[g[0]['grade']]
            if r[0]=='t' and tg: gr=tg[0].strip()+' (قاله الترمذي)، و'+gr
        H.append(dict(id=id,t=m,n=nar,c=cs.split(','),src='، '.join(AR[x[0]]+' '+x[1:] for x in rs),g=gr,k=top,b=ben,u=[x for x in rs]))
    SL={'b':'bukhari','m':'muslim','t':'tirmidhi','d':'abudawud','i':'ibnmajah'}
    ASIDE={'sayf':n('وعيناه تذرفان'),'arbaa':n('فبدأ به'),'raya':n('أو ليأخذن الراية غدا')}
    fr={}
    for h in db['muslim']:
        a=h.get('arabicnumber',h['hadithnumber']); fr.setdefault(int(float(a)),[]).append(str(a))
    for h in H:
        if h['id'] in ASIDE:
            w=h['t'].split(); a=ASIDE[h['id']].split(); k=[n(x).strip() for x in w]
            i=next(i for i in range(len(w)) if k[i:i+len(a)]==a); w[i]='– '+w[i]; w[i+len(a)-1]+=' –'; h['t']=' '.join(w)
        u=[]
        for r in h['u']:
            x=r[1:]
            if r[0]=='m':
                v=fr[int(x)]; x+= 'a' if len(v)>1 or '.' in v[0] else ''
            u.append(f'https://sunnah.com/{SL[r[0]]}:{x}')
        h['u']=u
if __name__=='__main__':
    json.dump(H,open(__import__('pathlib').Path(__file__).resolve().parent.parent/'src/hadith.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(len(H)); 
    for h in H: print(h['id'],'|',h['src'],'|',h['g'],'|',h['t'])
