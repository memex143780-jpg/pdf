import sys,re
from hbuild import cands,n
for a in sys.argv[1:]:
    r,q=a.split(':'); 
    for h in cands(r):
        t=n(h['text']); i=t.find(n(q)); 
        if i>=0: print(f'[{r}]',t[max(0,i-150):i+420],'\n'); break
    else: print('--',r,'NOT',[n(h['text'])[-200:] for h in cands(r)][:1])
