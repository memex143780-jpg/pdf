import re,sys
from ex import *
D=re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u0640]')
def txt(b,i,j):
    s=' '.join(B[b][0][i:j+6]); s=re.sub(r'ms\d+|~~|###|[#$|*%]|Page(V00P000)','',s); s=re.sub(r'PageV0?(\d+)P0*(\d+)',r'[\1/\2]',s)
    s=re.sub(r'\[ ?\(?\d+\)? ?\]|«\d+»|-?صلى الله عليه وسلم-?',lambda m:'ﷺ' if 'صلى' in m[0] else '',s); return re.sub(r'\s+',' ',D.sub('',s))
if __name__=="__main__":
  for k in sys.argv[1:]:
      print('\n#######',k)
      for b,a in [('istiab',1500),('isaba',1700),('siyar',500)]:
          es=[(i,j) for i,j in ents(b,k) if j-i>9]
          if not es: continue
          nm=[e for e in es if re.match(r'[^بن]{0,30}',B[b][0][e[0]])]
          i,j=(es if k not in('ali','uthman') else [e for e in es if re.search(r'^\W*[\d( )\-|$#]*(علي بن أبي|عثمان بن عفان)',B[b][0][e[0]])] or es)[0]
          s=txt(b,i,j); print(f'-- {b}:',s[:a]); r=s[a:]
          o=[];t=0
          for m in re.finditer(r'[^.،:]{0,60}(توفي|توفيت|ومات|ماتت|مات سنة|قتل يوم|استشهد|وله (ثلاث|أربع|خمس|ست|سبع|ثمان|تسع)|روي له|مسنده)[^.]{0,110}',r):
              if t<700: o.append(m[0]); t+=len(m[0])
          print('   >>',' | '.join(o))
          p=re.findall(r'\[\d+/\d+\]',s[:a]); print('   pp',p)
