/* Runs inside the deck in headless Chrome and writes its findings into
   #__carousel_check. check.py reads that node and decides pass or fail. */
(function () {
  function toHex(rgb) {
    var m = rgb.match(/[\d.]+/g);
    if (!m) return null;
    if (m.length > 3 && parseFloat(m[3]) === 0) return null; // transparent
    return "#" + m.slice(0, 3).map(function (v) {
      return ("0" + parseInt(v, 10).toString(16)).slice(-2);
    }).join("");
  }
  function lum(hex) {
    var h = hex.replace("#", "");
    var c = [0, 2, 4].map(function (i) {
      var v = parseInt(h.substr(i, 2), 16) / 255;
      return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
  }
  function ratio(a, b) {
    var la = lum(a), lb = lum(b);
    var hi = Math.max(la, lb), lo = Math.min(la, lb);
    return (hi + 0.05) / (lo + 0.05);
  }
  function groundOf(el, stopAt) {
    var node = el;
    while (node && node !== document.documentElement) {
      var bg = toHex(getComputedStyle(node).backgroundColor);
      if (bg) return bg;
      node = node.parentElement;
    }
    return null;
  }
  function words(s) {
    return (s || "").trim().split(/\s+/).filter(Boolean).length;
  }
  function overlapArea(a, b) {
    var x = Math.max(0, Math.min(a.right, b.right) - Math.max(a.left, b.left));
    var y = Math.max(0, Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top));
    return x * y;
  }

  var report = { slides: [], notes: [] };

  // force full size so geometry is in real slide pixels
  document.documentElement.style.setProperty("--s", "1");
  var force = document.createElement("style");
  force.textContent = ".cell{width:1080px!important;height:1350px!important}" +
    ".cell .slide{transform:none!important}";
  document.head.appendChild(force);

  var slides = [].slice.call(document.querySelectorAll(".slide"));
  if (!slides.length) {
    report.notes.push("no .slide elements found: nothing was checked");
  }

  slides.forEach(function (slide, i) {
    var sr = slide.getBoundingClientRect();
    var s = {
      index: i + 1,
      name: slide.dataset.name || "",
      ground: groundOf(slide),
      size: { w: Math.round(sr.width), h: Math.round(sr.height) },
      words: { copy: 0, label: 0, chrome: 0, ornament: 0 },
      contrast: [],
      margins: [],
      overlaps: [],
      fails: []
    };

    if (!s.ground) s.fails.push("no opaque ground colour on the slide");
    if (Math.round(sr.width) !== 1080 || Math.round(sr.height) !== 1350) {
      s.fails.push("slide is " + Math.round(sr.width) + "x" + Math.round(sr.height) + ", not 1080x1350");
    }

    var textEls = [].slice.call(slide.querySelectorAll("[data-role]")).filter(function (el) {
      return ["copy", "label", "chrome", "ornament"].indexOf(el.dataset.role) >= 0 &&
        el.textContent.trim().length > 0;
    });
    if (!textEls.length) s.fails.push("no text found on this slide: nothing was checked");

    textEls.forEach(function (el) {
      var role = el.dataset.role;
      var r = el.getBoundingClientRect();
      var txt = el.textContent.trim().replace(/\s+/g, " ");
      s.words[role] += words(txt);

      var bg = groundOf(el);
      var fg = toHex(getComputedStyle(el).color);
      if (!bg || !fg) {
        s.fails.push("could not read colours for: " + txt.slice(0, 40));
      } else {
        var cr = ratio(fg, bg);
        var entry = { role: role, text: txt.slice(0, 46), colour: fg, ground: bg, ratio: Math.round(cr * 100) / 100 };
        if (role === "ornament") {
          entry.decorative = true;
        } else {
          entry.ok = cr >= 4.5;
          if (!entry.ok) s.fails.push("contrast " + entry.ratio + ":1 for \"" + entry.text + "\"");
        }
        s.contrast.push(entry);
      }

      if (role !== "ornament") {
        var d = [r.left - sr.left, r.top - sr.top, sr.right - r.right, sr.bottom - r.bottom];
        var min = Math.round(Math.min.apply(null, d));
        var mEntry = { text: txt.slice(0, 46), min: min, ok: min >= 60 };
        if (!mEntry.ok) s.fails.push("text " + min + "px from an edge: \"" + mEntry.text + "\"");
        s.margins.push(mEntry);
      }
    });

    // text against text and text against picture
    var boxes = [];
    textEls.forEach(function (el) {
      boxes.push({ el: el, kind: el.dataset.role, r: el.getBoundingClientRect() });
    });
    [].slice.call(slide.querySelectorAll("img, svg")).forEach(function (el) {
      boxes.push({ el: el, kind: "picture", r: el.getBoundingClientRect() });
    });
    for (var a = 0; a < boxes.length; a++) {
      for (var b = a + 1; b < boxes.length; b++) {
        var A = boxes[a], B = boxes[b];
        if (A.kind === "picture" && B.kind === "picture") continue;
        if (A.el.contains(B.el) || B.el.contains(A.el)) continue;
        var area = overlapArea(A.r, B.r);
        if (area > 4) {
          s.overlaps.push({
            a: A.kind + ": " + (A.el.textContent || "").trim().slice(0, 24),
            b: B.kind + ": " + (B.el.textContent || "").trim().slice(0, 24),
            area: Math.round(area),
            ra: [Math.round(A.r.left), Math.round(A.r.top), Math.round(A.r.width), Math.round(A.r.height)],
            rb: [Math.round(B.r.left), Math.round(B.r.top), Math.round(B.r.width), Math.round(B.r.height)]
          });
          s.fails.push("overlap " + Math.round(area) + "px2 between " + A.kind + " and " + B.kind);
        }
      }
    }

    if (!slide.querySelector("img, svg")) {
      s.fails.push("no picture on this slide: the character rule was not checked");
    }

    report.slides.push(s);
  });

  var pre = document.createElement("pre");
  pre.id = "__carousel_check";
  pre.textContent = JSON.stringify(report);
  document.body.appendChild(pre);
})();
