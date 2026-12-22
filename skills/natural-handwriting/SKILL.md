---
name: natural-handwriting
description: >-
  Create or refine stroke-by-stroke handwriting animations, animated signatures,
  animated calligraphy, and self-writing wordmarks in English, Chinese, Russian,
  and other scripts. Use when a user asks for natural pen motion, authentic
  stroke order, brush or cursive rhythm, pen lifts, or hover/tap handwriting
  replay, or adjusts timing, pauses, or completion behavior on an existing
  handwriting animation. 逐笔手写动画、中英文与俄语签名动效、毛笔字笔顺演示、
  让字标像真人一笔一笔写出来。Анимация рукописного текста и подписи по штрихам.
  Skip static font selection, OCR, e-signing, typewriter reveals, or generic
  logo transitions unless visible pen strokes are requested.
license: MIT
compatibility: >-
  Python 3.10+ (standard library) and a modern browser for offline HTML proofs;
  optional fontTools (and brotli) for glyph coverage checks and WOFF2 subsetting.
metadata:
  author: Vania-YUE
  version: "1.1.0"
---

# Natural Handwriting

Communicate and write delivery notes in the user's language. Confirm that the user wants text revealed stroke by stroke like a live pen or brush. Within an active handwriting task, short follow-ups ("slow down the final loop", "keep writing after mouseleave") continue the current deliverable. Do not auto-trigger animations for static font swaps, OCR, e-signing, static stroke-order charts, or typewriter effects; when invoked explicitly, follow the requested scope.

Start as soon as the user provides text. Preserve the original string verbatim and prioritize a runnable animation: integrate in place when working inside an existing app, or deliver a self-contained offline HTML proof alongside the editable stroke JSON when standalone. Stop earlier if the user only asked for font candidates, stroke order, or a plan.

## 1. Lock Text, Typeface & Stroke Evidence

1. **Read the exact text**: Identify script, language (`lang`), region, style (cursive signature, brush calligraphy, school teaching), and reading direction (`dir`). Preserve capitalization, combining marks, diacritics, punctuation, and mixed-script order. Ask only when an ambiguity changes how a character is written and cannot be inferred from context.
2. **Choose & prepare an embeddable font**: Check the project's or user's existing font first. Otherwise consult [references/writing.md](references/writing.md) for verified open-licensed (SIL OFL) English, Chinese, and Russian handwriting fonts and native-language lookup sources. Render the full string to check glyph coverage, joins, diacritics, and license permissions. Never upload private user text to third-party online font previewers. For large fonts (especially CJK), subset to the exact characters (`fontTools.subset` to `.woff2`/`.ttf`) and rename modified subsets if OFL Reserved Font Names apply.
3. **Verify stroke order & signature choices**: Separate standard teaching stroke order from artistic signature flourishes. Verify entry points, directions, bends, joins, lifts, and delayed marks against native references for the target region. Record what sources prove vs. what is artistic styling in the plan's `sources` array.

## 2. Trace Centerlines, Rhythm & Crossings

1. **Measure on the rendered glyph**: Lock final font, tracking, weight, language, and layout engine before tracing. Use `scripts/preview.py` with `--guide` to generate the 100-unit SVG coordinate grid, then trace open centerlines (`M` plus `L`/`Q`/`C` commands) in true writing order. Font contour storage order is not stroke order. Avoid hollow outline tracing, horizontal wipes, or per-character fades.
2. **Follow script-specific signature mechanics** (details & JSON examples in [references/motion.md](references/motion.md)):
   - **English & Latin cursive**: Sweep decorative capital flourishes with natural bend deceleration; join lowercase runs seamlessly (`gap: 0` with matched endpoints) or use light brush lifts (`gap: 45–65ms`); return after the body to add `i`/`j` dots and `t`/`H` crossbars (`gap: 90–140ms`); add `clip` polygons at stem and loop crossings.
   - **Chinese brush & running script**: Follow regional stroke order (`笔顺`, e.g., mainland GB / Taiwan MOE) or matching `行书/草书` exemplars; use wider masks (`width: 12–22`) for brush swells; pause naturally between strokes (`gap: 70–140ms`, or `30–50ms` for connected `牵丝` transitions); isolate every `横`/`竖`/`撇`/`捺` crossing with tight `clip` polygons so later strokes never bleed early.
   - **Russian & Cyrillic cursive**: Honor looped capitals, lowercase connector hooks (`л`, `м`, `я`), ascender/descender returns, and delayed diacritics (`й` breve, `ё` dots, optional `т` overline or `ш` underline) with `clip` protection at crossings.
3. **Pace like a real hand**: Rely on curvature-adaptive easing (`pace()`) or monotonic `linear()` stops so the pen eases into ink, accelerates along sweeping arcs, and slows through sharp bends and `顿笔` corners. Lift and pause only where the pen genuinely leaves the paper. Keep ink reveal and pen tip bound to the same path and timeline.
4. **Respect interactive UX**: Wordmarks and signatures rest fully visible by default. Hover, tap, or keyboard activation plays once; moving away lets the stroke finish; re-entering mid-play does not restart until the final stroke settles. Honor `prefers-reduced-motion`, preserve semantic text and native click/link behavior, and avoid unsolicited control chrome.

## 3. Verify Visually & Deliver

Inspect the real rendered output in a browser:
- Check `--guide` to confirm stroke numbering and centerline alignment.
- Open `<proof>.html#coverage` and compare against the idle unmasked glyph until coverage reaches ~100% with zero clipped edges or deformations.
- Step through strokes (or inspect playback frames) to verify zero early ink bleed at crossings, clean pen lifts, smooth corner deceleration, and zero jump when settling back to idle.
- Test rapid mouseleave/re-enter, replay, touch/keyboard trigger, `prefers-reduced-motion`, and font-load fallback.

Deliver the runnable HTML/component and editable stroke JSON, with brief notes stating the font and license, stroke-order references vs. artistic choices, entry point, and what was verified.
