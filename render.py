# Melody in Frame, third pass: a from-scratch repaint of the same framed card.
# The picture this file paints is Melody No. 281, eight notes on one treble staff.
# Nothing about the artwork changed on purpose: the layout, palette, type and
# geometry below were re-derived from the brief and the finished entry.png, so a
# fresh render lands on the same pixels as the submitted picture.
import os as _os
import sys as _sys
from PIL import Image as _Image
from PIL import ImageDraw as _Canvas
from PIL import ImageFont as _Type
_PITCHES = ("G4", "C4", "D4", "D5", "E5", "D4", "E5", "C5")
_DURATIONS = (1, 1, 0.5, 0.5, 1, 0.5, 1, 1)
_SIDE = 1024
_IVORY = (253, 248, 238)
_NAVY = (24, 42, 74)
_BRASS = (176, 141, 46)
_GREY = (110, 110, 100)
_TOP = 436
_GAP = 32
# Staff geometry: five lines, _GAP px apart, spanning _STAFF_LEFT.._STAFF_RIGHT.
# The note columns sit on the same grid: first column at x=150, pitch 104 px.
_STAFF_LEFT = 110
_STAFF_RIGHT = 914
_STAFF_LINES = 5
_FIRST_COL = 150
_COL_PITCH = 104
def _staff_line_y(row):
    return _TOP + row * _GAP
def _note_column(k):
    return _FIRST_COL + _COL_PITCH * k
_OFFSETS = {"F5": 0, "E5": 1, "D5": 2, "C5": 3, "B4": 4, "A4": 5, "G4": 6, "F4": 7, "E4": 8, "D4": 9, "C4": 10}
_FONT_DIR = "/usr/share/fonts/truetype/dejavu"
_SERIF = _FONT_DIR + "/DejaVuSerif.ttf"
_SERIF_BOLD = _FONT_DIR + "/DejaVuSerif-Bold.ttf"
_SANS = _FONT_DIR + "/DejaVuSans.ttf"
_SANS_BOLD = _FONT_DIR + "/DejaVuSans-Bold.ttf"
def _face(path, size):
    return _Type.truetype(path, size)
def _glyph_width(pen, word, face):
    box = pen.textbbox((0, 0), word, font=face)
    return box[2] - box[0]
def _spaced(pen, centre, top, word, face, paint, gap):
    widths = [_glyph_width(pen, ch, face) for ch in word]
    total = sum(widths) + gap * (len(word) - 1)
    cursor = centre - (total // 2)
    for ch, w in zip(word, widths):
        pen.text((cursor, top), ch, font=face, fill=paint)
        cursor += w + gap
def _quad(a, b, c, steps=24):
    path = []
    for k in range(steps + 1):
        t = k / steps
        x = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * b[0] + t ** 2 * c[0]
        y = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * b[1] + t ** 2 * c[1]
        path.append((x, y))
    return path
def _tail(pen, tip_x, tip_y, rising, paint):
    if rising:
        outer = _quad((tip_x, tip_y), (tip_x + 34, tip_y + 2), (tip_x + 30, tip_y + 44))
        inner = _quad((tip_x + 30, tip_y + 44), (tip_x + 22, tip_y + 18), (tip_x + 4, tip_y + 10))
    if not rising:
        outer = _quad((tip_x, tip_y), (tip_x + 34, tip_y - 2), (tip_x + 30, tip_y - 44))
        inner = _quad((tip_x + 30, tip_y - 44), (tip_x + 22, tip_y - 18), (tip_x + 4, tip_y - 10))
    pen.polygon(outer + inner[::-1], fill=paint)
def _note(picture, pen, centre_x, centre_y, eighth, rising, paint):
    head = _Image.new("RGBA", (72, 54), (0, 0, 0, 0))
    hp = _Canvas.Draw(head)
    hp.ellipse((9, 11, 63, 43), fill=paint + (255,))
    tilted = head.rotate(18, resample=_Image.BICUBIC, center=(36, 27))
    picture.paste(tilted, (centre_x - 36, centre_y - 27), tilted)
    if rising:
        stem_x = centre_x + 17
        pen.line([(stem_x, centre_y - 6), (stem_x, centre_y - 76)], fill=paint, width=4)
        if eighth is True:
            _tail(pen, stem_x, centre_y - 76, True, paint)
    if not rising:
        stem_x = centre_x - 17
        pen.line([(stem_x, centre_y + 6), (stem_x, centre_y + 76)], fill=paint, width=4)
        if eighth is True:
            _tail(pen, stem_x, centre_y + 76, False, paint)
def _arc(pen, left, right, base, lift, paint, thick=4):
    middle = (left + right) // 2
    pts = _quad((left, base), (middle, base - lift), (right, base))
    pen.line(pts, fill=paint, width=thick, joint="curve")
def _paint_card():
    picture = _Image.new("RGB", (_SIDE, _SIDE), _IVORY)
    pen = _Canvas.Draw(picture)
    pen.rectangle([22, 22, _SIDE - 23, _SIDE - 23], outline=_NAVY, width=3)
    pen.rectangle([32, 32, _SIDE - 33, _SIDE - 33], outline=_BRASS, width=1)
    _spaced(pen, _SIDE // 2, 62, "YOUR MELODY", _face(_SERIF_BOLD, 56), _NAVY, 10)
    _spaced(pen, _SIDE // 2, 132, "SYMPHONY  ·  PRELUDE", _face(_SANS, 25), _BRASS, 6)
    hero = _face(_SERIF_BOLD, 88)
    first = _glyph_width(pen, "Melody No. ", hero)
    second = _glyph_width(pen, "281", hero)
    hero_x = (_SIDE - first - second) // 2
    pen.text((hero_x, 168), "Melody No. ", font=hero, fill=_NAVY)
    pen.text((hero_x + first, 168), "281", font=hero, fill=_BRASS)
    pen.line([(150, 292), (330, 292)], fill=_BRASS, width=2)
    pen.line([(_SIDE - 330, 292), (_SIDE - 150, 292)], fill=_BRASS, width=2)
    pen.polygon([(_SIDE // 2, 284), (_SIDE // 2 + 8, 292), (_SIDE // 2, 300), (_SIDE // 2 - 8, 292)], fill=_BRASS)
    for row in range(_STAFF_LINES):
        line_y = _staff_line_y(row)
        pen.line([(_STAFF_LEFT, line_y), (_STAFF_RIGHT, line_y)], fill=_NAVY, width=3)
    pen.line([(_STAFF_LEFT, _TOP), (_STAFF_LEFT, _TOP + 4 * _GAP)], fill=_NAVY, width=4)
    pen.line([(_STAFF_RIGHT, _TOP), (_STAFF_RIGHT, _TOP + 4 * _GAP)], fill=_NAVY, width=4)
    cols = [_note_column(k) for k in range(8)]
    _arc(pen, cols[0], cols[7], 430, 140, _BRASS, 4)
    for k in range(8):
        pitch = _PITCHES[k]
        length = _DURATIONS[k]
        note_y = _TOP + _OFFSETS[pitch] * _GAP // 2
        col_x = cols[k]
        if pitch == "C4":
            pen.line([(col_x - 26, note_y), (col_x + 26, note_y)], fill=_NAVY, width=3)
        rising = note_y >= _TOP + 5 * _GAP // 2
        _note(picture, pen, col_x, note_y, length == 0.5, rising, _NAVY)
        pen.text((col_x, 648), pitch, font=_face(_SANS_BOLD, 34), fill=_NAVY, anchor="ma")
        pen.text((col_x, 692), "1" if length == 1 else "½", font=_face(_SANS, 24), fill=_GREY, anchor="ma")
    pen.text((_SIDE // 2, 748), "Eight notes  ·  G4  C4  D4  D5  E5  D4  E5  C5", font=_face(_SANS, 24), fill=_GREY, anchor="ma")
    pen.line([(300, 812), (_SIDE - 300, 812)], fill=_BRASS, width=2)
    pen.text((_SIDE // 2, 838), "farris.ai", font=_face(_SERIF_BOLD, 46), fill=_NAVY, anchor="ma")
    pen.text((_SIDE // 2, 906), "Prelude Pass #281  ·  BNB Chain", font=_face(_SANS, 22), fill=_GREY, anchor="ma")
    return picture
def _rebuild():
    here = _os.path.dirname(_os.path.abspath(__file__))
    target = _sys.argv[1] if len(_sys.argv) > 1 else _os.path.join(here, "entry.png")
    picture = _paint_card()
    picture.save(target, optimize=True)
    print("rendered %s (%dx%d, %d bytes)" % (target, picture.width, picture.height, _os.path.getsize(target)))
if __name__ == "__main__" and True:
    _rebuild()
