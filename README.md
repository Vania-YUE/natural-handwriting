# Natural Handwriting

[简体中文](README.zh-CN.md) · [Install](#install) · [Download the interactive demo](https://github.com/Vania-YUE/natural-handwriting/releases/latest/download/privet.html)

A Codex skill for making text write itself. Give Codex a word, a language, and a style. It looks for a suitable typeface and handwriting references, traces the pen paths, and builds an animation you can replay.

![Привет written in Russian cursive, with a looped capital П and a final stroke above т](demo/privet.gif)

**Привет** means “Hello” in Russian. Watch the pen slow around the loops, lift between strokes, then return to add the line above **т**. The ten paths follow this particular lettering. They illustrate one artistic interpretation of Russian cursive.

Open the downloaded HTML in a browser. Hover, tap, or focus the word and press Enter. Moving away lets the pen finish. With reduced motion enabled, the word stays still. The demo works offline.

## Install

### With Codex

Paste this into Codex using the [skill installer](https://github.com/openai/skills/tree/main/skills/.system/skill-installer).

```text
$skill-installer install https://github.com/Vania-YUE/natural-handwriting/tree/main/skills/natural-handwriting
```

Restart Codex and type `$natural-handwriting` to select the skill.

### From a ZIP

1. [Download natural-handwriting.zip](https://github.com/Vania-YUE/natural-handwriting/releases/latest/download/natural-handwriting.zip) and extract it.
2. Copy the `natural-handwriting` folder into `$CODEX_HOME/skills/`. The default is `~/.codex/skills/` on macOS and Linux or `%USERPROFILE%\.codex\skills\` on Windows.
3. Check that `natural-handwriting/SKILL.md` is directly inside the skills directory. Keep `assets/`, `references/`, `scripts/` and `agents/` alongside it. Restart Codex.

For one project only, copy [the same folder](skills/natural-handwriting/) into the project's `.agents/skills/` instead. Choose one installation location per project to avoid duplicate entries.

## Try it

```text
$natural-handwriting Animate “Привет” in Russian cursive. Find a font
I can embed, check the letter joins, and make the pen lift naturally.
Give me an offline HTML file and the editable stroke plan.
```

```text
Make the wordmark in my site header write itself on hover. Keep the
current typeface and alignment. Finish the signature if I move away.
```

```text
$natural-handwriting Show how to write 十, one stroke at a time.
Use a mainland Chinese school reference and cite it. Pause between
strokes and keep the vertical stroke hidden until the horizontal ends.
```

The skill can also be selected from context when a request describes visible pen motion. Follow-ups such as “slow down the last loop” work in an active handwriting task. For a font change, OCR, electronic signing, or a typewriter effect, use the corresponding workflow. Explicit invocation is the most reliable way to select this skill.

## Rebuild the demo without Codex

Clone or download this repository and run the following from its root. The renderer needs Python 3.10+ and a modern browser. FontTools is optional for glyph checks. On Windows, `py -3` can replace `python3`.

```sh
python3 skills/natural-handwriting/scripts/preview.py demo/privet.json --font demo/privet.woff2 --license demo/OFL.txt --out proof.html
```

Open `proof.html` locally. The script writes a new file and refuses to overwrite an existing one. To inspect the numbered paths, run the same command with `--guide --out grid.html` in place of `--out proof.html`.

### Adapt it to another word

1. Set `text`, `lang`, `dir` and an empty `strokes` array in a new JSON file. Choose a font licensed for embedding. The bundled subset covers only **Привет**.
2. Run the guide command with your new file and font. Inspect the shaped word on the 100-unit grid. For each pen movement, trace an open SVG centerline in writing order.
3. Use [privet.json](demo/privet.json) as an example. Set `d` for the path and `width` for the ink mask. Optional `ms` controls duration, `gap` controls the pause before a stroke, and `clip` limits ink at crossings. With no custom easing the player slows down at bends.
4. Render again, inspect `proof.html#coverage` after reload, and compare with the original. For an existing app, ask Codex to integrate the result into its actual component.

The renderer plays paths supplied in the plan. Changing the text alone cannot derive stroke order from a font. For teaching, check local writing conventions against a suitable source. For signatures, distinguish the reference forms from the artist's choices.

## Sources and licenses

The [Middlebury Russian handwriting guide](https://www.middlebury.edu/institute/sites/default/files/2021-01/Russian-handwriting-and-pronounciation-guide.pdf) provides letterform references. The demo uses a renamed subset of [Great Vibes](https://github.com/googlefonts/great-vibes) under the [SIL Open Font License 1.1](demo/OFL.txt). The skill, code, documentation, and original pen paths are available under the [MIT License](LICENSE). The font retains its own license.
