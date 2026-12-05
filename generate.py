"""Draw the Cutest Puppy — a golden retriever puppy, drawn entirely with PIL.

No network, no downloaded photos: every shape (sky, grass, flowers,
butterfly, puppy) is drawn with PIL primitives. Output: entry.png,
1024x1024, saved with optimize=True so it stays well under 1 MiB.
"""

import math
import os

from PIL import Image, ImageDraw

W, H = 1024, 1024

# ---- palette -------------------------------------------------------------
SKY_TOP = (178, 226, 255)
SKY_BOTTOM = (224, 245, 255)
GRASS_TOP = (172, 226, 158)
GRASS_BOTTOM = (138, 205, 130)
GOLD = (232, 178, 92)        # golden retriever coat
GOLD_DARK = (205, 141, 58)   # ears / shading
GOLD_LIGHT = (245, 205, 130) # belly / highlights
CREAM = (250, 235, 200)      # muzzle, chest, cheeks
BROWN = (90, 55, 25)         # eyes
PINK = (255, 150, 165)       # tongue, blush
PINK_DARK = (235, 110, 130)
RED = (214, 48, 49)          # collar
GOLD_BELL = (255, 205, 60)
BLACK = (35, 25, 20)
WHITE = (255, 255, 255)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def fur_strokes(d, cx, cy, rx, ry, color, n=48, length=16, width=4):
    """Short strokes sticking out around an ellipse edge, like fluffy fur."""
    for i in range(n):
        ang = 2 * math.pi * i / n
        x0 = cx + rx * math.cos(ang)
        y0 = cy + ry * math.sin(ang)
        x1 = cx + (rx + length) * math.cos(ang)
        y1 = cy + (ry + length) * math.sin(ang)
        d.line([(x0, y0), (x1, y1)], fill=color, width=width)


def flower(d, cx, cy, petal, center, r=14):
    for k in range(5):
        ang = 2 * math.pi * k / 5 - math.pi / 2
        px = cx + int(11 * math.cos(ang))
        py = cy + int(11 * math.sin(ang))
        d.ellipse([px - r // 2, py - r // 2, px + r // 2, py + r // 2], fill=petal)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=center)


def butterfly(d, cx, cy, color, s=1.0):
    # wings
    d.ellipse([cx - 46 * s, cy - 34 * s, cx - 6 * s, cy + 6 * s], fill=color)
    d.ellipse([cx + 6 * s, cy - 34 * s, cx + 46 * s, cy + 6 * s], fill=color)
    d.ellipse([cx - 38 * s, cy + 2 * s, cx - 6 * s, cy + 30 * s], fill=color)
    d.ellipse([cx + 6 * s, cy + 2 * s, cx + 38 * s, cy + 30 * s], fill=color)
    # wing spots
    d.ellipse([cx - 34 * s, cy - 24 * s, cx - 16 * s, cy - 6 * s], fill=WHITE)
    d.ellipse([cx + 16 * s, cy - 24 * s, cx + 34 * s, cy - 6 * s], fill=WHITE)
    # body + antennae
    d.ellipse([cx - 5 * s, cy - 26 * s, cx + 5 * s, cy + 28 * s], fill=BLACK)
    d.arc([cx - 26 * s, cy - 52 * s, cx - 2 * s, cy - 24 * s], 200, 340, fill=BLACK, width=3)
    d.arc([cx + 2 * s, cy - 52 * s, cx + 26 * s, cy - 24 * s], 200, 340, fill=BLACK, width=3)


def main():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)

    # ---- soft garden background: sky gradient -> grass gradient ---------
    for y in range(H):
        if y < 700:
            t = y / 700
            c = lerp(SKY_TOP, SKY_BOTTOM, t)
        else:
            t = (y - 700) / 324
            c = lerp(GRASS_TOP, GRASS_BOTTOM, t)
        d.line([(0, y), (W - 1, y)], fill=c)

    # sun glow, top-left
    for r, col in ((150, (255, 244, 180)), (110, (255, 238, 150)),
                   (75, (255, 232, 120))):
        d.ellipse([90 - r, 70 - r, 90 + r, 70 + r], fill=col)

    # fluffy clouds
    for cx, cy, s in ((800, 150, 1.0), (240, 210, 0.8), (880, 300, 0.65)):
        d.ellipse([cx - 90 * s, cy - 28 * s, cx - 10 * s, cy + 28 * s], fill=WHITE)
        d.ellipse([cx - 40 * s, cy - 45 * s, cx + 50 * s, cy + 28 * s], fill=WHITE)
        d.ellipse([cx + 10 * s, cy - 25 * s, cx + 95 * s, cy + 28 * s], fill=WHITE)

    # grass blades
    for x in range(20, W, 46):
        hgt = 18 + (x * 7 % 17)
        d.line([(x, 1010), (x + 6, 1010 - hgt)], fill=(110, 185, 105), width=4)
        d.line([(x + 14, 1012), (x + 8, 1012 - hgt)], fill=(125, 200, 115), width=4)

    # little flowers scattered on the grass
    for cx, cy, petal, center in (
        (120, 880, (255, 170, 200), (255, 210, 60)),
        (905, 900, (255, 255, 255), (255, 190, 60)),
        (180, 960, (200, 170, 255), (255, 210, 60)),
        (850, 965, (255, 170, 200), (255, 210, 60)),
        (60, 790, (255, 255, 255), (255, 190, 60)),
        (960, 800, (200, 170, 255), (255, 210, 60)),
        (320, 990, (255, 170, 200), (255, 210, 60)),
        (700, 995, (255, 255, 255), (255, 190, 60)),
    ):
        flower(d, cx, cy, petal, center)
        d.line([(cx, cy + 12), (cx, cy + 34)], fill=(90, 160, 90), width=4)

    # butterfly, top-right
    butterfly(d, 845, 430, (255, 150, 200), s=0.9)

    # ---- soft ground shadow under the puppy (drawn first, puppy on top) ---
    d.ellipse([300, 820, 724, 865], fill=(120, 185, 115))

    # ---- wagging tail (thick curved line, right side) --------------------
    # base starts INSIDE the body so the tail grows out of the body edge
    d.line([(640, 760), (705, 715), (745, 650), (740, 585)],
           fill=GOLD_DARK, width=46, joint="curve")
    d.line([(640, 760), (705, 715), (745, 650), (740, 585)],
           fill=GOLD, width=30, joint="curve")
    # wag motion lines
    d.arc([770, 535, 850, 635], 300, 60, fill=WHITE, width=6)
    d.arc([785, 565, 845, 645], 300, 60, fill=WHITE, width=5)

    # ---- body: sitting puppy --------------------------------------------
    # shifted up 120px so the top of the body overlaps the bottom of the
    # head (head bottom y=595, body top y=580) -> connected neck, no sky gap
    fur_strokes(d, 512, 710, 195, 130, GOLD_LIGHT, n=40, length=14)
    d.ellipse([317, 580, 707, 840], fill=GOLD)          # body
    d.ellipse([390, 640, 634, 840], fill=GOLD_LIGHT)   # cream belly/chest

    # hind paws peeking out at the sides
    d.ellipse([300, 760, 420, 830], fill=GOLD)
    d.ellipse([604, 760, 724, 830], fill=GOLD)
    d.ellipse([330, 785, 400, 825], fill=CREAM)
    d.ellipse([624, 785, 694, 825], fill=CREAM)

    # ---- front legs with tiny toes ---------------------------------------
    for x0 in (430, 552):
        d.rounded_rectangle([x0, 680, x0 + 42, 825], radius=20, fill=GOLD)
        d.rounded_rectangle([x0, 775, x0 + 42, 830], radius=18, fill=CREAM)
        for tx in (x0 + 12, x0 + 28):
            d.line([(tx, 800), (tx, 825)], fill=GOLD_DARK, width=3)

    # ---- head: big and round --------------------------------------------
    fur_strokes(d, 512, 400, 205, 195, GOLD, n=56, length=18)
    d.ellipse([307, 205, 717, 595], fill=GOLD)

    # long floppy ears hanging down both sides
    d.ellipse([272, 260, 392, 560], fill=GOLD_DARK)
    d.ellipse([632, 260, 752, 560], fill=GOLD_DARK)
    d.ellipse([288, 280, 380, 540], fill=(218, 158, 74))
    d.ellipse([644, 280, 736, 540], fill=(218, 158, 74))
    # ear fur tufts
    for x, y in ((300, 545), (330, 558), (700, 545), (690, 558)):
        d.line([(x, y), (x - 8, y + 22)], fill=GOLD_DARK, width=5)
        d.line([(x + 10, y), (x + 16, y + 20)], fill=GOLD_DARK, width=5)

    # forehead tuft
    d.polygon([(470, 225), (512, 170), (554, 225)], fill=GOLD_LIGHT)
    d.polygon([(492, 228), (512, 185), (532, 228)], fill=GOLD)

    # ---- cream muzzle + cheeks -------------------------------------------
    d.ellipse([392, 430, 632, 560], fill=CREAM)
    # pink blush cheeks
    d.ellipse([350, 460, 410, 505], fill=(255, 190, 195))
    d.ellipse([614, 460, 674, 505], fill=(255, 190, 195))

    # ---- big shiny round eyes --------------------------------------------
    for cx in (428, 596):
        d.ellipse([cx - 42, 308, cx + 42, 392], fill=WHITE)      # eye white rim
        d.ellipse([cx - 34, 316, cx + 34, 384], fill=BROWN)      # iris
        d.ellipse([cx - 24, 326, cx + 24, 374], fill=BLACK)      # pupil
        d.ellipse([cx - 20, 322, cx + 2, 344], fill=WHITE)       # sparkle
        d.ellipse([cx + 12, 352, cx + 22, 362], fill=WHITE)      # sparkle 2
        # lashes
        for k, ang in enumerate((-35, -15, 5)):
            a = math.radians(270 + ang)
            x0 = cx + int(40 * math.cos(a))
            y0 = 350 + int(40 * math.sin(a))
            x1 = cx + int(56 * math.cos(a))
            y1 = 350 + int(56 * math.sin(a))
            d.line([(x0, y0), (x1, y1)], fill=BLACK, width=4)
    # happy eyebrows
    d.arc([388, 272, 468, 322], 200, 340, fill=GOLD_DARK, width=7)
    d.arc([556, 272, 636, 322], 200, 340, fill=GOLD_DARK, width=7)

    # ---- shiny black nose -------------------------------------------------
    d.polygon([(512, 448), (462, 478), (512, 512), (562, 478)], fill=BLACK)
    d.ellipse([462, 462, 562, 512], fill=BLACK)
    d.ellipse([478, 466, 505, 484], fill=WHITE)   # glossy highlight
    # mouth line down from nose
    d.line([(512, 512), (512, 536)], fill=BLACK, width=4)
    d.arc([470, 520, 512, 556], 0, 180, fill=BLACK, width=4)
    d.arc([512, 520, 554, 556], 0, 180, fill=BLACK, width=4)

    # ---- little pink tongue sticking out ----------------------------------
    d.rounded_rectangle([482, 540, 542, 610], radius=28, fill=PINK)
    d.line([(512, 552), (512, 600)], fill=PINK_DARK, width=4)
    d.ellipse([492, 548, 532, 568], fill=(255, 180, 190))

    # ---- red collar with golden bell --------------------------------------
    d.arc([380, 540, 644, 660], 0, 180, fill=RED, width=34)
    d.arc([380, 540, 644, 660], 0, 180, fill=(235, 90, 90), width=18)
    d.ellipse([482, 600, 542, 660], fill=GOLD_BELL, outline=(200, 150, 20), width=4)
    d.line([(512, 600), (512, 616)], fill=(200, 150, 20), width=4)
    d.ellipse([502, 632, 522, 652], fill=(200, 150, 20))

    # ---- save --------------------------------------------------------------
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    img.save(out_path, optimize=True)
    print(f"saved {out_path} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
