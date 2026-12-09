"""
deck_kit.py - primitives for photographic, low-text, high-contrast decks with python-pptx.

Design coordinates are always on a 10-inch-wide canvas (height = 10 * H / W, so 5.625 for 16:9,
7.5 for 4:3). Every position, size, font size and line width is scaled to the real slide size,
so the same layout code works on any template.

    from deck_kit import Deck, Theme
    theme = Theme.resolve(style_md="style.md", template="template.pptx")   # any of them may be None
    d = Deck(template="template.pptx", theme=theme, img_dir="img")
    s = d.slide()
    d.background(s, "photo.jpg", fade=(0.88, 0.5))
    d.frame(s, "01  RECAP", "From our November question to this one")
    ...
    d.save("out.pptx")
"""
import math
import os
import re
import zipfile
from dataclasses import dataclass, field

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

L, R, C = PP_ALIGN.LEFT, PP_ALIGN.RIGHT, PP_ALIGN.CENTER
TOP, MID, BOT = MSO_ANCHOR.TOP, MSO_ANCHOR.MIDDLE, MSO_ANCHOR.BOTTOM
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"


def rgb(hexstr):
    return RGBColor.from_string(hexstr.strip().lstrip("#").upper())


def _luma(hexstr):
    h = hexstr.strip().lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


# ---------------------------------------------------------------------------------------------
# Theme
# ---------------------------------------------------------------------------------------------
@dataclass
class Theme:
    """Colours are hex strings. `mode` decides overlay colour and which colours carry text.

    dark  : light text on photos darkened with black overlays (default)
    light : dark text on photos washed with white overlays
    """
    font: str = "DM Sans"
    title_font: str = None            # None = same as font
    mode: str = "dark"
    text: str = "FFFFFF"              # main text colour
    panel: str = "1B1C1F"             # translucent card colour
    paper: str = "FFFFFF"             # inverted card (the one key statement)
    paper_text: str = "1B1C1F"        # text on the inverted card
    muted: str = "A7ABB2"             # labels, secondary text
    dim: str = "8C9097"               # sources, rules, slide numbers
    accent: str = "E8833A"            # the ONE emphasis colour
    on_accent: str = "1B1C1F"         # text on an accent-filled shape
    sizes: dict = field(default_factory=lambda: dict(
        tag=8, title=24, hero_title=40, statement=20, body=13, small=11, label=8,
        source=7, number=8, big=46, huge=64))

    # --- adaptive constructors -------------------------------------------------------------
    @classmethod
    def resolve(cls, style_md=None, template=None, base=None):
        """Priority: style.md > template theme > base/default. Later sources only fill gaps."""
        t = base or cls()
        if template and template.lower().endswith((".pptx", ".potx")):
            t = t.merge(cls.read_template(template))
        if style_md:
            t = t.merge(cls.read_style_md(style_md))
        return t

    def merge(self, d):
        for k, v in (d or {}).items():
            if v is None:
                continue
            if k == "sizes":
                self.sizes.update(v)
            elif hasattr(self, k):
                setattr(self, k, v)
        if self.mode == "light" and "text" not in (d or {}):
            self.text, self.panel, self.paper, self.paper_text = "1B1C1F", "FFFFFF", "1B1C1F", "FFFFFF"
        return self

    @staticmethod
    def read_style_md(path):
        """Reads `key: value` lines (inside a ```theme fenced block if one exists, else the whole file).
        Keys: font, title_font, mode, text, panel, paper, paper_text, muted, dim, accent, on_accent,
        and size_<name> (e.g. size_title: 26)."""
        raw = open(path, encoding="utf-8").read()
        m = re.search(r"```theme\s*\n(.*?)```", raw, re.S)
        body = m.group(1) if m else raw
        out, sizes = {}, {}
        for line in body.splitlines():
            mm = re.match(r"\s*[-*]?\s*`?([a-z_]+)`?\s*:\s*(.+)$", line)
            if not mm:
                continue
            k = mm.group(1)
            v = re.sub(r"\s+#\s.*$", "", mm.group(2)).strip().strip("`").strip('"').strip("'")
            if k.startswith("size_"):
                try:
                    sizes[k[5:]] = float(v)
                except ValueError:
                    pass
            elif k in Theme.__dataclass_fields__:
                out[k] = v.lstrip("#") if re.fullmatch(r"#?[0-9A-Fa-f]{6}", v) else v
        if sizes:
            out["sizes"] = sizes
        return out

    @staticmethod
    def read_template(path):
        """Fonts and accent from the template's theme. Generic fonts (Arial, Calibri...) are ignored
        so a distinctive font from earlier material can win."""
        generic = {"arial", "calibri", "calibri light", "aptos", "aptos display", "helvetica",
                   "times new roman", "+mn-lt", "+mj-lt", ""}
        out = {}
        with zipfile.ZipFile(path) as z:
            names = sorted(n for n in z.namelist() if re.match(r"ppt/theme/theme\d+\.xml", n))
            if not names:
                return out
            root = etree.fromstring(z.read(names[0]))
        ns = {"a": A_NS}
        major = root.find(".//a:fontScheme/a:majorFont/a:latin", ns)
        minor = root.find(".//a:fontScheme/a:minorFont/a:latin", ns)
        if minor is not None and minor.get("typeface", "").lower() not in generic:
            out["font"] = minor.get("typeface")
        if major is not None and major.get("typeface", "").lower() not in generic:
            out["title_font"] = major.get("typeface")
        acc = root.find(".//a:clrScheme/a:accent1/a:srgbClr", ns)
        if acc is not None:
            out["accent"] = acc.get("val")
        return out

    # convenience
    def c(self, name):
        return rgb(getattr(self, name))

    @property
    def overlay(self):
        return "000000" if self.mode == "dark" else "FFFFFF"


# ---------------------------------------------------------------------------------------------
# Deck
# ---------------------------------------------------------------------------------------------
class Deck:
    def __init__(self, template=None, theme=None, img_dir="img", clear_template_slides=True,
                 widescreen_if_new=True):
        self.t = theme or Theme()
        self.img_dir = img_dir
        self.prs = Presentation(template) if template else Presentation()
        if not template and widescreen_if_new:
            self.prs.slide_width, self.prs.slide_height = Inches(13.333), Inches(7.5)
        W, H = self.prs.slide_width, self.prs.slide_height
        self.K = (W / 914400) / 10.0           # design inch -> real inch
        self.SW, self.SH = 10.0, 10.0 * H / W  # design canvas
        self.X0 = 0.75                          # content left edge
        self.XR = self.SW - 0.7                 # content right edge
        if clear_template_slides:
            lst = self.prs.slides._sldIdLst
            for sid in list(lst):
                self.prs.part.drop_rel(sid.rId)
                lst.remove(sid)
        self.layout = self._blank_layout()
        self.n = 0

    # --- scaling ---------------------------------------------------------------------------
    def I(self, v):
        return Inches(v * self.K)

    def P(self, v):
        return Pt(v * self.K)

    def _blank_layout(self):
        for l in self.prs.slide_layouts:
            if l.name.strip().lower() in ("blank", "leer", "vide", "vuoto", "en blanco"):
                return l
        return min(self.prs.slide_layouts, key=lambda l: len(l.placeholders))

    def slide(self):
        s = self.prs.slides.add_slide(self.layout)
        for ph in list(s.placeholders):
            ph._element.getparent().remove(ph._element)
        self.n += 1
        return s

    def save(self, path):
        self.prs.save(path)
        return path

    # --- shapes ----------------------------------------------------------------------------
    @staticmethod
    def _alpha(clr_el, opacity):
        a = etree.SubElement(clr_el, qn("a:alpha"))
        a.set("val", str(int(opacity * 100000)))

    def rect(self, s, x, y, w, h, color=None, opacity=1.0, shape=MSO_SHAPE.RECTANGLE,
             line=None, dash=False):
        """color/line colours: theme names ('accent', 'text'...) or hex or RGBColor or None."""
        sh = s.shapes.add_shape(shape, self.I(x), self.I(y), self.I(w), self.I(h))
        col = self._col(color)
        if col is None:
            sh.fill.background()
        else:
            sh.fill.solid()
            sh.fill.fore_color.rgb = col
            if opacity < 1:
                self._alpha(sh.fill._xPr.find(qn("a:solidFill")).find(qn("a:srgbClr")), opacity)
        if line is None:
            sh.line.fill.background()
        else:
            sh.line.color.rgb = self._col(line[0])
            sh.line.width = self.P(line[1])
            if dash:
                sh.line.dash_style = MSO_LINE.DASH
        sh.shadow.inherit = False
        return sh

    def _col(self, c):
        if c is None or isinstance(c, RGBColor):
            return c
        if hasattr(self.t, c):
            return self.t.c(c)
        return rgb(c)

    def gradient(self, s, x, y, w, h, a_from, a_to, angle=0, color=None):
        """Overlay whose opacity runs a_from -> a_to. angle 0 = left to right, 90 = top to bottom."""
        color = (color or self.t.overlay).lstrip("#")
        sh = self.rect(s, x, y, w, h, "000000")
        spPr = sh._element.spPr
        spPr.remove(spPr.find(qn("a:solidFill")))
        g = parse_xml(
            f'<a:gradFill xmlns:a="{A_NS}" rotWithShape="1"><a:gsLst>'
            f'<a:gs pos="0"><a:srgbClr val="{color}"><a:alpha val="{int(a_from * 100000)}"/></a:srgbClr></a:gs>'
            f'<a:gs pos="100000"><a:srgbClr val="{color}"><a:alpha val="{int(a_to * 100000)}"/></a:srgbClr></a:gs>'
            f'</a:gsLst><a:lin ang="{int(angle * 60000)}" scaled="0"/></a:gradFill>')
        spPr.insert(list(spPr).index(spPr.find(qn("a:ln"))), g)
        return sh

    def text(self, s, x, y, w, h, runs, size=None, color="text", bold=False, italic=False,
             align=L, anchor=TOP, spacing=None, after=0, track=0, font=None):
        """runs: str | list of paragraphs; a paragraph is a str or a list of (text, overrides) segments.
        overrides: size, bold, italic, color, track, font."""
        size = size or self.t.sizes["body"]
        tb = s.shapes.add_textbox(self.I(x), self.I(y), self.I(w), self.I(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = anchor
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        paras = runs if isinstance(runs, list) else [runs]
        for i, p in enumerate(paras):
            para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            para.alignment = align
            if spacing:
                para.line_spacing = spacing
            if after:
                para.space_after = self.P(after)
            for seg in (p if isinstance(p, list) else [p]):
                t, o = (seg, {}) if isinstance(seg, str) else seg
                r = para.add_run()
                r.text = t
                f = r.font
                f.name = o.get("font", font or self.t.font)
                f.size = self.P(o.get("size", size))
                f.bold = o.get("bold", bold)
                f.italic = o.get("italic", italic)
                f.color.rgb = self._col(o.get("color", color))
                tr = o.get("track", track)
                if tr:
                    r._r.get_or_add_rPr().set("spc", str(int(tr * 100 * self.K)))
        return tb

    def shape_text(self, sh, t, size, color, bold=True, align=C, margin=0.08):
        tf = sh.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MID
        tf.margin_left = tf.margin_right = self.I(margin)
        tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = align
        r = p.add_run()
        r.text = t
        r.font.size = self.P(size)
        r.font.bold = bold
        r.font.color.rgb = self._col(color)
        r.font.name = self.t.font
        return sh

    def line(self, s, x1, y1, x2, y2, color="text", width=1.0, dash=False):
        c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, self.I(x1), self.I(y1), self.I(x2), self.I(y2))
        c.line.color.rgb = self._col(color)
        c.line.width = self.P(width)
        if dash:
            c.line.dash_style = MSO_LINE.DASH
        return c

    def arrow(self, s, x1, y1, x2, y2, color="muted", width=1.25):
        c = self.line(s, x1, y1, x2, y2, color, width)
        t = etree.SubElement(c.line._get_or_add_ln(), qn("a:tailEnd"))
        t.set("type", "triangle"); t.set("w", "med"); t.set("len", "med")
        return c

    def diamond(self, s, cx, cy, d=0.09, color="text"):
        return self.rect(s, cx - d / 2, cy - d / 2, d, d, color, shape=MSO_SHAPE.DIAMOND)

    def dot(self, s, cx, cy, d, color="text", label=None, label_size=10, label_color="on_accent",
            outline=None):
        c = self.rect(s, cx - d / 2, cy - d / 2, d, d, color, shape=MSO_SHAPE.OVAL,
                      line=outline)
        if label is not None:
            self.shape_text(c, str(label), label_size, label_color, margin=0)
        return c

    # --- images ----------------------------------------------------------------------------
    def photo(self, s, img, x=0, y=0, w=None, h=None):
        """Picture cropped to fill the box, never stretched."""
        w = self.SW if w is None else w
        h = self.SH if h is None else h
        path = img if os.path.isabs(img) else os.path.join(self.img_dir, img)
        pic = s.shapes.add_picture(path, self.I(x), self.I(y), self.I(w), self.I(h))
        iw, ih = Image.open(path).size
        ir, br = iw / ih, w / h
        if ir > br:
            pic.crop_left = pic.crop_right = (1 - br / ir) / 2
        else:
            pic.crop_top = pic.crop_bottom = (1 - ir / br) / 2
        return pic

    def background(self, s, img=None, dark=0.55, fade=None, vfade=None):
        """Full-bleed photo + overlay. fade=(left, right) opacities; vfade=(top, bottom) adds a
        second vertical gradient. Missing image -> plain panel colour plus a visible warning."""
        path = None if img is None else (img if os.path.isabs(img) else os.path.join(self.img_dir, img))
        if path and os.path.exists(path):
            self.photo(s, path)
            if fade:
                self.gradient(s, 0, 0, self.SW, self.SH, fade[0], fade[1])
            elif dark > 0:
                self.rect(s, 0, 0, self.SW, self.SH, self.t.overlay, dark)
            if vfade:
                self.gradient(s, 0, 0, self.SW, self.SH, vfade[0], vfade[1], angle=90)
        else:
            self.rect(s, 0, 0, self.SW, self.SH, self.t.panel if self.t.mode == "dark" else "F4F4F2")
            if img:
                self.text(s, self.SW - 4.2, 0.1, 4.0, 0.2, f"[missing image: {img}]", size=7,
                          color="dim", align=R)

    # --- page furniture --------------------------------------------------------------------
    def frame(self, s, tag, title, number=True, rule=True):
        """Section tag (accent square + tracked caps), plain title, vertical rule with diamond,
        slide number. Keep titles to one line."""
        sz = self.t.sizes
        if rule:
            self.line(s, 0.38, 0.42, 0.38, self.SH, "text", 0.75)
            self.diamond(s, 0.38, 0.42)
        self.rect(s, self.X0, 0.385, 0.07, 0.07, "accent")
        self.text(s, self.X0 + 0.14, 0.345, 6, 0.2, tag, size=sz["tag"], bold=True, color="muted", track=1.2)
        self.text(s, self.X0, 0.56, 8.6, 0.5, title, size=sz["title"],
                  font=self.t.title_font or self.t.font)
        if number:
            self.text(s, self.SW - 0.75, self.SH - 0.33, 0.4, 0.2, str(self.n), size=sz["number"],
                      color="dim", align=R)

    def source(self, s, t):
        self.text(s, self.X0, self.SH - 0.33, 6.4, 0.2, t, size=self.t.sizes["source"], color="dim")

    def credit(self, s, t, right=0.95):
        self.text(s, self.SW - right - 4.0, self.SH - 0.33, 4.0, 0.2, t, size=self.t.sizes["source"],
                  italic=True, color="dim", align=R)

    def notes(self, s, t):
        s.notes_slide.notes_text_frame.text = t

    def label(self, s, x, y, w, t, color="muted", align=L):
        """Small tracked caps label above a block (8pt)."""
        return self.text(s, x, y, w, 0.2, t.upper(), size=self.t.sizes["label"], bold=True,
                         color=color, track=1.2, align=align)

    def card(self, s, x, y, w, h, opacity=0.8, accent_bar=False):
        c = self.rect(s, x, y, w, h, "panel", opacity)
        if accent_bar:
            self.rect(s, x, y, 0.05, h, "accent")
        return c

    def paper_card(self, s, x, y, w, h):
        """Inverted card: the single most important statement on the slide."""
        return self.rect(s, x, y, w, h, "paper")

    def stat(self, s, x, y, w, number, caption, size=None, color="text", align=L):
        """Big number + one-line caption. The number is the focal point."""
        size = size or self.t.sizes["big"]
        h = size / 72 * 1.25
        self.text(s, x, y, w, h, number, size=size, bold=True, color=color, align=align)
        self.text(s, x, y + h, w, 0.5, caption, size=self.t.sizes["small"], color="muted", align=align,
                  spacing=1.05)

    # --- navigation for multi-step sections ---------------------------------------------------
    def step_nav(self, s, steps, active, label=None):
        """Numbered dots top right; active one filled with accent; name of the step under them."""
        n, d, gap, y = len(steps), 0.2, 0.28, 0.37
        x0 = self.SW - 0.75 - (n - 1) * gap - d
        for i in range(n):
            on = i + 1 == active
            c = self.rect(s, x0 + i * gap, y, d, d, "accent" if on else None, shape=MSO_SHAPE.OVAL,
                          line=None if on else ("muted", 0.75))
            self.shape_text(c, str(i + 1), 7, "on_accent" if on else "muted", margin=0)
        self.text(s, x0 - 0.6, y + 0.27, (n - 1) * gap + d + 1.2, 0.2,
                  (label or steps[active - 1]).upper(), size=7, bold=True, color="accent", align=C, track=1)

    # --- diagrams ---------------------------------------------------------------------------
    def ring(self, s, cx, cy, r, nodes, start_highlight=True, arrowheads=True, node_d=0.44,
             ring_color="muted", label_size=14):
        """Cycle diagram. nodes: list of (number_or_None, angle_deg, name, label_side) where angle is
        measured clockwise from 3 o'clock (y grows downward) and label_side in 'left','right',
        'above','below'. Arrowheads are drawn halfway between consecutive nodes, pointing clockwise.
        Returns {name: (x, y)} so callers can attach sub-nodes or axes."""
        def P(deg, rad=r):
            t = math.radians(deg)
            return cx + rad * math.cos(t), cy + rad * math.sin(t)

        self.rect(s, cx - r, cy - r, 2 * r, 2 * r, None, shape=MSO_SHAPE.OVAL, line=(ring_color, 1.25))
        angs = [n[1] % 360 for n in nodes]
        if arrowheads:
            for i, a in enumerate(angs):
                b = angs[(i + 1) % len(angs)]
                span = (b - a) % 360 or 360
                mid = a + span / 2
                x, y = P(mid)
                sz = 0.13
                tri = self.rect(s, x - sz / 2, y - sz / 2, sz, sz, "text", shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
                tri.rotation = (mid + 180) % 360
        pos = {}
        for i, (num, deg, name, side) in enumerate(nodes):
            x, y = P(deg)
            hi = start_highlight and i == 0
            d = node_d * (1.12 if hi else 1)
            self.dot(s, x, y, d, "accent" if hi else "text", label=num, label_size=12,
                     label_color="on_accent" if hi else "panel")
            lw = 2.8
            if side == "left":
                self.text(s, x - d / 2 - 0.15 - lw, y - 0.17, lw, 0.34, name, size=label_size, bold=True,
                          align=R, anchor=MID)
            elif side == "right":
                self.text(s, x + d / 2 + 0.15, y - 0.17, lw, 0.34, name, size=label_size, bold=True, anchor=MID)
            elif side == "above":
                self.text(s, x - lw / 2, y - d / 2 - 0.42, lw, 0.34, name, size=label_size, bold=True,
                          align=C, anchor=MID)
            else:
                self.text(s, x - lw / 2, y + d / 2 + 0.06, lw, 0.34, name, size=label_size, bold=True,
                          align=C, anchor=MID)
            pos[name] = (x, y)
        return pos

    def pyramid(self, s, cx, y0, levels, row_h=0.56, gap=0.12, examples_x=None):
        """Stacked bars, narrow (top, most recognised) to wide (bottom). levels: list of
        (name, width, fill, opacity, text_color, dashed, example_or_None)."""
        for i, (name, w, fill, op, tc, dashed, ex) in enumerate(levels):
            y = y0 + i * (row_h + gap)
            b = self.rect(s, cx - w / 2, y, w, row_h, fill, op,
                          line=("muted", 1) if dashed else None, dash=dashed)
            self.shape_text(b, name, 10.5, tc)
            if ex and examples_x:
                self.line(s, cx + w / 2 + 0.1, y + row_h / 2, examples_x - 0.15, y + row_h / 2, "dim", 0.5,
                          dash=True)
                self.text(s, examples_x, y + 0.08, self.XR - examples_x, row_h - 0.16, ex,
                          size=12.5, color="muted" if dashed else "text", anchor=MID)
