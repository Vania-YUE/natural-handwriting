# Fonts, Subsetting & Script Evidence

## 1. Choosing Embeddable Fonts

Select fonts matching the target script, exact characters, and aesthetic (signature cursive, calligraphy brush, school handwriting). Prefer primary repositories (author repos, foundries, or [Google Fonts](https://github.com/google/fonts)). Record the source URL, version, and license text. Verify that the license permits embedding, subsetting, and redistribution before bundling; pass the license notice to `scripts/preview.py --license`.

### Tested SIL OFL 1.1 Starter Fonts

All fonts below are hosted in `github.com/google/fonts/tree/main/ofl/` under the **SIL Open Font License 1.1** and work cleanly with `preview.py`:

| Script / Use Case | Recommended Fonts (OFL 1.1) | Best For |
| :--- | :--- | :--- |
| **English / Latin** | **Alex Brush** (`ofl/alexbrush`), **Great Vibes** (`ofl/greatvibes`), **Allura** (`ofl/allura`), **Dancing Script** (`ofl/dancingscript`), **Caveat** (`ofl/caveat`) | Flowing brush signatures (`Alex Brush`), ornate calligraphic flourishes (`Great Vibes`), sleek penmanship (`Allura`), casual handwritten notes (`Caveat`) |
| **Chinese (Simplified / Traditional)** | **Ma Shan Zheng 马善政毛笔楷书** (`ofl/mashanzheng`), **Zhi Mang Xing 志莽行书** (`ofl/zhimangxing`), **Liu Jian Mao Cao 刘建毛草** (`ofl/liujianmaocao`), **Long Cang 龙藏体** (`ofl/longcang`) | Clear calligraphic brush signatures (`Ma Shan Zheng`), expressive running-script signatures (`Zhi Mang Xing`), wild cursive (`Liu Jian Mao Cao`), sleek brush pen (`Long Cang`) |
| **Russian / Cyrillic** | **Great Vibes** (`ofl/greatvibes`), **Marck Script** (`ofl/marckscript`), **Caveat** (`ofl/caveat`), **Bad Script** (`ofl/badscript`), **Pacifico** (`ofl/pacifico`) | Classical Cyrillic cursive signatures (`Great Vibes`), relaxed pen handwriting (`Marck Script`, `Caveat`) |

Render the full target string in the candidate font at target size and contrast. Check glyph coverage, local forms, letter joins, diacritic clarity, and shaping—codepoint presence alone does not guarantee clean ligatures or positioning.

### Subsetting Fonts (Essential for Chinese / CJK)

Full CJK fonts are often 4–12 MB; subsetting to the exact signature text shrinks them to **1–15 KB** so offline HTML proofs stay lightweight and instant to load. Keep OpenType layout features (`--layout-features=*`), and under SIL OFL 1.1 rename `name` table entries (IDs 1, 4, 6, 16) whenever a font declares a Reserved Font Name:

```python
from fontTools.subset import main as subset_main
from fontTools.ttLib import TTFont

subset_main([
    "MaShanZheng-Regular.ttf",
    "--text=你好",
    "--output-file=nihao_sub.ttf",
    "--layout-features=*",
])
with TTFont("nihao_sub.ttf") as f:
    for rec in list(f["name"].names):
        if rec.nameID in (1, 4, 16):
            f["name"].setName("Nihao Demo", rec.nameID, rec.platformID, rec.platEncID, rec.langID)
        elif rec.nameID == 6:
            f["name"].setName("NihaoDemo-Regular", rec.nameID, rec.platformID, rec.platEncID, rec.langID)
    f.flavor = "woff2"  # requires brotli; otherwise save as .ttf
    f.save("nihao.woff2")
```

Always re-render after subsetting to verify glyphs and shaping still match the original font, and bundle the original `OFL.txt` notice.

## 2. Verifying Stroke Order & Signature Craft

Use live demonstrations or official references from the same language, region, and calligraphic style. Static outlines show shape, not stroke chronology.

- **Chinese (`zh-Hans` / `zh-Hant`)**:
  - Distinguish Simplified vs. Traditional and regional norms. Mainland China: [《通用规范汉字笔顺规范》](https://www.moe.gov.cn/jyb_sjzl/ziliao/A19/202103/W020210318300204215237.pdf). Taiwan: [教育部笔顺学习网](https://stroke-order.learningweb.moe.edu.tw/).
  - **Calligraphy & signatures**: For `楷书` / `毛笔楷行` (e.g., `Ma Shan Zheng`), preserve exact stroke order (`先横后竖`, `先撇后捺`, `从左到右`, `从上到下`, `先外后内`), honor `顿笔` turns (e.g., `撇点`, `横钩`, `竖钩`), and isolate every crossing with `clip` polygons so intersecting strokes never appear early. For `行书` / `草书` (`Zhi Mang Xing`, `Liu Jian Mao Cao`), consult running-script exemplars (`行书笔顺` / `连笔牵丝`) rather than blindly welding kaishu paths together.
- **English & Latin scripts (`en`, `fr`, `de`, `es`, ...)**:
  - Consult cursive letter-formation / `ductus` references for the chosen style (brush cursive, Copperplate, Spencerian, print handwriting).
  - **Signature mechanics**: Start capitals with natural entry flourishes; keep connected lowercase segments continuous (`gap: 0` with matched endpoints) or use brief brush lifts (`gap: 45–65ms`) when a brush script lifts at hairlines (`l`, `h`, `o`); return after completing the stem or word to place `i`/`j` dots and `t`/`H` crossbars (`gap: 90–140ms`). Check accented letters (`é`, `ñ`, `ü`, `İ`) individually instead of deferring every diacritic to word end.
- **Russian & Cyrillic (`ru`, `uk`, `bg`, ...)**:
  - Consult the [Middlebury Russian handwriting guide](https://www.middlebury.edu/institute/sites/default/files/2021-01/Russian-handwriting-and-pronounciation-guide.pdf) and search `прописи`, `порядок написания`, `соединение букв` for specific letter pairs.
  - Verify capital entry loops, lowercase connection hooks (`л`, `м`, `я`), descender returns (`р`, `у`, `д`), and delayed marks (`й` breve, `ё` dots, optional stylistic `т` overline or `ш` underline depending on glyph form).
- **Japanese & Korean (`ja`, `ko`)**:
  - Japanese: search `書き順` / `筆順` / `ひらがな` and cross-check kanji strokes with [KanjiVG](https://kanjivg.tagaini.net/). Verify local kanji forms and kana connections separately.
  - Korean: search `한글 획순` / `글자 쓰는 순서` for exact jamo stroke order inside each syllable block—never treat a whole syllable as one stroke.
- **Arabic, Persian & RTL connected scripts (`ar`, `fa`, `ur`)**:
  - Lock script style (Naskh, Ruq'ah, Nastaliq) and search native writing demos (`طريقة كتابة الحروف`). Use [W3C ALREQ](https://www.w3.org/TR/alreq/) for shaping/direction checks. Keep logical string order with `"dir": "rtl"` so the layout engine handles bidi shaping; never reverse characters or mirror paths.
- **Other scripts & mixed-direction text**:
  - Identify grapheme clusters, ligatures, diacritics, baselines, and direction. In Indic scripts (e.g., Devanagari), logical codepoint order, visual order, and writing order differ—trace by orthographic unit after final shaping.

## 3. Recording Auditable Sources

Store concise evidence entries in the plan's `sources` array (kept in JSON, not displayed in the UI):
- Font name, version/subset note, and upstream repo URL
- Authoritative stroke-order or cursive reference URL (with page/entry if applicable)
- Explicit distinction between verified standard stroke order and artistic choices (flourishes, custom lifts, decorative overlines, pacing)
