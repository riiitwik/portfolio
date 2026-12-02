#!/usr/bin/env python3
"""Swap the four sketch photos in case-study-split.html for the wireframe SVGs.
Touches ONLY the <img class="sketch-light"> / <img class="sketch-dark"> pairs.
Your header, theme code and every other line stay exactly as they are.
Usage (from the project folder):  python3 wireframe-patch/apply_wireframes.py case-study-split.html
"""
import re, sys, pathlib
target = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "case-study-split.html")
here = pathlib.Path(__file__).parent
html = target.read_text(encoding="utf-8")
count = 0
for name in ("iteration1", "iteration3", "iteration2", "iteration2b"):
    svg = (here / f"{name}.svg").read_text(encoding="utf-8")
    pat = re.compile(r'<img[^>]*class="sketch-light"[^>]*src="%s-light\.jpg"[^>]*>\s*<img[^>]*class="sketch-dark"[^>]*src="%s-dark\.jpg"[^>]*>' % (name, name))
    html, n = pat.subn(lambda m: svg, html, count=1)
    count += n
    print(f"{name}: {'replaced' if n else 'NOT FOUND (already done, or markup differs)'}")
target.write_text(html, encoding="utf-8")
print(f"Done: {count}/4 replaced in {target}")
