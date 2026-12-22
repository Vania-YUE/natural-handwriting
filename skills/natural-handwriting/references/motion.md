# From Rendered Glyphs to Playable Strokes

## 1. Standalone Proof Workflow

Use `scripts/preview.py` (Python 3.10+ standard library; optional `fontTools` adds glyph-coverage prechecks). The script embeds your local font and `--license` notice directly into a self-contained offline HTML file. Never put unrelated personal data or credentials into the plan JSON.

Start with a UTF-8 `plan.json` holding one logical line of text and an empty `strokes` array:

```json
{"text": "Hello", "lang": "en", "dir": "ltr", "strokes": []}
```

Generate the coordinate guide, trace strokes, then build the playable proof (use `-f` / `--force` only when intentionally overwriting an iterative file):

```sh
python /path/to/natural-handwriting/scripts/preview.py plan.json --font face.woff2 --license OFL.txt --guide --out grid.html
python /path/to/natural-handwriting/scripts/preview.py plan.json --font face.woff2 --license OFL.txt --out proof.html
```

1. **Inspect the guide grid**: Open `grid.html` in a real browser and wait for `button[data-state="guide"]`. SVG font size is `100`, baseline is `y = 0` (`y` grows downward), grid spacing is `10` units, and RTL `x` may be negative. Read coordinates from the grid axes rather than screenshot pixels. Re-sample whenever you change text, font, weight, or tracking.
2. **Trace open centerlines in writing order**: Add items to `strokes`. Every `d` must be an open SVG path starting with `M` followed by explicit `L`, `Q`, `C`, etc. Separate pen lifts into distinct stroke entries—never trace closed outer contours. Even short dots (`点`) need a short line/curve path. Add `part` labels for clarity and record provenance in `sources`.
3. **Iterate on coverage & crossing isolation**:
   - Re-run `--guide` to inspect numbered starting points and red centerlines on the glyph.
   - Build `proof.html` and open `proof.html#coverage` (reload after setting hash) to view the final combined mask state. Compare pixel-for-pixel against the normal idle view. Fix missed edges by refining the centerline or widening `width`; fix early bleed-through at intersections by narrowing `width` or adding a `clip` polygon.
4. **Verify live playback**: Open `proof.html` normally. Hover, click/tap, or focus + Enter replays once. Inspect `button[data-state]` transitions (`idle` → `writing` → `idle`, plus `guide`, `coverage`, `error`). When targeting an existing website or app, integrate the verified paths and timing into the real component rather than stopping at the standalone proof.

## 2. Stroke Data Reference & Script Examples

### Field Guide

| Field | Required | Default | Guidance |
| :--- | :--- | :--- | :--- |
| `part` | No | — | Human-readable label (e.g., `"H · crossbar"`, `"好 · 1 撇点"`, `"т · overline"`). |
| `d` | **Yes** | — | Open SVG centerline path (`M` + `L`/`Q`/`C`...). |
| `width` | No | `10` | Reveal mask width in SVG units (`8–14` for English/Russian cursive; `12–22` for Chinese brush calligraphy). |
| `ms` | No | length-based | Active writing duration in ms (`110–250` for dots/ticks; `220–400` for medium strokes; `400–650` for sweeping capital flourishes). |
| `gap` | No | `0` first, `85` after | Airborne pause before this stroke in ms. Set `0` with matched endpoints for continuous cursive joins; `40–65` for quick brush lifts / `牵丝`; `75–110` for normal lifts; `120–160` for inter-character jumps or delayed return marks. |
| `ease` | No | auto `pace()` | Optional monotonic CSS easing (`linear(...)`). Omit to let `pace()` automatically slow at sharp bends and cushion pen landing/lift. |
| `clip` | No | — | Polygon `[[x1,y1], [x2,y2], ...]` in the same SVG coordinates restricting where this stroke's mask can reveal ink—essential wherever a later stroke crosses an earlier one. |

### Concrete Examples Across Scripts

**English cursive (`H` flourish with crossing `clip` so crossbar stays hidden until stroke 3):**
```json
{
  "part": "H · flourish and left stem",
  "d": "M31 -43 C36 -25 22 -16 10 -19 C-1 -23 2 -48 22 -61 C42 -73 66 -73 64 -58 C62 -47 45 -22 29 6",
  "width": 13,
  "ms": 620,
  "gap": 0,
  "clip": [[-4, -78], [72, -78], [72, -46], [52, -23], [45, -23], [46, -15], [37, 12], [20, 12], [35, -14], [39, -23], [30, -23], [24, -14], [-4, -14]]
}
```

**Chinese brush calligraphy (`好 · 1 撇点` with `clip` isolating later `撇` and `横` crossings):**
```json
{
  "part": "好 · 1 撇点",
  "d": "M129 -69 C125 -55 121 -40 119 -32 C125 -27 134 -18 140 -7",
  "width": 18,
  "ms": 380,
  "gap": 140,
  "clip": [[120, -76], [140, -68], [131, -49], [126, -34], [137, -25], [150, -11], [141, 1], [130, -7], [128, -17], [122, -25], [113, -31], [116, -40], [119, -48]]
}
```

**Russian cursive (delayed stylistic `т` overline with natural return `gap`):**
```json
{
  "part": "т · overline",
  "d": "M259 -38 C266 -49 288 -33 298 -47",
  "width": 8,
  "ms": 135,
  "gap": 128
}
```

## 3. Visual QA & Production Integration

### Fast Automated Verification Loop

When a headless browser (e.g., Playwright / Chrome DevTools) is available, verify three objective checks before delivering:
1. **Coverage parity**: Capture `proof.html` (idle) and `proof.html#coverage`; compare ink pixels to confirm ~100% of glyph ink is revealed with no clipped corners.
2. **Step-by-step bleed check**: In `#coverage`, reveal `#ink > path` elements `1..k` incrementally and inspect a contact strip to catch any crossing where a later stroke peeks out prematurely.
3. **Playback & accessibility check**: Trigger playback via hover/click, confirm `mouseleave` does not cancel mid-run, re-entering mid-run does not restart, `prefers-reduced-motion: reduce` keeps text static, and switching back to idle produces zero layout/rasterization shift.

### Integrating Into Existing Web Apps

- Use an SVG `<mask maskUnits="userSpaceOnUse">` with `pathLength="1"` and drive ink reveal and pen tip from the same paths and timing schedule.
- Assign unique mask/clip IDs per component instance so multiple animations on one page do not collide.
- Keep real semantic text (`<text>` or accessible label) with accurate `lang` and `dir`; do not add extra keyboard tab stops to decorative headings or existing links.
- Hold active playback state outside CSS `:hover` so leaving mid-stroke lets the signature complete smoothly, and cancel/clean up animations cleanly on completion or reduced-motion change. Report only checks you actually ran.
