#!/usr/bin/env python3
"""Objective palette/tonal check for retro-cel images.

Usage: python3 palette_check.py IMAGE [IMAGE ...] [--variant dusk|noon|pop|neon] [--source PHOTO]
       [--probe x,y,w,h] [--lift OUT.png]

Prints each image's pixel size (use it for the restyle aspect ratio).

Reports tonal range, saturation, warm/cool balance and dominant colors, then flags
values outside the ranges measured on 25 reference illustrations in this style.
A WARN on brightest values ("too dark"), saturation ("too grey", or "oversaturated" outside neon) or, for neon, darkest values ("washed out"), "flat dark" (except a plain portrait backdrop), "aspect" or "skin"
is a retry trigger in SKILL.md QA; other WARNs mean "look again".
"""
import argparse, colorsys, os, subprocess, sys, tempfile

try:
    from PIL import Image
except ImportError:  # re-run under the first Python on this machine that has Pillow
    home = os.path.expanduser("~")
    cands = [os.path.join(d, n) for d in os.environ.get("PATH", "").split(os.pathsep) for n in ("python3", "python")]
    cands += [f"{home}/{c}/bin/python3" for c in ("miniconda3", "anaconda3", "miniforge3", ".venv")]
    cands += ["/opt/homebrew/bin/python3", "/usr/local/bin/python3"]
    for c in dict.fromkeys(cands):
        if os.path.exists(c) and os.path.realpath(c) != os.path.realpath(sys.executable) and \
                subprocess.run([c, "-c", "import PIL"], capture_output=True).returncode == 0:
            os.execv(c, [c, *sys.argv])
    sys.exit("palette_check: Pillow not found. Install it (pip install pillow) or run with a Python that has it.")

TARGETS = {
    # Ranges measured on 25 reference illustrations in this style, slightly widened.
    "dusk": dict(l2=(35, 105), l98=(176, 228), sat=(0.18, 0.44), cool=0.10, warm=0.08, black=0.01, white=0.01),
    "noon": dict(l2=(40, 105), l98=(176, 235), sat=(0.18, 0.42), cool=0.30, warm=0.04, black=0.01, white=0.01),
    "pop":  dict(l2=(12, 80),  l98=(160, 238), sat=(0.22, 0.55), cool=0.15, warm=0.12, black=0.02, white=0.01),
    "neon": dict(l2=(0, 55),   l98=(150, 240), sat=(0.22, 0.60), cool=0.10, warm=0.05, black=0.15, white=0.02),
}

def analyze(path):
    im = Image.open(path).convert("RGB"); im.thumbnail((256, 256))
    px = list(im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata()); n = len(px)
    lum = sorted(int(0.299 * r + 0.587 * g + 0.114 * b) for r, g, b in px)
    l2, l10, l98 = lum[int(0.02 * n)], lum[int(0.10 * n)], lum[int(0.98 * n) - 1]
    sats, cool, warm, black, white = 0.0, 0, 0, 0, 0
    for r, g, b in px:
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        sats += s; hd = h * 360
        if s > 0.12 and 165 <= hd <= 235: cool += 1
        if s > 0.12 and (hd <= 45 or hd >= 330): warm += 1
        if v < 0.08: black += 1
        if s < 0.06 and v > 0.96: white += 1
    q = im.quantize(colors=6, method=Image.Quantize.MEDIANCUT); pal = q.getpalette()
    dom = [f"#{pal[i*3]:02X}{pal[i*3+1]:02X}{pal[i*3+2]:02X}:{100*c//n}%" for c, i in sorted(q.getcolors(), reverse=True)]
    return dict(l2=l2, l10=l10, l98=l98, sat=sats / n, cool=cool / n, warm=warm / n, black=black / n, white=white / n, dom=dom)

def check(m, t):
    issues = []
    if not t["l2"][0] <= m["l2"] <= t["l2"][1]: issues.append(f"darkest values L2={m['l2']} outside {t['l2']} ({'too black' if m['l2'] < t['l2'][0] else 'washed out'})")
    if not t["l98"][0] <= m["l98"] <= t["l98"][1]: issues.append(f"brightest values L98={m['l98']} outside {t['l98']} ({'too bright/white' if m['l98'] > t['l98'][1] else 'too dark'})")
    if not t["sat"][0] <= m["sat"] <= t["sat"][1]: issues.append(f"mean saturation {m['sat']:.2f} outside {t['sat']} ({'oversaturated' if m['sat'] > t['sat'][1] else 'too grey'})")
    if m["cool"] < t["cool"]: issues.append(f"cool teal/blue share {m['cool']:.2f} < {t['cool']} (palette drifted warm/neutral)")
    if m["warm"] < t["warm"]: issues.append(f"warm peach/coral share {m['warm']:.2f} < {t['warm']} (missing warm light)")
    if m["black"] > t["black"]: issues.append(f"{100*m['black']:.1f}% near-pure-black pixels (darkest should be deep teal/navy)")
    if m["white"] > t["white"]: issues.append(f"{100*m['white']:.1f}% pure-white pixels (highlights should be cream)")
    return issues

RAMP = [("very deep", 79), ("deep", 98), ("medium-deep", 118), ("medium", 151), ("light", 193), ("very light", 220)]  # lit-cheek luminance of each skin row

def probe(path, box):
    """Mean luminance of a box given as fractions x,y,w,h of the image."""
    im = Image.open(path).convert("L"); W, H = im.size; x, y, w, h = box
    c = im.crop((int(x * W), int(y * H), int((x + w) * W), int((y + h) * H)))
    v = list(c.get_flattened_data() if hasattr(c, "get_flattened_data") else c.getdata())
    return sum(v) / max(len(v), 1)

def mark_probe(path, box, tag):
    """Save a copy of the image with the probe box drawn on it, to check that the box holds only lit cheek skin."""
    from PIL import ImageDraw
    im = Image.open(path).convert("RGB"); W, H = im.size; x, y, w, h = box
    ImageDraw.Draw(im).rectangle([x * W, y * H, (x + w) * W, (y + h) * H], outline=(255, 0, 255), width=max(2, W // 300))
    name = f"{os.path.splitext(os.path.basename(path))[0]}-probe-{tag}.png"
    for d in (tempfile.gettempdir(), os.path.dirname(os.path.abspath(path)), os.getcwd()):
        try:
            out = os.path.join(d, name); im.save(out); return out
        except OSError:
            continue
    return "(no writable folder for the marked copy)"

def ramp_row(lum):
    """Skin row for a lit-cheek luminance: the nearest row."""
    return min(RAMP, key=lambda r: abs(r[1] - lum))[0]

def skin_hex(lum):
    """Muted peach lit/shadow hexes at a measured lit-cheek luminance (the light row's hues, scaled)."""
    f = lum / 193
    lit = "#%02X%02X%02X" % tuple(min(255, round(c * f)) for c in (0xEB, 0xB1, 0xA2))
    sh = "#%02X%02X%02X" % tuple(min(255, round(c * f)) for c in (0x8E, 0x7A, 0x78))
    return lit, sh

def flat_dark_lower(path, width=512, tile=16):
    """Share of 16-px tiles in the lower half that are dark (mean < 110) and flat (std < 3): an empty slab."""
    im = Image.open(path).convert("L"); h = max(2 * tile, int(im.height * width / im.width))
    im = im.resize((width, h)); px = im.load(); flat = total = 0
    for y0 in range(h // 2, h - tile + 1, tile):
        for x0 in range(0, width - tile + 1, tile):
            v = [px[x, y] for y in range(y0, y0 + tile) for x in range(x0, x0 + tile)]
            m = sum(v) / len(v); sd = (sum((a - m) ** 2 for a in v) / len(v)) ** 0.5
            total += 1; flat += (sd < 3 and m < 110)
    return flat / max(total, 1)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("images", nargs="+"); ap.add_argument("--variant", default="dusk", choices=TARGETS)
    ap.add_argument("--source", help="restyle: the source photo; compares aspect ratios")
    ap.add_argument("--probe", help="skin check: lit-cheek box as fractions x,y,w,h; prints its luminance and skin row (with --source, also the photo's)")
    ap.add_argument("--source-probe", help="the photo's lit-cheek box, when the face sits elsewhere in the result (default: the --probe box)")
    ap.add_argument("--lift", metavar="OUT", help="save a shadow-lifted copy of the first image to OUT, to see what its dark areas hold")
    a = ap.parse_args()
    if a.lift:
        Image.open(a.images[0]).convert("RGB").point([round(255 * (i / 255) ** 0.4) for i in range(256)] * 3).save(a.lift)
        print(f"shadow-lifted copy saved to {a.lift}")
    for p in a.images:
        m = analyze(p); issues = check(m, TARGETS[a.variant])
        fd = flat_dark_lower(p)
        if fd > 0.35: issues.append(f"flat dark: {100*fd:.0f}% of the lower half is one empty dark fill (acceptable only as a plain portrait backdrop)")
        if a.source:
            sw, sh = Image.open(a.source).size; rw, rh = Image.open(p).size
            if abs(rw / rh - sw / sh) > 0.02 * sw / sh: issues.append(f"aspect: result {rw}x{rh} = {rw/rh:.3f}, source {sw}x{sh} = {sw/sh:.3f}")
            ls10 = analyze(a.source)["l10"]
            if m["l10"] > max(ls10 + 30, 70): issues.append(f"darks lifted: the darkest tenth sits at L={m['l10']:.0f}, the photo's at L={ls10:.0f} (dark garments, trunks, forest or shadow pockets came out mid-tone)")
        w, h = Image.open(p).size
        if a.probe:
            box = [float(v) for v in a.probe.split(",")]; sbox = [float(v) for v in (a.source_probe or a.probe).split(",")]
            if not all(0 <= v <= 1 for v in box + sbox): sys.exit("palette_check: probe boxes are fractions x,y,w,h between 0 and 1")
            lr = probe(p, box); msg = f"  skin probe: L={lr:.0f} ({ramp_row(lr)}; at this lightness lit {skin_hex(lr)[0]} / shadow {skin_hex(lr)[1]}), box drawn on {mark_probe(p, box, 'image')}"
            if a.source:
                ls = probe(a.source, sbox); msg += f"; photo L={ls:.0f} ({ramp_row(ls)}; at this lightness lit {skin_hex(ls)[0]} / shadow {skin_hex(ls)[1]}), box drawn on {mark_probe(a.source, sbox, 'photo')}"
                if abs(lr - ls) > 20: issues.append(f"skin: lit cheek L={lr:.0f} is {'lighter' if lr > ls else 'darker'} than the photo's L={ls:.0f}")
        print(f"{p}  {w}x{h} (W/H {w/h:.3f})\n  L2={m['l2']} L98={m['l98']} sat={m['sat']:.2f} cool={m['cool']:.2f} warm={m['warm']:.2f} black={m['black']:.3f} white={m['white']:.3f}")
        print("  dominant:", " ".join(m["dom"]))
        if a.probe: print(msg)
        print("  " + ("PASS" if not issues else "WARN: " + "; ".join(issues)))
