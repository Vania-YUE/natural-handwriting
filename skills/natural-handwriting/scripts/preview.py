"""Create a self-contained handwriting proof from an explicit local font and pen plan."""
import argparse
import base64
import json
import math
import re
import unicodedata
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def number(x, low, high):
    return type(x) in (float, int) and math.isfinite(x) and low <= x <= high


def validate(plan, guide):
    require(isinstance(plan, dict), "Expected a JSON object")
    text = plan.get("text")
    require(isinstance(text, str) and text.strip() and not set("\r\n") & set(text),
            "Use one nonempty line of original text per plan")
    require(re.fullmatch(r"[a-zA-Z]{2,8}(-[a-zA-Z0-9]{1,8})*", plan.get("lang", "")),
            "Specify the language, e.g. ru, zh-Hant or ar")
    require(plan.get("dir") in ("rtl", "ltr"), "Specify dir as rtl or ltr")
    strokes = plan.setdefault("strokes", [])
    require(isinstance(strokes, list) and (guide or strokes), "Use --guide first or supply strokes")
    for i, item in enumerate(strokes):
        name = f"Stroke {i+1}"
        require(isinstance(item, dict), name)
        path = item.get("d", "")
        require(isinstance(path, str) and re.fullmatch(r"M[0-9eE+\-.,\sLlHhVvCcSsQqTtAa]+", path)
                and re.search(r"[LlHhVvCcSsQqTtAa]", path),
                name + " needs one open SVG path starting with M and an explicit drawing command")
        require(number(item.get("width", 10), 0.1, 200), name + " invalid width")
        require("ms" not in item or number(item["ms"], 1, 60000), name + " invalid ms")
        require(number(item.get("gap", 0), 0, 60000), name + " invalid gap")
        require("ease" not in item or isinstance(item["ease"], str), name + " invalid ease")
        if "clip" in item:
            points = item["clip"]
            require(isinstance(points, list) and len(points) >= 3 and
                    all(isinstance(p, list) and len(p) == 2 and all(number(v, -100000, 100000) for v in p)
                        for p in points), name + " needs a polygon of [x,y] pairs")


def coverage(font, text):
    try:
        from fontTools.ttLib import TTFont
    except ImportError:
        print("FontTools unavailable. Check rendered glyphs manually.")
        return
    try:
        with TTFont(font) as face:
            cmap = face.getBestCmap() or {}
    except ImportError:
        print("Font decoder unavailable. Check rendered glyphs manually.")
        return
    missing = sorted({f"U+{ord(c):04X}" for c in text if not c.isspace()
                      and unicodedata.category(c) != "Cf" and ord(c) not in cmap})
    if missing:
        print("Check shaping, alternate composition or fallback for:", *missing)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan", type=Path)
    ap.add_argument("--font", required=True, type=Path)
    ap.add_argument("--license", type=Path, help="Embed a plain-text license and copyright notice")
    ap.add_argument("--guide", action="store_true", help="Draw coordinates and numbered centerlines")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("-f", "--force", action="store_true", help="Overwrite an existing output file")
    args = ap.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8-sig"))
        validate(plan, args.guide)
        fmt = args.font.suffix.lower()[1:]
        require(fmt in {"ttf", "otf", "woff", "woff2"}, "Use a TTF, OTF, WOFF or WOFF2 file")
        require(args.out.suffix.lower() == ".html", "Expected --out <new file>.html")
        coverage(args.font, plan["text"])
        plan["font"] = "data:font/" + fmt + ";base64," + base64.b64encode(args.font.read_bytes()).decode()
        plan["guide"] = args.guide
        plan["license"] = args.license.read_text(encoding="utf-8-sig") if args.license else ""
        payload = json.dumps(plan, ensure_ascii=True, allow_nan=False).replace("<", "\\u003c")
        template = Path(__file__).resolve().parents[1] / "assets" / "preview.html"
        mode = "w" if args.force else "x"
        with args.out.open(mode, encoding="utf-8", newline="\n") as out:
            out.write(template.read_text(encoding="utf-8-sig").replace("__PLAN__", payload))
        print(args.out)
    except (OSError, ValueError, TypeError) as error:
        ap.error(str(error))


if __name__ == "__main__":
    main()
