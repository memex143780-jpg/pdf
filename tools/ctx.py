import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from chk import pg,n
B={'إ':'الإصابة','س':'الاستيعاب','ن':'السير'}
for a in sys.argv[1:]:
    b,v,p1,p2,w=a.split('/',4)
    for p in range(int(p1),int(p2)+1):
        t=' '.join(pg.get((B[b],int(v),p),[])); i=-1;c=0
        while (i:=t.find(n(w).strip(),i+1))>=0 and c<3: print(f'[{b}{v}/{p}] {w}:',t[max(0,i-130):i+170]);c+=1
