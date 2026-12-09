"""
example_deck.py - a 7-slide reference build showing every pattern in deck_kit.
Run from this folder:  python example_deck.py  ->  example.pptx
Placeholder photos are generated if ./img is empty; in real work they come from the user's material.
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from PIL import Image, ImageFilter
from deck_kit import Deck, Theme, L, R, C, MID

IMG = os.path.join(os.path.dirname(__file__), "img")


def placeholder(name, base):
    os.makedirs(IMG, exist_ok=True)
    p = os.path.join(IMG, name)
    if not os.path.exists(p):
        random.seed(name)
        im = Image.new("RGB", (480, 270), base)
        px = im.load()
        for _ in range(4000):
            x, y = random.randrange(480), random.randrange(270)
            v = random.randint(-60, 60)
            px[x, y] = tuple(max(0, min(255, c + v)) for c in base)
        im.filter(ImageFilter.GaussianBlur(6)).resize((1920, 1080)).save(p)
    return name


bg1 = placeholder("demo_a.jpg", (70, 80, 90))
bg2 = placeholder("demo_b.jpg", (90, 75, 60))

d = Deck(template=None, theme=Theme.resolve(), img_dir=IMG)
t = d.t
STEPS = ["Collect", "Sort", "Rank"]

# 1 Title: photo hero, title right-aligned, rule with diamond
s = d.slide()
d.background(s, bg1, fade=(0.2, 0.7), vfade=(0.0, 0.5))
d.text(s, 3.2, 0.5, 6.3, 1.4, ["Project title", "on two lines"], size=t.sizes["hero_title"], align=R, spacing=0.95)
d.text(s, 3.2, 1.88, 6.3, 0.35, "The research question, in the audience's words", size=15, color="muted", align=R)
d.line(s, 2.2, 2.4, 9.45, 2.4, "text", 0.75); d.diamond(s, 9.45, 2.4)
d.text(s, 3.2, 2.54, 6.3, 0.3, "Author One, Author Two, Author Three", size=10.5, align=R)
d.text(s, 0.55, d.SH - 0.95, 3, 0.25, "Month 2026", size=10.5)
d.credit(s, "Place, year. Photographer / Agency", right=0.5)
d.notes(s, "One or two plain sentences on what the talk is about.")

# 2 Before -> now (two cards, the new one emphasised)
s = d.slide()
d.background(s, bg2, fade=(0.88, 0.6))
d.frame(s, "01  RECAP", "From our first question to this one")
d.card(s, d.X0, 1.45, 3.85, 2.35)
d.label(s, d.X0 + 0.3, 1.7, 3.3, "Before")
d.text(s, d.X0 + 0.3, 2.0, 3.3, 1.6, "The earlier question, shown greyed out.", size=15, color="muted")
d.arrow(s, 4.78, 2.62, 5.25, 2.62, "accent", 2)
d.card(s, 5.45, 1.45, 3.85, 2.35, 0.9, accent_bar=True)
d.label(s, 5.75, 1.7, 3.3, "Now", color="accent")
d.text(s, 5.75, 2.0, 3.3, 1.6, "The new question, in bold.", size=17, bold=True)
d.source(s, "Where this came from")
d.notes(s, "Say what changed and why.")

# 3 Stat + list + the one thing that is missing (dashed accent box)
s = d.slide()
d.background(s, bg1, fade=(0.92, 0.65))
d.frame(s, "02  CASE", "Step 1: what the vote changed")
d.step_nav(s, STEPS, 1)
d.label(s, d.X0, 1.32, 4.5, "What changes")
for i, item in enumerate(["First concrete change", "Second concrete change", "Third concrete change"]):
    y = 1.62 + i * 0.46
    d.shape_text(d.rect(s, d.X0, y + 0.03, 0.3, 0.3, "text"), str(i + 1), 10, "panel")
    d.text(s, d.X0 + 0.45, y, 5.0, 0.36, item, size=13, anchor=MID)
d.stat(s, 6.2, 1.25, 3.1, "54.3%", "yes, date of the vote", size=52, align=R)
d.rect(s, 6.45, 3.28, d.XR - 6.45, 1.2, None, line=("accent", 1), dash=True)
d.label(s, 6.65, 3.44, 2.4, "Missing from both", color="accent")
d.text(s, 6.65, 3.7, 2.45, 0.7, "The thing the argument is about.", size=12.5, bold=True)
d.source(s, "Official source (year)")
d.notes(s, "Walk through the three changes, then the number, then point at the dashed box.")

# 4 Cycle: ring, mirror-symmetric, with a vertical axis of unnumbered sub-nodes at node 1
s = d.slide()
d.background(s, bg2, 0.75)
d.frame(s, "03  FRAMEWORK", "Our framework: a cycle")
cx, cy, r = 5.3, 3.2, 1.45
pos = d.ring(s, cx, cy, r, [(1, 180, "Start", "left"), (2, 252, "Second", "above"),
                            (3, 324, "Third", "right"), (4, 36, "Fourth", "right"),
                            (5, 108, "Fifth", "below")])
ax, h = cx - r, 1.25
d.arrow(s, ax, cy + h - 0.1, ax, cy + 0.3, "accent", 1.75)
d.arrow(s, ax, cy - 0.3, ax, cy - h + 0.1, "accent", 1.75)
for dy, lab in ((-h, "What comes out"), (h, "What goes back in")):
    d.diamond(s, ax, cy + dy, 0.18, "accent")
    d.text(s, ax - 2.6, cy + dy - 0.15, 2.35, 0.3, lab, size=13, align=R, anchor=MID)
d.source(s, "Theory reference (year); our own diagram")
d.notes(s, "Read the ring clockwise. Details of each step are on the following slides, not here.")

# 5 Hierarchy
s = d.slide()
d.background(s, bg1, fade=(0.9, 0.6))
d.frame(s, "03  FRAMEWORK", "Step 3: a hierarchy")
d.step_nav(s, STEPS, 3)
d.pyramid(s, d.X0 + 2.25, 1.4, [
    ("Recognised and acted on", 2.35, "accent", 1.0, "on_accent", False, "Example A"),
    ("Measured, no remedy", 3.05, "text", 0.9, "panel", False, "Example B"),
    ("Known, not counted", 3.75, "muted", 0.55, "text", False, "Example C"),
    ("Never asked", 4.45, None, 1.0, "muted", True, "Example D")], examples_x=5.9)
d.source(s, "Sources")
d.notes(s, "One example per level, then move on.")

# 6 Key statement on an inverted card
s = d.slide()
d.background(s, bg2, 0.75)
d.frame(s, "04  QUESTION", "Our research question")
d.paper_card(s, 1.6, 1.5, 6.8, 2.6)
d.label(s, 1.95, 1.75, 6, "Research question", color="dim")
d.text(s, 1.95, 2.05, 6.1, 1.9, "The full research question goes here, in bold, on the one white card in the deck "
       "section.", size=18, bold=True, color="paper_text", spacing=1.1)
d.source(s, "Sources")

# 7 Questions for the audience
s = d.slide()
d.background(s, bg1, fade=(0.85, 0.5))
d.frame(s, "05  NEXT", "Questions for you")
for i, q in enumerate(["A concrete question people can answer?", "A second one, about their own experience?",
                       "A third one, a choice?"]):
    x = d.X0 + i * 2.9
    d.card(s, x, 1.45, 2.65, 2.7, 0.8)
    d.text(s, x + 0.25, 1.65, 1, 0.6, str(i + 1), size=30, bold=True, color="accent")
    d.text(s, x + 0.25, 2.4, 2.2, 1.6, q, size=15, bold=True, spacing=1.1)

out = d.save(os.path.join(os.path.dirname(__file__), "example.pptx"))
print("saved", out, d.n, "slides")
