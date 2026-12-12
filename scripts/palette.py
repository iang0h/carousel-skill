"""FourType carousel palette: four hue families, four tints each.

Every ground is checked against its ink before it is used. A ground that cannot
carry text at 4.5:1 in either ink is rejected at build time, not at review time.
"""

INK = "#0B0B0C"
PAPER = "#FFFFFF"

# family -> {secondary or 'pure': ground}
FAMILIES = {
    "Sanguine": {
        "pure": "#FFC400",
        "Choleric": "#FF8A00",
        "Melancholic": "#E9A100",
        "Phlegmatic": "#FFD35C",
    },
    "Choleric": {
        "pure": "#D8232A",
        "Sanguine": "#D23A16",
        "Melancholic": "#A8123A",
        "Phlegmatic": "#C2333F",
    },
    "Melancholic": {
        "pure": "#2E3192",
        "Sanguine": "#4B3FA8",
        "Choleric": "#1F2A6E",
        "Phlegmatic": "#2C4A7C",
    },
    "Phlegmatic": {
        "pure": "#2FA36B",
        "Sanguine": "#4FBF7A",
        "Choleric": "#1E9E63",
        "Melancholic": "#58C08A",
    },
}

# Which ink each family uses. One ink per family keeps a family looking like one family.
INK_BY_FAMILY = {
    "Sanguine": INK,
    "Choleric": PAPER,
    "Melancholic": PAPER,
    "Phlegmatic": INK,
}


def _lin(c):
    c = c / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_colour):
    h = hex_colour.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def mix(base, other, amount):
    """Mix `amount` of `other` into `base`. Flat result, no alpha."""
    h, o = base.lstrip("#"), other.lstrip("#")
    out = "#"
    for i in (0, 2, 4):
        c = round(int(h[i:i + 2], 16) * (1 - amount) + int(o[i:i + 2], 16) * amount)
        out += f"{c:02x}"
    return out


def quietest_legible(ground, ink, target=4.6):
    """The faintest tint of the ink that still clears 4.5:1 on this ground.

    Labels and footers should sit back, but "sit back" is a look, not a licence
    to drop below the contrast rule. This walks the mix up until it passes.
    """
    for step in range(50, 101):
        candidate = mix(ground, ink, step / 100)
        if contrast(ground, candidate) >= target:
            return candidate
    return ink


def slide_colours(family, secondary):
    """Ground, ink, muted label colour and ornament colour for one slide."""
    key = secondary if secondary else "pure"
    ground = FAMILIES[family][key]
    ink = INK_BY_FAMILY[family]
    if contrast(ground, ink) < 4.5:
        raise SystemExit(f"{family}/{key} {ground} cannot carry {ink} at 4.5:1 "
                         f"({contrast(ground, ink):.2f})")
    mute = quietest_legible(ground, ink)
    orn = mix(ground, ink, 0.26)
    return ground, ink, mute, orn
