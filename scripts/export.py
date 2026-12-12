#!/usr/bin/env python3
"""Export every slide of a deck as a PNG at exactly 1080x1350, without clicking.

    python3 scripts/export.py examples/fourtype-16-profiles/index.html
    python3 scripts/export.py deck.html --out-dir png --slides 2-5

Each slide is rendered by headless Chrome at scale 1 with the page furniture
hidden, so the PNG is the slide and nothing else. No image libraries needed.
"""
import argparse
import os
import re
import subprocess
import sys

CHROME_CANDIDATES = [
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
]


def find_chrome(explicit=None):
    if explicit:
        return explicit if os.path.exists(explicit) else None
    for c in CHROME_CANDIDATES:
        if os.path.sep in c:
            if os.path.exists(c):
                return c
        else:
            found = __import__("shutil").which(c)
            if found:
                return found
    return None


def slide_names(html):
    return re.findall(r'<div class="slide" data-name="([^"]*)"', html)


def parse_range(spec, count):
    if not spec:
        return list(range(1, count + 1))
    out = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-")
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return [n for n in out if 1 <= n <= count]


def main():
    ap = argparse.ArgumentParser(description="Export deck slides as PNGs.")
    ap.add_argument("deck")
    ap.add_argument("--out-dir", default=None, help="default: <deck dir>/png")
    ap.add_argument("--slides", default=None, help="e.g. 1-4,7 (default: all)")
    ap.add_argument("--chrome", default=None)
    args = ap.parse_args()

    chrome = find_chrome(args.chrome)
    if not chrome:
        print("No Chrome or Chromium found; pass --chrome /path/to/chrome.", file=sys.stderr)
        return 2

    deck = os.path.abspath(args.deck)
    html = open(deck, encoding="utf-8").read()
    names = slide_names(html)
    if not names:
        print("No slides found (looking for .slide[data-name]).", file=sys.stderr)
        return 2
    out_dir = args.out_dir or os.path.join(os.path.dirname(deck), "png")
    os.makedirs(out_dir, exist_ok=True)

    wanted = parse_range(args.slides, len(names))
    for n in wanted:
        stem = f"{n:02d}-{names[n - 1] or 'slide'}"
        stem = re.sub(r"^(\d+)-(\d+)-", r"\1-", stem)
        out = os.path.join(out_dir, stem + ".png")
        url = "file://" + deck + f"?export=1&slide={n}"
        cmd = [chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
               "--hide-scrollbars", "--force-device-scale-factor=1",
               "--window-size=1080,1350", "--virtual-time-budget=6000",
               "--screenshot=" + out, url]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if not os.path.exists(out):
            print(f"{n}: FAILED\n{proc.stderr[-800:]}", file=sys.stderr)
            return 1
        print(f"{os.path.basename(out)}  {os.path.getsize(out) // 1024} KB")
    print(f"\n{len(wanted)} PNGs in {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
