# pdf

## موسوعة الصحابة

صفحة عربية تفاعلية عن الصحابة رضي الله عنهم: 30 ترجمة، و59 حديثًا، وتصنيفات وبحث، ورحلة يومية، واختبارات، وإنجازات.

- `index.html`: الصفحة الجاهزة، تُفتح مباشرة في المتصفح أو عبر GitHub Pages (الفرع `main`، المجلد `/ (root)`).
- `src/`: القالب، ونصوص التراجم والأسئلة، والأحاديث. التعديل يكون هنا.
- `tools/build.py`: يعيد بناء الصفحة من `src/`: `python3 tools/build.py`
- `tests/`: فحوص بـ Playwright: `node tests/pages.js` و`node tests/sync.js`

خارج claude.ai يُحفظ التقدّم في متصفح الجهاز نفسه فقط.

### أدوات التوثيق

`tools/chk.py` يقارن أخبار التراجم بصفحات الكتب، و`tools/hbuild.py` يبني `src/hadith.json` من `src/hspec.txt`. تحتاجان إلى ملفات غير محفوظة هنا لكبر حجمها:

- `downloads/hadith/`: ملفات `fawazahmed0/hadith-api` (بأسماء `bukhari.json` و`muslim.json` و`tirmidhi.json` و`abudawud.json` و`nasai.json` و`ibnmajah.json`).
- `downloads/books/`: نصوص OpenITI (بأسماء `isaba.txt` و`istiab.txt` و`siyar.txt`).

التراجم والقصص ملخّصة من كتبها، وتحسن مراجعتها من مختص قبل نشرها.
