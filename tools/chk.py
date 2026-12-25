import re,sys,json
ROOT=__import__('pathlib').Path(__file__).resolve().parent.parent
from hs import n,db
D=re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u0640]')
pg={}
for b,f in(('الإصابة','isaba'),('الاستيعاب','istiab'),('السير','siyar')):
    t=open(ROOT/f'downloads/books/{f}.txt',encoding='utf8').read(); last=0
    for m in re.finditer(r'PageV(\d+)P(\d+)',t):
        pg[b,int(m[1]),int(m[2])]=n(re.sub(r'ms\d+|~~|[#|$%*]',' ',D.sub('',t[last:m.start()]))).split(); last=m.end()
stop=set(n('من في على إلى عن أن إن كان كانت وهو وهي هو هي قال وقيل قيل ثم لما بن بنت أبي أبو النبي الله رسول وقد قد له به لم على أقف تاريخ منصوص المعتمدة هنا المصادر غير ذلك').split())
def stem(w): 
    w=re.sub('^(وال|فال|بال|لل|ال|و|ف|ب|ل)(?=...)','',w); return re.sub('(ها|هم|ه|ا|ون|ين|ات|ي)$','',w) if len(w)>4 else w
k='';low=0
for f in ('bios1.txt','bios2.txt'):
  for l in open(ROOT/'src'/f,encoding='utf8'):
    if l[0]=='#': k=l[1:].split('|')[0]
    if l[0]=='q' or '@' not in l: continue
    x,s=l.strip().rsplit('@',1)
    for one in s.split('، '):
        m=re.match(r'(الإصابة|الاستيعاب|السير) (\d+)/(\d+)$',one)
        if not m: continue
        b,v,p=m[1],int(m[2]),int(m[3])
        W=[w for w in n(re.sub('[^\u0600-\u06ff ]',' ',x.split(':',1)[1])).split() if w not in stop and len(w)>2]
        def sc(p):
            P=set(map(stem,pg.get((b,v,p),[]))); mis=[w for w in W if stem(w) not in P]; return 1-len(mis)/max(1,len(W)),mis
        r=sc(p); best=max(range(max(1,p-6),p+13),key=lambda q:sc(q)[0])
        print(f'{r[0]:.2f}',k,one,'|',x[:110],'| ناقص:',' '.join(r[1]),'| best',best,f'{sc(best)[0]:.2f}')
