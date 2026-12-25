import re,sys
N={'abubakr':'عبد الله بن عثمان بن عامر|أبو بكر الصديق','umar':'5752-|عمر بن الخطاب- أمير','uthman':'عثمان بن عفان','ali':'علي بن أبي طالب','talha':'طلحة بن عبيد الله','zubayr':'الزبير بن العوام','abdurrahman':'عبد الرحمن بن عوف','saad':'سعد بن أبي وقاص|سعد بن مالك بن أهيب|سعد بن مالك بن وهيب','said':'سعيد بن زيد بن عمرو','abuubayda':'أبو عبيدة بن الجراح|عامر بن عبد الله بن الجراح','khalid':'خالد بن الوليد','abuhurayra':'أبو هريرة','bilal':'بلال بن رباح','salman':'سلمان الفارسي|سلمان أبو عبد الله','musab':'مصعب بن عمير','ibnabbas':'عبد الله بن عباس|عبد الله بن العباس','ibnmasud':'عبد الله بن مسعود','muadh':'معاذ بن جبل','zayd':'زيد بن ثابت بن الضحاك|زيد بن ثابت','abudharr':'أبو ذر','hamza':'حمزة بن عبد المطلب','jafar':'جعفر بن أبي طالب','anas':'أنس بن مالك بن النضر','ibnumar':'عبد الله بن عمر بن الخطاب','ubayy':'أبي بن كعب','khadija':'خديجة','aisha':'عائشة بنت أبي بكر|عائشة بنت الصديق|عائشة أم','fatima':'فاطمة الزهراء|فاطمة بنت رسول|فاطمة بنت سيد','hafsa':'حفصة بنت عمر','asma':'أسماء بنت أبي بكر'}
B={}
for b in ['isaba','siyar','istiab']:
    L=open(__import__('pathlib').Path(__file__).resolve().parent.parent/f'downloads/books/{b}.txt',encoding='utf8').read().split('\n'); H=[i for i,l in enumerate(L) if l.startswith('### ')]
    B[b]=(L,H)
def ents(b,k):
    L,H=B[b]
    for n,i in enumerate(H):
        if re.search(N[k],L[i][:90]): yield i,(H[n+1] if n+1<len(H) else len(L))
if __name__=='__main__':
    for k in N:
        print('#',k)
        for b in B:
            for i,j in ents(b,k): 
                pg=next((l for l in B[b][0][i:] if 'PageV' in l),'')
                print('  ',b,i,j-i,re.search(r'PageV\d+P\d+',pg)[0],B[b][0][i][:75])
