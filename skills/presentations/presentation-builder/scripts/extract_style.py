"""
extract_style.py - read the visual identity out of whatever the user supplied.

Usage:
  python extract_style.py template.pptx                 # size, layouts, theme fonts/colours, fonts in use
  python extract_style.py old_deck.pdf --images img/    # fonts, page ratio, dominant colours, photos (+ credits)
  python extract_style.py old_deck.pdf --logo 1 0 0 0.25 0.15 --out img/logo.png
        # crop page 1 region given as fractions (x0 y0 x1 y1) and keep only near-white pixels
        # -> white logo with transparency (works for a white logo on a photo)

Prints a summary you can turn into a style.md ```theme block.
"""
import argparse
import collections
import os
import re
import subprocess
import sys
import tempfile
import warnings
import zipfile

warnings.filterwarnings("ignore", category=DeprecationWarning)

from PIL import Image


def pptx_report(path):
    from pptx import Presentation
    from lxml import etree
    prs = Presentation(path)
    W, H = prs.slide_width / 914400, prs.slide_height / 914400
    print(f"slide size: {W:.3f} x {H:.3f} in  (ratio {W / H:.3f}; design canvas 10 x {10 * H / W:.3f})")
    print("layouts:", ", ".join(f"{l.name!r}({len(l.placeholders)} ph)" for l in prs.slide_layouts))
    ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
    with zipfile.ZipFile(path) as z:
        for n in sorted(x for x in z.namelist() if re.match(r"ppt/theme/theme\d+\.xml", x))[:1]:
            root = etree.fromstring(z.read(n))
            for tag in ("majorFont", "minorFont"):
                el = root.find(f".//a:fontScheme/a:{tag}/a:latin", ns)
                print(f"theme {tag}: {el.get('typeface') if el is not None else '-'}")
            for c in ("dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3"):
                el = root.find(f".//a:clrScheme/a:{c}", ns)
                if el is not None and len(el):
                    v = el[0].get("val") or el[0].get("lastClr")
                    print(f"colour {c}: #{v}")
        media = [n for n in z.namelist() if n.startswith("ppt/media/")]
        print(f"media files: {len(media)}")
    fonts = collections.Counter()
    for s in prs.slides:
        for sh in s.shapes:
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if r.text.strip():
                            fonts[r.font.name or "(theme)"] += len(r.text)
    if fonts:
        print("fonts used in slides (chars):", dict(fonts.most_common(6)))
    print(f"slides: {len(prs.slides)}")


def pdf_report(path, images_dir=None, min_px=400):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True).stdout.splitlines()[2:]
    fams = collections.Counter()
    for line in out:
        name = line.split()[0] if line.split() else ""
        name = re.sub(r"^[A-Z]{6}\+", "", name)           # drop subset prefix
        fam = re.split(r"[-,]", name)[0]
        if fam:
            fams[fam] += 1
    print("pdf fonts (family: count):", dict(fams.most_common(8)))
    info = subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout
    m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", info)
    if m:
        w, h = float(m.group(1)), float(m.group(2))
        print(f"page ratio: {w / h:.3f}")
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdftoppm", "-r", "20", "-png", path, os.path.join(td, "p")], check=True)
        cnt = collections.Counter()
        for f in sorted(os.listdir(td)):
            im = Image.open(os.path.join(td, f)).convert("RGB").quantize(6).convert("RGB")
            for c, rgbv in im.getcolors(10000):
                cnt["%02X%02X%02X" % rgbv] += c
        print("dominant colours:", [f"#{k}" for k, _ in cnt.most_common(8)])
        # accent candidates: strongly saturated, bright pixels, binned (small UI accents survive this)
        sat = collections.Counter()
        for f in sorted(os.listdir(td)):
            for r_, g_, b_ in Image.open(os.path.join(td, f)).convert("RGB").getdata():
                mx, mn = max(r_, g_, b_), min(r_, g_, b_)
                if mx > 120 and mx - mn > 90:
                    sat[(r_ // 24 * 24 + 12, g_ // 24 * 24 + 12, b_ // 24 * 24 + 12)] += 1
        print("accent candidates (saturated; photos contribute too, confirm on a rendered page):",
              ["#%02X%02X%02X" % k for k, _ in sat.most_common(4)])
    if images_dir:
        os.makedirs(images_dir, exist_ok=True)
        lst = subprocess.run(["pdfimages", "-list", path], capture_output=True, text=True).stdout.splitlines()[2:]
        pages = {}
        for line in lst:
            p = line.split()
            if len(p) > 4 and p[2] == "image":
                pages[int(p[1])] = int(p[0])
        subprocess.run(["pdfimages", "-all", path, os.path.join(images_dir, "im")], check=True)
        kept = 0
        for f in sorted(os.listdir(images_dir)):
            fp = os.path.join(images_dir, f)
            if not f.startswith("im-"):
                continue
            try:
                im = Image.open(fp)
                ok = im.size[0] >= min_px and im.mode not in ("1", "L")
            except Exception:
                ok = False
            if not ok:
                os.remove(fp)
                continue
            idx = int(re.search(r"im-(\d+)", f).group(1))
            pg = pages.get(idx, "?")
            print(f"  image {f}: {im.size[0]}x{im.size[1]}  page {pg}")
            kept += 1
        print(f"kept {kept} images >= {min_px}px in {images_dir} (pre-darkened 960x540 ones are usually "
              f"the old deck's own backgrounds)")
        txt = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True).stdout
        cred = [l.strip() for l in txt.splitlines()
                if re.search(r"©|Getty|Flickr|Reuters|AFP|CC BY|public domain|Photo|/ ", l)]
        if cred:
            print("possible photo credits found in text:")
            for c in dict.fromkeys(cred):
                print("   ", c[:140])


def logo(path, page, box, out, threshold=235):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdftoppm", "-r", "300", "-f", str(page), "-l", str(page), "-png", path,
                        os.path.join(td, "p")], check=True)
        im = Image.open(os.path.join(td, sorted(os.listdir(td))[0])).convert("L")
    W, H = im.size
    x0, y0, x1, y1 = box
    crop = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    mask = crop.point(lambda v: 255 if v >= threshold else 0)
    bb = mask.getbbox()
    if not bb:
        sys.exit("no near-white pixels in that box")
    mask = mask.crop(bb)
    res = Image.new("RGBA", mask.size, (255, 255, 255, 0))
    res.putalpha(mask)
    res.save(out)
    print(f"logo saved to {out} ({res.size[0]}x{res.size[1]}); check it on a dark background")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--images", help="extract photos from a PDF into this folder")
    ap.add_argument("--min-px", type=int, default=400)
    ap.add_argument("--logo", nargs=5, type=float, metavar=("PAGE", "X0", "Y0", "X1", "Y1"))
    ap.add_argument("--out", default="logo.png")
    a = ap.parse_args()
    if a.logo:
        logo(a.path, int(a.logo[0]), a.logo[1:], a.out)
    elif a.path.lower().endswith((".pptx", ".potx")):
        pptx_report(a.path)
    elif a.path.lower().endswith(".pdf"):
        pdf_report(a.path, a.images, a.min_px)
    else:
        sys.exit("give a .pptx, .potx or .pdf")
