import json,re,sys
D=re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u200b-\u200f\u202a-\u202e]')
def n(s): return re.sub(r'\s+',' ',re.sub('[إأآٱ]','ا',re.sub(r'[^\w\s]','',D.sub('',s))).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي'))
db={b:json.load(open(__import__('pathlib').Path(__file__).resolve().parent.parent/f'downloads/hadith/{b}.json'))['hadiths'] for b in ['bukhari','muslim','tirmidhi','abudawud','nasai','ibnmajah']}
nn={b:[(h,n(h['text'])) for h in v] for b,v in db.items()}
def find(q,books=db):
    ws=[n(w) for w in q.split('+')]
    return [(b,h['hadithnumber'],h.get('arabicnumber',h['hadithnumber']),len(h['text'])) for b in books for h,t in nn[b] if all(w in t for w in ws)]
if __name__=='__main__':
    for q in open(sys.argv[1]).read().strip().split('\n'):
        r=find(q); print('*',q); print('   ',' '.join(f'{b[:3]}{x}' + (f'/{a}' if a!=x else '') for b,x,a,l in r[:14]))
