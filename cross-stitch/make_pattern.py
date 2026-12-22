#!/usr/bin/env python3
"""Turn a pet photo into a printable counted cross stitch pattern (PDF + mockup).

  python3 make_pattern.py photo.jpg --name golden --title "Golden Retriever" \
      --crop 0.05,0.1,1,0.85 --width 120 --colors 28

Steps: cut out the background -> crop -> shrink to one pixel per stitch ->
pick real DMC threads -> clean up scattered single stitches -> PDF.
"""
import argparse
import csv
import json
import math
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageOps
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from scipy import ndimage
from skimage.color import deltaE_ciede2000, rgb2lab

HERE = Path(__file__).resolve().parent
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
# Shapes that stay distinct at small print sizes.
SYMBOLS = list("●■▲◆★♥♣♠○□△◇☆♦▼▽◐◧◩+×#%&@$=?§¶ΩΣΨABEHKNRTXZ2345789")
STITCHES_PER_SKEIN = 1600  # 14 count, 2 strands, with allowance for waste
EMPTY = -1


# ---------- image -> stitches ----------
def cut_out(img):
    from rembg import new_session, remove
    mask = remove(img, session=new_session("isnet-general-use"), only_mask=True)
    return np.asarray(mask, dtype=np.float32) / 255


def load_threads():
    with open(HERE / "data" / "dmc-floss.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["discontinued"] != "true"]
    rgb = np.array([[int(r["r"]), int(r["g"]), int(r["b"])] for r in rows], np.uint8)
    return rows, rgb, rgb2lab(rgb[None] / 255.0)[0]


def distances(lab_pixels, lab_palette):
    """Perceived colour difference, shape (pixels, palette)."""
    return np.stack([deltaE_ciede2000(lab_pixels, np.broadcast_to(c, lab_pixels.shape))
                     for c in lab_palette], axis=1)


def shrink(img, mask, crop, width, oval):
    w, h = img.size
    x0, y0, x1, y1 = (int(round(v * s)) for v, s in zip(crop, (w, h, w, h)))
    rgb = np.asarray(img, np.float32)[y0:y1, x0:x1] / 255
    m = mask[y0:y1, x0:x1].copy()
    # Keep the largest object only.
    lab, n = ndimage.label(m > 0.5)
    if n > 1:
        sizes = ndimage.sum(np.ones_like(m), lab, range(1, n + 1))
        m[(lab != 1 + int(np.argmax(sizes))) & (m > 0.5)] = 0
    if oval:  # rounded lower edge, so the body does not end in a hard cut
        hh, ww = m.shape
        yy, xx = np.mgrid[0:hh, 0:ww]
        cy = hh * 0.5
        outside = ((xx - ww / 2) / (ww * 0.5)) ** 2 + ((yy - cy) / (hh * 0.5)) ** 2 > 1
        m[outside & (yy > cy)] = 0
    ys, xs = np.where(m > 0.5)
    sl = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    rgb, m = rgb[sl], m[sl]
    height = max(1, round(width * m.shape[0] / m.shape[1]))
    # Weight by the mask so the old background does not bleed into the edges.
    small_m = cv2.resize(m, (width, height), interpolation=cv2.INTER_AREA)
    small = cv2.resize(rgb * m[..., None], (width, height), interpolation=cv2.INTER_AREA)
    small /= np.maximum(small_m, 1e-3)[..., None]
    inside = ndimage.binary_opening(small_m > 0.5, iterations=1)
    inside = ndimage.binary_fill_holes(inside)
    lab, n = ndimage.label(inside)  # drop pieces separated from the pet
    if n > 1:
        inside = lab == 1 + int(np.argmax(np.bincount(lab.ravel())[1:]))
    ys, xs = np.where(inside)
    sl = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    small, inside = small[sl], inside[sl]
    return defringe(np.clip(small, 0, 1), inside), inside


def defringe(rgb, inside, depth=3, limit=9.0):
    """Edge stitches tinted by the old background take the nearest fur colour."""
    core = ndimage.binary_erosion(inside, iterations=depth)
    if not core.any():
        return rgb
    idx = ndimage.distance_transform_edt(~core, return_distances=False, return_indices=True)
    near = rgb[idx[0], idx[1]]
    lab, near_lab = (cv2.cvtColor(a.astype(np.float32), cv2.COLOR_RGB2LAB) for a in (rgb, near))
    tint = np.linalg.norm(lab[..., 1:] - near_lab[..., 1:], axis=2)
    lab[..., 1:] = np.where((inside & ~core & (tint > limit))[..., None],
                            near_lab[..., 1:], lab[..., 1:])
    return np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2RGB), 0, 1)


def enhance(rgb, inside, keep_blue):
    """Stretch lightness, add a little colour and crispness."""
    lab = cv2.cvtColor(rgb.astype(np.float32), cv2.COLOR_RGB2LAB)
    lo, hi = np.percentile(lab[..., 0][inside], [1, 99])
    stretched = np.clip((lab[..., 0] - lo) / max(hi - lo, 1) * 92 + 5, 0, 100)
    lab[..., 0] = 0.65 * lab[..., 0] + 0.35 * stretched
    lab[..., 1:] *= 1.06
    if not keep_blue:  # blue on fur is reflected light, not fur colour
        lab[..., 2] = np.where(lab[..., 2] < 0, lab[..., 2] * 0.15, lab[..., 2])
    blur = cv2.GaussianBlur(lab[..., 0], (0, 0), 1.2)
    lab[..., 0] = np.clip(lab[..., 0] + 0.6 * (lab[..., 0] - blur), 0, 100)
    return np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2RGB), 0, 1)


def choose_threads(px_lab, thread_lab, n):
    cv2.setRNGSeed(7)
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 60, 0.1)
    k = min(n + 16, len(px_lab))
    _, _, centers = cv2.kmeans(px_lab.astype(np.float32), k, None, crit, 4,
                               cv2.KMEANS_PP_CENTERS)
    chosen = np.unique(distances(centers, thread_lab).argmin(1))
    dist = distances(px_lab, thread_lab[chosen])
    keep = list(range(len(chosen)))
    while len(keep) > n:  # drop the thread whose loss hurts least
        d = dist[:, keep]
        order = np.sort(d, axis=1)
        loss = np.bincount(d.argmin(1), order[:, 1] ** 2 - order[:, 0] ** 2, len(keep))
        keep.pop(int(loss.argmin()))
    return chosen[keep]


def smooth(cost, inside, beta, rounds=8):
    """Prefer the neighbours' thread when the colour is nearly as good."""
    h, w = inside.shape
    n = cost.shape[1]
    full = np.full((h, w, n), 0.0)
    full[inside] = cost
    grid = np.where(inside, full.argmin(2), EMPTY)
    kernel = np.array([[.7, 1, .7], [1, 0, 1], [.7, 1, .7]])
    parity = np.add.outer(np.arange(h) % 2 * 2, np.arange(w) % 2)
    for _ in range(rounds):
        before = grid.copy()
        for p in range(4):  # update non-adjacent cells together
            votes = np.stack([ndimage.convolve((grid == c).astype(float), kernel,
                                               mode="constant") for c in range(n)], 2)
            best = (full - beta * votes).argmin(2)
            sel = inside & (parity == p)
            grid[sel] = best[sel]
        if (before == grid).all():
            break
    return grid, full


def lonely(grid):
    """Stitches with no same-colour stitch among the 8 around them."""
    out = np.zeros(grid.shape, bool)
    k = np.ones((3, 3)); k[1, 1] = 0
    for c in np.unique(grid[grid >= 0]):
        m = grid == c
        out |= m & (ndimage.convolve(m.astype(int), k, mode="constant") == 0)
    return out


def drop_rare(grid, full, minimum):
    """Do not make the customer buy a skein for a handful of stitches."""
    while True:
        used, counts = np.unique(grid[grid >= 0], return_counts=True)
        if len(used) < 3 or counts.min() >= minimum:
            return grid
        rare = used[counts.argmin()]
        cells = grid == rare
        others = used[used != rare]
        grid[cells] = others[full[cells][:, others].argmin(1)]


def build(img, mask, args):
    rgb, inside = shrink(img, mask, args.crop, args.width, args.oval)
    rgb = enhance(rgb, inside, args.keep_blue)
    rows, thread_rgb, thread_lab = load_threads()
    px = rgb2lab(rgb)[inside]
    chosen = choose_threads(px, thread_lab, args.colors)
    cost = distances(px, thread_lab[chosen])
    plain = np.full(inside.shape, EMPTY)
    plain[inside] = cost.argmin(1)
    grid, full = smooth(cost, inside, args.smooth)
    grid = drop_rare(grid, full, args.min_stitches)
    # Renumber light -> dark.
    used = np.unique(grid[grid >= 0])
    used = used[np.argsort(-thread_lab[chosen[used], 0])]
    final = np.full(grid.shape, EMPTY)
    palette = []
    for i, c in enumerate(used):
        final[grid == c] = i
        t = rows[chosen[c]]
        count = int((grid == c).sum())
        palette.append(dict(symbol=SYMBOLS[i], code=t["code"], name=t["name"],
                            rgb=[int(v) for v in thread_rgb[chosen[c]]], stitches=count,
                            skeins=math.ceil(count / STITCHES_PER_SKEIN)))
    stats = dict(width=int(final.shape[1]), height=int(final.shape[0]),
                 stitches=int((final >= 0).sum()), colors=len(palette),
                 lonely_before=int(lonely(plain).sum()), lonely_after=int(lonely(final).sum()))
    return final, palette, stats


# ---------- pictures ----------
def mockup(grid, palette, cell=12, margin=14):
    """Picture of the finished piece: X stitches on white Aida."""
    h, w = grid.shape
    H, W = h + 2 * margin, w + 2 * margin
    rng = np.random.default_rng(3)
    yy, xx = np.mgrid[0:cell, 0:cell] + 0.5
    hole = np.exp(-((np.minimum(xx, cell - xx)) ** 2 + (np.minimum(yy, cell - yy)) ** 2) / 2.2)
    cloth = 1 - 0.30 * hole - 0.03 * (np.sin(xx * 2.1) * np.sin(yy * 2.1))
    out = np.tile(cloth, (H, W))[..., None] * np.array([250, 247, 240.0])

    def leg(d, along):
        r = np.abs(d) / (cell * 0.27)
        body = np.sqrt(np.clip(1 - r ** 2, 0, 1))
        strands = 1 - 0.13 * np.exp(-(d / 0.55) ** 2)  # two strands
        return r < 1, (0.70 + 0.36 * body) * strands * (1 + .04 * np.sin(along * 1.7))
    u, v = (xx - yy) / math.sqrt(2), (xx + yy) / math.sqrt(2)
    under, us = leg(u, v)
    over, vs = leg(v - cell / math.sqrt(2), u)
    shade = np.where(over, vs, np.where(under, us * 0.86, 0))
    cover = over | under
    for y, x in zip(*np.where(grid >= 0)):
        Y, X = (y + margin) * cell, (x + margin) * cell
        colour = np.array(palette[grid[y, x]]["rgb"], float) * rng.uniform(.97, 1.03)
        block = out[Y:Y + cell, X:X + cell]
        lit = colour * shade[..., None] + 10 * np.clip(shade - .9, 0, 1)[..., None]
        block[:] = np.where(cover[..., None], lit, block * 0.35 + colour * 0.5)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


# ---------- PDF ----------
INK, SOFT = (0.13, 0.13, 0.15), (0.45, 0.45, 0.48)


class Book:
    def __init__(self, path, title):
        self.c = canvas.Canvas(str(path), pagesize=letter)
        self.c.setTitle(f"{title} - Counted Cross Stitch Pattern")
        self.W, self.H = letter
        self.title, self.page = title, 1

    def text(self, x, y, s, size=10, font="B", color=INK, align="l"):
        self.c.setFont(font, size)
        self.c.setFillColorRGB(*color)
        {"l": self.c.drawString, "c": self.c.drawCentredString,
         "r": self.c.drawRightString}[align](x, y, s)

    def end(self):
        self.text(self.W - 36, 22, f"Page {self.page}", 8, "R", SOFT, "r")
        self.text(36, 22, self.title, 8, "R", SOFT)
        self.c.showPage()
        self.page += 1


def draw_chart(b, grid, palette, x0, y0, tile_w, tile_h, coloured, label):
    c, (h, w) = b.c, grid.shape
    cols, rows = min(tile_w, w - x0), min(tile_h, h - y0)
    cell = min((b.W - 96) / tile_w, (b.H - 130) / tile_h)
    ox, oy = (b.W - cell * cols) / 2, b.H - 74
    b.text(36, b.H - 36, label, 11, "B")
    b.text(b.W - 36, b.H - 36, f"Columns {x0 + 1}-{x0 + cols}   Rows {y0 + 1}-{y0 + rows}",
           9, "R", SOFT, "r")
    size = cell * 0.78
    for j in range(rows):
        for i in range(cols):
            k = grid[y0 + j, x0 + i]
            if k < 0:
                continue
            p = palette[k]
            x, y = ox + i * cell, oy - (j + 1) * cell
            dark = False
            if coloured:
                r, g, bl = (v / 255 for v in p["rgb"])
                c.setFillColorRGB(r, g, bl)
                c.rect(x, y, cell, cell, stroke=0, fill=1)
                dark = 0.299 * r + 0.587 * g + 0.114 * bl < 0.5
            c.setFont("S", size)
            c.setFillColorRGB(*((1, 1, 1) if dark else (0, 0, 0)))
            c.drawCentredString(x + cell / 2, y + cell * 0.22, p["symbol"])
    for n, across in ((cols, True), (rows, False)):
        start = x0 if across else y0
        for i in range(n + 1):
            bold = (start + i) % 10 == 0 or i in (0, n)
            c.setLineWidth(0.9 if bold else 0.25)
            c.setStrokeColorRGB(*((0.1,) * 3 if bold else (0.6,) * 3))
            if across:
                c.line(ox + i * cell, oy, ox + i * cell, oy - rows * cell)
            else:
                c.line(ox, oy - i * cell, ox + cols * cell, oy - i * cell)
            if (start + i) % 10 == 0 and start + i > 0:
                if across:
                    b.text(ox + i * cell, oy + 4, str(start + i), 7, "R", SOFT, "c")
                else:
                    b.text(ox - 4, oy - i * cell - 2.5, str(start + i), 7, "R", SOFT, "r")
    # Centre marks, where stitching starts.
    c.setFillColorRGB(0.85, 0.1, 0.1)
    if x0 <= w / 2 < x0 + cols:
        x = ox + (w / 2 - x0) * cell
        p = c.beginPath(); p.moveTo(x, oy + 13); p.lineTo(x - 4, oy + 20); p.lineTo(x + 4, oy + 20)
        p.close(); c.drawPath(p, stroke=0, fill=1)
    if y0 <= h / 2 < y0 + rows:
        y = oy - (h / 2 - y0) * cell
        p = c.beginPath(); p.moveTo(ox - 17, y); p.lineTo(ox - 24, y - 4); p.lineTo(ox - 24, y + 4)
        p.close(); c.drawPath(p, stroke=0, fill=1)
    b.end()


def make_pdf(path, title, grid, palette, stats, picture):
    for name, f in (("R", "DejaVuSans.ttf"), ("B", "DejaVuSans-Bold.ttf"), ("S", "DejaVuSans.ttf")):
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / f)))
    b = Book(path, title)
    c, w, h = b.c, stats["width"], stats["height"]

    # Split into as few even pages as stay readable (squares about 3 mm).
    tile_w, tile_h = math.ceil(w / math.ceil(w / 60)), math.ceil(h / math.ceil(h / 74))

    # Cover
    b.text(b.W / 2, b.H - 62, title, 24, "B", align="c")
    b.text(b.W / 2, b.H - 82, "Counted Cross Stitch Pattern", 12, "R", SOFT, "c")
    pic = picture.convert("RGB")
    pic.thumbnail((1400, 1400))
    s = min((b.W - 120) / pic.width, 480 / pic.height)
    pw, ph = pic.width * s, pic.height * s
    c.drawImage(ImageReader(pic), (b.W - pw) / 2, b.H - 104 - ph, pw, ph)
    y = b.H - 104 - ph - 30
    facts = [("Design size", f"{w} x {h} stitches"),
             ("Finished size", f'{w / 14:.1f} x {h / 14:.1f} in on 14 count   |   '
                               f'{w / 16:.1f} x {h / 16:.1f} in on 16 count'),
             ("Colors", f"{stats['colors']} DMC threads, full cross stitch only"),
             ("Total stitches", f"{stats['stitches']:,}")]
    for k, v in facts:
        b.text(90, y, k, 10, "B"); b.text(200, y, v, 10, "R"); y -= 18
    b.end()

    # Instructions
    b.text(36, b.H - 56, "Before you start", 18)
    fw, fh = math.ceil(w / 14 + 6), math.ceil(h / 14 + 6)
    blocks = [
        ("You will need", [f"White 14 count Aida fabric, at least {fw} x {fh} in (3 in spare on every side)",
                           "DMC six-strand cotton in the colors on the thread list",
                           "Tapestry needle size 24, embroidery hoop, scissors"]),
        ("How to stitch", ["Fold the fabric in half both ways. The crease crossing is the center.",
                           "Find the center on the chart using the red arrows, and start near it.",
                           "Each square with a symbol is one full cross, made with 2 strands.",
                           "Keep every top leg of the cross slanting the same way.",
                           "Empty squares are left as bare fabric."]),
        ("How to read the charts", ["The color chart and the black and white chart show the same design.",
                                    "Bold lines are every 10 squares. Numbers count from the top left corner.",
                                    "Pages do not overlap: the next page continues at the next column or row."]),
        ("Good to know", ["Colors on screen and paper differ slightly from real thread.",
                          f"Skein amounts assume about {STITCHES_PER_SKEIN:,} stitches per skein on 14 count.",
                          "This pattern is for personal use. Please do not share or resell the file."])]
    y = b.H - 92
    for head, lines in blocks:
        b.text(36, y, head, 12); y -= 20
        for line in lines:
            b.text(46, y, "•", 10, "R"); b.text(58, y, line, 10, "R"); y -= 17
        y -= 14
    b.end()

    # Thread list
    b.text(36, b.H - 56, "Thread list", 18)
    head = [(40, "Symbol"), (90, "Color"), (140, "DMC"), (195, "Name"), (440, "Stitches"), (520, "Skeins")]
    y = b.H - 84
    for x, t in head:
        b.text(x, y, t, 9, "B", SOFT)
    step = min(20, (b.H - 170) / len(palette))
    for p in palette:
        y -= step
        b.text(54, y, p["symbol"], 12, "S", align="c")
        c.setFillColorRGB(*(v / 255 for v in p["rgb"])); c.setStrokeColorRGB(.6, .6, .6)
        c.setLineWidth(.4); c.rect(90, y - 3, 32, step - 5, fill=1)
        for x, t in ((140, p["code"]), (195, p["name"]), (440, f"{p['stitches']:,}"), (520, str(p["skeins"]))):
            b.text(x, y, t, 10, "R")
    y -= 26
    b.text(40, y, f"Total: {stats['stitches']:,} stitches, {sum(p['skeins'] for p in palette)} skeins", 10)
    b.text(36, 38, "Thread color values: craft-color-codes by MakeBead (makebead.com), CC BY 4.0. "
                   "DMC is a trademark of its owner; this pattern is not affiliated with DMC.", 6.5, "R", SOFT)
    b.end()

    tiles = [(x, y) for y in range(0, h, tile_h) for x in range(0, w, tile_w)]
    for coloured, name in ((True, "Color chart"), (False, "Black and white chart")):
        for n, (x, y) in enumerate(tiles, 1):
            draw_chart(b, grid, palette, x, y, tile_w, tile_h, coloured, f"{name} {n} of {len(tiles)}")
    c.save()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("photo", type=Path)
    ap.add_argument("--name", required=True, help="file name for the results")
    ap.add_argument("--title", required=True)
    ap.add_argument("--out", type=Path, default=HERE / "samples")
    ap.add_argument("--crop", type=lambda s: [float(v) for v in s.split(",")], default=[0, 0, 1, 1],
                    help="left,top,right,bottom as fractions of the photo")
    ap.add_argument("--width", type=int, default=120, help="stitches across")
    ap.add_argument("--colors", type=int, default=28)
    ap.add_argument("--smooth", type=float, default=1.8, help="higher = fewer scattered stitches")
    ap.add_argument("--min-stitches", type=int, default=20)
    ap.add_argument("--no-oval", dest="oval", action="store_false")
    ap.add_argument("--keep-blue", action="store_true", help="for blue eyes or blue-grey fur")
    args = ap.parse_args()
    if args.colors > len(SYMBOLS):
        ap.error(f"at most {len(SYMBOLS)} colors")
    img = ImageOps.exif_transpose(Image.open(args.photo)).convert("RGB")
    grid, palette, stats = build(img, cut_out(img), args)
    args.out.mkdir(parents=True, exist_ok=True)
    picture = mockup(grid, palette)
    picture.save(args.out / f"{args.name}-mockup.jpg", quality=88)
    make_pdf(args.out / f"{args.name}-pattern.pdf", args.title, grid, palette, stats, picture)
    (args.out / f"{args.name}.json").write_text(json.dumps(
        dict(title=args.title, stats=stats, palette=palette, grid=grid.tolist()), ensure_ascii=False))
    print(args.name, stats)


if __name__ == "__main__":
    main()
