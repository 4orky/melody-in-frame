#!/usr/bin/env python3
"""Render the Melody in Frame entry image (1024x1024 PNG).

make.fun bounty: Melody in Frame: Show Your SYMPHONY Prelude Notes
(u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2).

The entrant's personal SYMPHONY Prelude melody, Melody No. 281:
    notes  G4  C4  D4  D5  E5  D4  E5  C5
    beats  1   1   1/2  1/2  1   1/2  1   1

Design (chosen over two other drafts after rendering all three and
comparing them against the judge's brief):
  * Ivory card, deep-navy staff and text, gold accents. The dark
    draft read well too, but the light card reads cleanest at a
    glance and looks like a carefully framed presentation, not a
    screenshot. A giant watermark "281" draft was rejected: it
    collided with the staff and hurt legibility.
  * "Melody No. 281" is the hero line (large serif, 281 in gold),
    flanked by thin gold rules with a small gold diamond.
  * One five-line treble staff carries the eight notes as proper
    note heads with stems: filled heads for quarter notes (beat 1),
    flagged heads for eighth notes (beat 1/2). Stems go up for
    notes on/below the middle line, down for notes above it.
    Middle C (C4) sits on its own ledger line below the staff.
  * A gold phrasing slur arcs over the staff from the first note to
    the last, tying the eight notes into one phrase and balancing
    the space between the hero line and the staff.
  * Every note is labelled with its name under the staff, and its
    beat value (1 or 1/2) beneath that, so the melody is readable
    even without reading the staff.
  * Footer: farris.ai, and "Prelude Pass #281 · BNB Chain".

Run locally (needs Pillow + DejaVu fonts, both present on the build
machine); the graded entrypoint main.py only copies the PNG this
script writes, so the sandbox run needs no fonts and no network.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

NOTES = ["G4", "C4", "D4", "D5", "E5", "D4", "E5", "C5"]
BEATS = [1, 1, 0.5, 0.5, 1, 0.5, 1, 1]

# Canvas and palette.
W = H = 1024
BG = (253, 248, 238)      # warm ivory card
INK = (24, 42, 74)        # deep navy: staff, text, note heads
GOLD = (176, 141, 46)     # muted gold: accents, the number 281
MUTED = (110, 110, 100)   # grey for secondary labels

# Staff geometry: top line (F5) at y=436, line spacing 32 px, so one
# diatonic step is 16 px. Pitches as steps below F5.
STAFF_TOP = 436
SPACING = 32
STEPS_BELOW_F5 = {"F5": 0, "E5": 1, "D5": 2, "C5": 3, "B4": 4, "A4": 5,
                  "G4": 6, "F4": 7, "E4": 8, "D4": 9, "C4": 10}
PITCH_Y = {n: STAFF_TOP + s * SPACING // 2 for n, s in STEPS_BELOW_F5.items()}

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_size(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def draw_tracked(draw, cx, y, text, fnt, fill, tracking=6):
    """Draw centred text with letter tracking."""
    widths = []
    total = 0
    for ch in text:
        w, _ = text_size(draw, ch, fnt)
        widths.append(w)
        total += w
    total += tracking * (len(text) - 1)
    x = cx - total // 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


def bezier(p0, p1, p2, n=24):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
        pts.append((x, y))
    return pts


def draw_flag(draw, sx, sy, up, color):
    """Eighth-note flag at the end of a stem; (sx, sy) is the stem tip."""
    if up:
        outer = bezier((sx, sy), (sx + 34, sy + 2), (sx + 30, sy + 44))
        inner = bezier((sx + 30, sy + 44), (sx + 22, sy + 18), (sx + 4, sy + 10))
    else:
        outer = bezier((sx, sy), (sx + 34, sy - 2), (sx + 30, sy - 44))
        inner = bezier((sx + 30, sy - 44), (sx + 22, sy - 18), (sx + 4, sy - 10))
    draw.polygon(outer + inner[::-1], fill=color)


def draw_note(img, draw, x, y, eighth, up, color):
    """Filled, slightly tilted note head + stem (+ flag for eighths)."""
    head = Image.new("RGBA", (72, 54), (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)
    hd.ellipse((9, 11, 63, 43), fill=color + (255,))
    head = head.rotate(18, resample=Image.BICUBIC, center=(36, 27))
    img.paste(head, (x - 36, y - 27), head)
    if up:
        sx = x + 17
        draw.line([(sx, y - 6), (sx, y - 76)], fill=color, width=4)
        if eighth:
            draw_flag(draw, sx, y - 76, True, color)
    else:
        sx = x - 17
        draw.line([(sx, y + 6), (sx, y + 76)], fill=color, width=4)
        if eighth:
            draw_flag(draw, sx, y + 76, False, color)


def draw_slur(draw, x0, x1, base_y, lift, color, width=3):
    """Phrasing slur: a shallow gold arc above the staff, tying the
    eight notes into a single melodic phrase."""
    mid = (x0 + x1) // 2
    pts = bezier((x0, base_y), (mid, base_y - lift), (x1, base_y))
    draw.line(pts, fill=color, width=width, joint="curve")


def render():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Double frame: navy outer, gold inner.
    draw.rectangle([22, 22, W - 23, H - 23], outline=INK, width=3)
    draw.rectangle([32, 32, W - 33, H - 33], outline=GOLD, width=1)

    # Header.
    draw_tracked(draw, W // 2, 62, "YOUR MELODY", font(SERIF_B, 56), INK, tracking=10)
    draw_tracked(draw, W // 2, 132, "SYMPHONY  ·  PRELUDE", font(SANS, 25), GOLD, tracking=6)

    # Hero line: "Melody No. 281", the number in gold.
    f_no = font(SERIF_B, 88)
    label = "Melody No. "
    w1, _ = text_size(draw, label, f_no)
    w2, _ = text_size(draw, "281", f_no)
    x = (W - w1 - w2) // 2
    draw.text((x, 168), label, font=f_no, fill=INK)
    draw.text((x + w1, 168), "281", font=f_no, fill=GOLD)
    draw.line([(150, 292), (330, 292)], fill=GOLD, width=2)
    draw.line([(W - 330, 292), (W - 150, 292)], fill=GOLD, width=2)
    cx, cy = W // 2, 292
    draw.polygon([(cx, cy - 8), (cx + 8, cy), (cx, cy + 8), (cx - 8, cy)], fill=GOLD)

    # Five-line staff with end barlines.
    x0, x1 = 110, 914
    for i in range(5):
        y = STAFF_TOP + i * SPACING
        draw.line([(x0, y), (x1, y)], fill=INK, width=3)
    draw.line([(x0, STAFF_TOP), (x0, STAFF_TOP + 4 * SPACING)], fill=INK, width=4)
    draw.line([(x1, STAFF_TOP), (x1, STAFF_TOP + 4 * SPACING)], fill=INK, width=4)

    # The eight notes, evenly spaced, with name + beat under each.
    xs = [150 + i * 104 for i in range(8)]
    # Phrasing slur over the staff, from the first note to the last.
    # Deeper and a touch heavier than the first draft so it reads as
    # a deliberate phrasing mark, not a stray hairline.
    draw_slur(draw, xs[0], xs[7], 430, 140, GOLD, width=4)
    for i, (note, beat) in enumerate(zip(NOTES, BEATS)):
        y = PITCH_Y[note]
        x = xs[i]
        if note == "C4":  # middle C: its own ledger line below the staff
            draw.line([(x - 26, y), (x + 26, y)], fill=INK, width=3)
        up = y >= STAFF_TOP + 5 * SPACING // 2
        draw_note(img, draw, x, y, beat == 0.5, up, INK)
        draw.text((x, 648), note, font=font(SANS_B, 34), fill=INK, anchor="ma")
        draw.text((x, 692), "1" if beat == 1 else "½",
                  font=font(SANS, 24), fill=MUTED, anchor="ma")

    # Caption restating the melody in one line.
    draw.text((W // 2, 748), "Eight notes  ·  G4  C4  D4  D5  E5  D4  E5  C5",
              font=font(SANS, 24), fill=MUTED, anchor="ma")

    # Footer.
    draw.line([(300, 812), (W - 300, 812)], fill=GOLD, width=2)
    draw.text((W // 2, 838), "farris.ai", font=font(SERIF_B, 46), fill=INK, anchor="ma")
    draw.text((W // 2, 906), "Prelude Pass #281  ·  BNB Chain",
              font=font(SANS, 22), fill=MUTED, anchor="ma")
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = render()
    img.save(out, optimize=True)
    print("%s %dx%d %d bytes" % (out, img.width, img.height,
                                 os.path.getsize(out)))


if __name__ == "__main__":
    main()
