#!/usr/bin/env python3
"""Build the FourType 16-profiles example deck from content.json.

The deck is generated rather than hand-written so that the seventeen slides
share one grid and one type scale, and so that every slide's ground colour is
checked against its ink before the file exists. Run from the repo root:

    python3 scripts/build_example.py
"""
import json
import os
import sys
from string import Template

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from palette import slide_colours  # noqa: E402

DECK = os.path.join(ROOT, "examples", "fourtype-16-profiles")
CONTENT = os.path.join(DECK, "content.json")

# width / height of the four character illustrations after their transparent
# edges were trimmed, so the feet sit exactly on the 1240 baseline
ASPECT = {
    "Bard": 629 / 1086,
    "Commander": 396 / 1099,
    "Strategist": 423 / 1088,
    "Guardian": 412 / 1107,
}
FIGURE = {name: name.lower() + ".webp" for name in ASPECT}
CHAR_OF = {"Sanguine": "Bard", "Choleric": "Commander",
           "Melancholic": "Strategist", "Phlegmatic": "Guardian"}

BASELINE = 1240          # feet sit here; the footer sits below it
TEXT_LEFT = 84
SAFE = 60

HOOK = {
    "name": "Four patterns. Sixteen blends.",
    "statement": "One of these will sound uncomfortably familiar.",
    "meta": "FOURTYPE · 16 PROFILES",
}

CSS = Template(r"""
@font-face{font-family:"Archivo Black";src:url(${root}assets/fonts/ArchivoBlack-400.woff2) format("woff2");font-weight:400;font-display:block}
@font-face{font-family:"Inter";src:url(${root}assets/fonts/Inter-var.woff2) format("woff2");font-weight:100 900;font-display:block}

:root{--s:.3}
*{box-sizing:border-box}
body{margin:0;padding:36px 36px 96px;background:#eceded;color:#111;
     font-family:Inter,system-ui,-apple-system,"Segoe UI",sans-serif}
h1{font-family:"Archivo Black",Inter,sans-serif;font-size:22px;letter-spacing:-.01em;margin:0 0 10px}
.note{max-width:74ch;margin:0 0 22px;font-size:15px;line-height:1.55;color:#333}
.bar{display:flex;gap:12px;flex-wrap:wrap;margin:0 0 28px}
.bar button{font:600 14px/1 Inter,sans-serif;padding:13px 18px;border:0;border-radius:0;
            background:#0b0b0c;color:#fff;cursor:pointer;letter-spacing:.02em}
.bar button:hover{background:#2b2b2f}
.board{display:flex;flex-wrap:wrap;gap:22px}
.cell{width:calc(1080px * var(--s));height:calc(1350px * var(--s));position:relative;overflow:hidden;margin:0}
.cell .slide{transform:scale(var(--s));transform-origin:0 0}
.cap{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#555;margin-top:8px}
#out{display:flex;flex-wrap:wrap;gap:14px;margin-top:36px}
#out img{width:216px;height:270px;display:block}

/* ---------- the slide: 1080 x 1350, one idea, one glance ---------- */
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;
       background:var(--ground);color:var(--ink);font-family:Inter,sans-serif}
.slide h2,.slide p,.slide dl,.slide dt,.slide dd{margin:0;padding:0}
.meta,.idx{position:absolute;top:84px;font:600 15px/1 Inter,sans-serif;
           letter-spacing:.24em;text-transform:uppercase;color:var(--mute);white-space:nowrap}
.meta{left:84px}
.idx{right:84px}
.name{position:absolute;left:84px;top:118px;width:912px;height:206px;
      display:flex;align-items:flex-end;font-family:"Archivo Black",Inter,sans-serif;
      font-weight:400;font-size:84px;line-height:.93;letter-spacing:-.022em;
      hyphens:none;overflow-wrap:normal}
.stmt{position:absolute;left:84px;top:376px;width:500px;
      font-weight:600;font-size:40px;line-height:1.16;letter-spacing:-.014em;text-wrap:balance}
.ord{position:absolute;left:84px;bottom:104px;font-family:"Archivo Black",Inter,sans-serif;
     font-size:250px;line-height:1;letter-spacing:-.035em;color:var(--orn)}
.beats{position:absolute;left:84px;top:640px;width:var(--beats-w)}
.beat{margin:0 0 26px}
.beat:last-child{margin-bottom:0}
.beat dt{font:700 13px/1 Inter,sans-serif;letter-spacing:.22em;text-transform:uppercase;color:var(--mute)}
.beat dd{margin:8px 0 0;font-weight:500;font-size:25px;line-height:1.24;letter-spacing:-.008em}
.fig{position:absolute;display:block}
.fig img{display:block;height:100%;width:auto}
.foot{position:absolute;left:84px;right:84px;bottom:68px;display:flex;justify-content:space-between;
      font:600 14px/1 Inter,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--mute)}

/* ---------- export mode: one slide, exact size, no chrome ---------- */
html.export,html.export body{margin:0;padding:0;background:#fff;overflow:hidden}
html.export h1,html.export .note,html.export .bar,html.export .cap,html.export #out{display:none}
html.export .board{display:block;gap:0}
html.export .cell{display:none}
html.export .cell.active{display:block;width:1080px;height:1350px}
html.export .cell.active .slide{transform:none}
""")

JS = r"""
function exportSlide(slide, i){
  const holder=document.createElement('div');
  holder.style.cssText='position:fixed;left:-20000px;top:0;width:1080px;height:1350px;';
  const copy=slide.cloneNode(true);
  copy.style.transform='none';
  holder.appendChild(copy);
  document.body.appendChild(holder);
  return document.fonts.ready.then(()=>html2canvas(copy,{width:1080,height:1350,scale:1,backgroundColor:null,useCORS:true}))
    .then(canvas=>{
      holder.remove();
      const url=canvas.toDataURL('image/png');
      const name=String(i+1).padStart(2,'0')+'-'+(slide.dataset.name||'slide')+'.png';
      const out=document.getElementById('out');
      const box=document.createElement('div');
      box.innerHTML='<img alt="'+name+'" src="'+url+'"><div class="cap">'+name+'</div>';
      out.appendChild(box);
      try{const a=document.createElement('a');a.href=url;a.download=name;a.click();}catch(e){}
    });
}

document.addEventListener('DOMContentLoaded',()=>{
  const params=new URLSearchParams(location.search);
  if(params.get('export')==='1'){
    document.documentElement.classList.add('export');
    const n=parseInt(params.get('slide')||'1',10);
    const cells=[...document.querySelectorAll('.cell')];
    const cell=cells[n-1];
    if(cell) cell.classList.add('active');
    document.documentElement.dataset.ready='0';
    document.fonts.ready.then(()=>{document.documentElement.dataset.ready='1';});
    return;
  }
  const all=document.getElementById('all');
  if(all) all.addEventListener('click',async e=>{
    const btn=e.currentTarget;btn.disabled=true;btn.textContent='Exporting...';
    document.getElementById('out').innerHTML='';
    const slides=[...document.querySelectorAll('.slide')];
    for(let i=0;i<slides.length;i++) await exportSlide(slides[i],i);
    btn.disabled=false;btn.textContent='Export all slides as PNG';
  });
});
"""


def figs_html(figures):
    """figures: (char, height, bottom, right, z)."""
    out = []
    for char, height, bottom, right, z in figures:
        out.append(
            f'          <div class="fig" style="height:{height}px;bottom:{bottom}px;'
            f'right:{right}px;z-index:{z}"><img src="../../assets/characters/fourtype/'
            f'{FIGURE[char]}" alt="{char}"></div>'
        )
    return "\n".join(out)


def beats_html(copy):
    rows = [("Power", copy["power"]), ("Watch for", copy["watch"]), ("Try this", copy["try_"])]
    body = "".join(
        f'<div class="beat"><dt data-role="label">{label}</dt>'
        f'<dd data-role="copy">{text}</dd></div>'
        for label, text in rows
    )
    return f'          <dl class="beats">{body}</dl>'


def slide_html(no, total, name, meta, statement, colours, figures, beats="",
               beats_w=520, stmt_w=520, index_label="", ordinal=True):
    ground, ink, mute, orn = colours
    ord_html = (f'          <div class="ord" data-role="ornament">{no:02d}</div>\n') if ordinal else ""
    return f"""      <figure class="cell">
        <div class="slide" data-name="{index_label}" style="--ground:{ground};--ink:{ink};--mute:{mute};--orn:{orn};--beats-w:{beats_w}px">
          <div class="meta" data-role="chrome">{meta}</div>
          <div class="idx" data-role="chrome">{no:02d} / {total:02d}</div>
          <h2 class="name" data-role="copy">{name}</h2>
          <p class="stmt" data-role="copy" style="width:{stmt_w}px">{statement}</p>
{ord_html}{beats}
{figs_html(figures)}
          <div class="foot" data-role="chrome"><span>FourType</span><span>fourtype.com</span><span>Swipe &rarr;</span></div>
        </div>
        <figcaption class="cap">{no:02d} &middot; {name}</figcaption>
      </figure>"""


def pair_figures(primary, secondary):
    """Primary in front at the right edge, secondary behind and to its left."""
    hp, hs = 780, 620
    wp = hp * ASPECT[primary]
    ws = hs * ASPECT[secondary]
    left_p = 1080 + 50 - wp          # right: -50px, so it bleeds off the edge
    left_s = left_p - 0.60 * ws      # let 60% of the secondary show
    right_s = round(1080 - left_s - ws)
    beats_w = int(left_s - TEXT_LEFT - 24)
    return [(secondary, hs, 110, right_s, 1), (primary, hp, 110, -50, 2)], beats_w


def main():
    rows = json.load(open(CONTENT, encoding="utf-8"))
    total = len(rows) + 1
    slides = []

    hook_figs = [("Strategist", 700, 110, 790, 1), ("Guardian", 720, 110, 570, 2),
                 ("Commander", 760, 110, 330, 3), ("Bard", 740, 110, -40, 4)]
    slides.append(slide_html(
        1, total, HOOK["name"], HOOK["meta"], HOOK["statement"],
        slide_colours("Sanguine", None), hook_figs, ordinal=False, index_label="hook"))

    for r in rows:
        colours = slide_colours(r["family"], r["secondary"])
        primary = CHAR_OF[r["family"]]
        if r["secondary"]:
            figs, beats_w = pair_figures(primary, CHAR_OF[r["secondary"]])
        else:
            figs, beats_w = [(primary, 860, 110, -40, 1)], 520
        slides.append(slide_html(
            r["n"] + 1, total, r["name"], r["meta"], r["copy"]["statement"],
            colours, figs, beats_html(r["copy"]), beats_w=beats_w,
            index_label=f'{r["n"]:02d}-{r["slug"]}'))

    tpl = Template(open(os.path.join(HERE, "deck_template.html"), encoding="utf-8").read())
    out = tpl.safe_substitute(
        css=CSS.substitute(root="../../"),
        js=JS,
        slides="\n".join(slides),
        title="FourType: 16 profiles",
        note=("Sixteen temperament profiles from FourType, one per slide, each with the pattern it "
              "names, what it costs and one line a reader can try. Generated by "
              "scripts/build_example.py from content.json."),
    )
    path = os.path.join(DECK, "index.html")
    open(path, "w", encoding="utf-8").write(out)
    print("wrote", path, len(out), "bytes,", len(slides), "slides")


if __name__ == "__main__":
    main()
