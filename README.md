# Natural Handwriting

[简体中文](README.zh-CN.md) · [Demos](#demos) · [Install](#install) · [Try It](#try-it) · [Rebuild Locally](#rebuild-the-demos-without-an-agent)

A cross-agent **Agent Skill** that makes text write itself stroke by stroke — built for **English**, **Chinese**, **Russian**, and other scripts. Works out of the box with **Claude Code**, **OpenAI Codex**, **Antigravity**, **Cursor**, **Gemini CLI**, **Windsurf**, **GitHub Copilot**, and any [Agent Skills](https://agentskills.io)–compatible assistant.

Give your agent a word, a language, and a style. Instead of fake horizontal wipes, hollow-outline tracing, or typewriter fades, it selects an embeddable open-licensed typeface, subsets large fonts (like CJK) to a few kilobytes, verifies authentic stroke order and cursive joins, traces open pen centerlines with curvature-adaptive pacing and crossing masks, and delivers a replayable offline HTML proof or in-place web component.

---

## Demos

Open any offline HTML demo in a browser (`demo/hello.html`, `demo/nihao.html`, `demo/privet.html`). Hover, tap, or focus and press Enter to replay. Moving the pointer away lets the signature finish uninterrupted. With `prefers-reduced-motion` enabled, the word stays cleanly static.

### English · `Hello`

![Hello written in English brush cursive, with a sweeping capital H flourish, smooth lowercase brush lifts, and a delayed crossbar](demo/hello.gif)

**Hello** uses a renamed 3.4 KB subset of [Alex Brush](https://github.com/google/fonts/tree/main/ofl/alexbrush) (SIL OFL 1.1). Watch the pen trace the sweeping left flourish of **H**, drop the right stem, lift back for the crossbar without leaking ink across intersections, then glide through **e-l-l-o** into the final exit flick.
Files: [hello.json](demo/hello.json) · [hello.html](demo/hello.html) · [hello.woff2](demo/hello.woff2)

### 中文 · `你好`

![你好 written in Chinese calligraphy brush strokes following standard stroke order, with crisp brush pauses and zero early ink bleed at crossings](demo/nihao.gif)

**你好** (“Hello” in Chinese) uses a renamed 1.45 KB subset of [Ma Shan Zheng 马善政毛笔楷书](https://github.com/google/fonts/tree/main/ofl/mashanzheng) (SIL OFL 1.1). All 13 strokes follow mainland China’s standard stroke order ([《通用规范汉字笔顺规范》](https://www.moe.gov.cn/jyb_sjzl/ziliao/A19/202103/W020210318300204215237.pdf)), slowing naturally into `顿笔` corners (such as `撇点` and `竖钩`) while `clip` polygons keep crossing strokes completely hidden until their turn.
Files: [nihao.json](demo/nihao.json) · [nihao.html](demo/nihao.html) · [nihao.woff2](demo/nihao.woff2)

### Русский · `Привет`

![Привет written in Russian cursive, with a looped capital П and a final stroke above т](demo/privet.gif)

**Привет** (“Hello” in Russian) uses a renamed 7.7 KB subset of [Great Vibes](https://github.com/google/fonts/tree/main/ofl/greatvibes) (SIL OFL 1.1). Watch the pen slow around the capital **П** loop, connect the lowercase cursive letters smoothly, lift naturally, and return to place the final line above **т**.
Files: [privet.json](demo/privet.json) · [privet.html](demo/privet.html) · [privet.woff2](demo/privet.woff2)

---

## Install

`natural-handwriting` follows the open [Agent Skills](https://agentskills.io) layout (`skills/natural-handwriting/SKILL.md`), includes a native Claude Code plugin manifest (`.claude-plugin/`), and keeps OpenAI Codex UI metadata (`agents/openai.yaml`).

### One-line install (Recommended · All major agents)

Works with **Claude Code**, **Codex**, **Antigravity**, **Cursor**, **Gemini CLI**, **Windsurf**, **GitHub Copilot**, **OpenCode**, and more:

```sh
npx skills add Vania-YUE/natural-handwriting
```

### Agent-specific installation

| Agent | Install Command or Path | How to Invoke |
| :--- | :--- | :--- |
| **Claude Code** | `/plugin marketplace add Vania-YUE/natural-handwriting`<br>`/plugin install natural-handwriting@natural-handwriting`<br>*(or copy `skills/natural-handwriting` to `~/.claude/skills/` or `.claude/skills/`)* | Auto-triggers from prompt, or `/natural-handwriting` |
| **OpenAI Codex** | `$skill-installer install https://github.com/Vania-YUE/natural-handwriting/tree/main/skills/natural-handwriting`<br>*(or copy to `~/.codex/skills/` or `.agents/skills/`)* | Auto-triggers from prompt, or `$natural-handwriting` |
| **Antigravity** | Copy `skills/natural-handwriting` into `.agents/skills/` (workspace) or `~/.gemini/config/skills/` (global) | Auto-triggers from prompt |
| **Cursor** | Copy `skills/natural-handwriting` into `.agents/skills/` or `.cursor/skills/` (workspace) or `~/.cursor/skills/` (global) | Auto-triggers from prompt |
| **Gemini CLI** | Copy `skills/natural-handwriting` into `.gemini/skills/` (workspace) or `~/.gemini/skills/` (global) | Auto-triggers via `activate_skill` |
| **Manual / Other** | Clone this repo or download the release ZIP, then place `skills/natural-handwriting/` (keeping `SKILL.md`, `assets/`, `references/`, `scripts/`, `agents/` together) in your agent's skills directory | Reference `natural-handwriting` in your prompt |

> Choose one install location per project (global **or** project-local) to avoid duplicate skill entries.

---

## Try It

**English signature animation**

```text
Use natural-handwriting to animate my English signature "Alex Rivera" in a
flowing cursive script. Pick an open-licensed font, delay the dot on "i",
and give me an offline HTML proof plus editable stroke JSON.
```

**Chinese brush / running-script signature**

```text
用 natural-handwriting 把「春风十里」做成自然的中文毛笔手写签名动画。
按规范笔顺逐笔书写，把字体裁剪成轻量 woff2，交叉处不要提前漏墨，输出离线 HTML 和笔画 JSON。
```

**Russian cursive signature**

```text
Use natural-handwriting to animate “Привет” in Russian cursive. Pick an
embeddable font, verify the letter joins, add natural pen lifts, and give
me an offline HTML file and the editable stroke plan.
```

**Integrate into a live website wordmark**

```text
Make the wordmark in my site header write itself smoothly on hover. Keep
the existing font and alignment, finish the signature if the pointer leaves
early, and respect prefers-reduced-motion.
```

**Stroke-order teaching**

```text
Show how to write 十, one stroke at a time. Follow the mainland Chinese
school standard and cite the source. Pause between strokes and keep the
vertical stroke hidden while the horizontal crosses it.
```

The skill also auto-activates when your prompt asks for visible stroke-by-stroke pen motion, signature replay, or adjustments such as “slow down the last loop.” Static font swaps, OCR, e-signing, and typewriter reveals stay out of scope unless you explicitly ask for visible pen strokes.

---

## Rebuild the Demos Without an Agent

Clone this repository and run any command below from the repo root. Requires **Python 3.10+** (standard library only) and a modern browser. `fontTools` is optional for glyph-coverage checks. On Windows, replace `python3` with `py -3`.

```sh
# English · Hello
python3 skills/natural-handwriting/scripts/preview.py demo/hello.json --font demo/hello.woff2 --license demo/OFL-AlexBrush.txt --out hello-proof.html

# Chinese · 你好
python3 skills/natural-handwriting/scripts/preview.py demo/nihao.json --font demo/nihao.woff2 --license demo/OFL-MaShanZheng.txt --out nihao-proof.html

# Russian · Привет
python3 skills/natural-handwriting/scripts/preview.py demo/privet.json --font demo/privet.woff2 --license demo/OFL.txt --out privet-proof.html
```

- Pass `--guide` to inspect the 100-unit coordinate grid and numbered stroke paths.
- Open `<proof>.html#coverage` (and reload) to compare full mask coverage against the idle glyph.
- Pass `--force` (`-f`) only when you want to overwrite an existing output file.

### Adapt to your own text

1. Create a new JSON file with `text`, `lang`, `dir`, and `"strokes": []`, and pick an embeddable font (each bundled `.woff2` is subsetted to its demo characters only).
2. Run `preview.py` with `--guide` and inspect the shaped word on the 100-unit grid.
3. Trace one open SVG centerline (`d`) per pen movement in real writing order. Tune `width`, `ms`, `gap`, and optional `clip` polygons at crossings (see [hello.json](demo/hello.json), [nihao.json](demo/nihao.json), and [privet.json](demo/privet.json)).
4. Re-render without `--guide`, verify `#coverage` against the static glyph, and test live playback. See [references/writing.md](skills/natural-handwriting/references/writing.md) and [references/motion.md](skills/natural-handwriting/references/motion.md) for full details.

---

## Sources and Licenses

- **Skill, code, documentation, and original pen paths**: [MIT License](LICENSE).
- **English demo (`Hello`)**: renamed subset of [Alex Brush](https://github.com/google/fonts/tree/main/ofl/alexbrush) under [SIL Open Font License 1.1](demo/OFL-AlexBrush.txt).
- **Chinese demo (`你好`)**: renamed subset of [Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng) under [SIL Open Font License 1.1](demo/OFL-MaShanZheng.txt); stroke order verified against [《通用规范汉字笔顺规范》](https://www.moe.gov.cn/jyb_sjzl/ziliao/A19/202103/W020210318300204215237.pdf).
- **Russian demo (`Привет`)**: renamed subset of [Great Vibes](https://github.com/google/fonts/tree/main/ofl/greatvibes) under [SIL Open Font License 1.1](demo/OFL.txt); letterforms referenced from the [Middlebury Russian handwriting guide](https://www.middlebury.edu/institute/sites/default/files/2021-01/Russian-handwriting-and-pronounciation-guide.pdf).
