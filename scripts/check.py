#!/usr/bin/env python3
"""Check a carousel deck before anyone looks at it.

Reports, for every slide: WCAG contrast of each text colour against its ground,
each text block's distance from the slide edge, overlapping boxes, and word
counts. Exits 1 if anything fails, 2 if it could not check at all.

    python3 scripts/check.py examples/fourtype-16-profiles/index.html
    python3 scripts/check.py deck.html --max-words 25 --margin 60

The geometry comes from a real browser, because a static read of the HTML cannot
know where a line of text actually landed. That means Chrome (or Chromium) has
to be installed; if it is not, this exits 2 and says so rather than passing.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK_JS = os.path.join(HERE, "check-in-page.js")

CHROME_CANDIDATES = [
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
]


def find_chrome(explicit=None):
    if explicit:
        return explicit if os.path.exists(explicit) or shutil.which(explicit) else None
    for c in CHROME_CANDIDATES:
        if os.path.sep in c:
            if os.path.exists(c):
                return c
        elif shutil.which(c):
            return shutil.which(c)
    return None


def run_check(chrome, deck_path, timeout=90):
    deck_path = os.path.abspath(deck_path)
    deck_dir = os.path.dirname(deck_path)
    html = open(deck_path, encoding="utf-8").read()
    js = open(CHECK_JS, encoding="utf-8").read()
    if "</body>" not in html:
        raise SystemExit("deck has no </body>; is this a carousel deck?")
    probe = html.replace("</body>", "<script>" + js + "</script>\n</body>")
    # the probe must sit beside the deck so relative font and image paths resolve
    fd, tmp = tempfile.mkstemp(prefix=".check-", suffix=".html", dir=deck_dir)
    os.close(fd)
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(probe)
        cmd = [chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
               "--hide-scrollbars", "--allow-file-access-from-files",
               "--force-device-scale-factor=1", "--window-size=1200,1600",
               "--virtual-time-budget=10000", "--dump-dom", "file://" + tmp]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        dom = proc.stdout
    finally:
        os.unlink(tmp)
    m = re.search(r'<pre id="__carousel_check">(.*?)</pre>', dom, re.S)
    if not m:
        raise SystemExit(
            "the browser produced no report. The deck may not have loaded, or its "
            "scripts threw.\n--- chrome stderr ---\n" + (proc.stderr or "")[-1500:])
    raw = m.group(1)
    raw = raw.replace("&quot;", '"').replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    return json.loads(raw)


def main():
    ap = argparse.ArgumentParser(description="Check a carousel deck.")
    ap.add_argument("deck", help="path to the deck HTML")
    ap.add_argument("--max-words", type=int, default=25,
                    help="maximum words of copy per slide (default 25)")
    ap.add_argument("--max-chrome-words", type=int, default=12,
                    help="maximum words in the index line and footer (default 12)")
    ap.add_argument("--margin", type=int, default=60,
                    help="minimum distance from the slide edge, px (default 60)")
    ap.add_argument("--chrome", default=None, help="path to Chrome or Chromium")
    ap.add_argument("--json", action="store_true", help="print the raw report as JSON")
    args = ap.parse_args()

    chrome = find_chrome(args.chrome)
    if not chrome:
        print("CANNOT CHECK: no Chrome or Chromium found.\n"
              "Install Chrome, or pass --chrome /path/to/chrome. This checker will not "
              "pass a deck it could not render.", file=sys.stderr)
        return 2

    report = run_check(chrome, args.deck)
    if args.json:
        print(json.dumps(report, indent=1))
        return 0

    if report.get("notes"):
        for n in report["notes"]:
            print("NOTE:", n)

    total_fails = 0
    print(f"{'#':>2}  {'slide':24s} {'ground':8s} {'copy':>4s} {'min':>5s} {'edge':>5s} {'ovl':>4s}  result")
    for s in report["slides"]:
        fails = list(s["fails"])
        copy_words = s["words"]["copy"] + s["words"]["label"]
        chrome_words = s["words"]["chrome"]
        if copy_words > args.max_words:
            fails.append(f"{copy_words} words of copy, limit {args.max_words}")
        if chrome_words > args.max_chrome_words:
            fails.append(f"{chrome_words} words of chrome, limit {args.max_chrome_words}")
        real = [c for c in s["contrast"] if not c.get("decorative")]
        min_c = min([c["ratio"] for c in real], default=0)
        min_m = min([m["min"] for m in s["margins"]], default=0)
        if min_m < args.margin:
            fails.append(f"text {min_m}px from an edge, rule {args.margin}px")
        total_fails += len(fails)
        label = s["name"][:24]
        print(f"{s['index']:>2}  {label:24s} {s['ground'] or '?':8s} {copy_words:>4d} "
              f"{min_c:>5.1f} {min_m:>5d} {len(s['overlaps']):>4d}  "
              f"{'PASS' if not fails else 'FAIL'}")
        for f in fails:
            print(f"      - {f}")
        for c in s["contrast"]:
            if c.get("decorative"):
                print(f"      . ornament {c['text'][:34]!r} at {c['ratio']}:1 (decorative, not a rule)")
            elif c["ratio"] < 7:
                print(f"      . {c['role']} {c['text'][:34]!r} at {c['ratio']}:1 on {c['ground']}")

    print()
    if total_fails:
        print(f"FAIL: {total_fails} problem(s) across {len(report['slides'])} slides.")
        return 1
    print(f"PASS: {len(report['slides'])} slides. Contrast >= 4.5:1, text >= {args.margin}px "
          f"from every edge, no overlaps, copy <= {args.max_words} words.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
