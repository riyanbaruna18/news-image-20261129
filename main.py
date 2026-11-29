#!/usr/bin/env python3
"""The Sunday Chart -- Sunday 29 November 2026 (nautical chart).

A NEW visual concept for the daily news-image series, per the user's
standing rule (every date a different concept):
- 25-27 Nov: globe + red thread.
- 28 Nov: dense broadsheet (deep teal masthead, gold rules, panel grid,
  dotted map in a corner box).
- 28 Nov v1: river timeline.
- 29 Nov (this entry): a NAUTICAL CHART. Parchment sea-chart, navy ink,
  brass compass rose, graticule, solid landmasses, numbered buoy pins.
  The chart is the hero (full width); the day's stories are the ship's
  log below it, numbers matching the chart pins.

Keeps what won on 26 Nov: complete, neat, as detailed as possible --
27 dated stories, a logbook strip of 6 key numbers, a tide table (UTC
timeline), a region count, source-certainty badges (OFFICIAL / CONFIRMED
/ REPORTED / CLAIM), a DATE CHECK box that names what was left out.

27 real dated stories from Sunday 29 November 2026: 11 numbered log
entries pinned on the chart + 16 more in the log. Every story is real
and sourced; stories from other days were deliberately excluded.

Python 3.13, standard library only. No network, no clock, no file reads:
every pixel is computed here. Two runs write byte-identical files.

Usage: MAKEFUN_OUTPUT_DIR=out python3 main.py   -> out/entry.png
       (default output dir is /output)
"""

import math
import os
import struct
import zlib

W = 1024
H = 1024

# ---------------------------------------------------------------- palette
# Fresh identity: parchment chart + navy ink + brass + vermilion.
PAPER = (246, 238, 220)      # parchment
PANEL = (255, 252, 244)      # card cream
SEA = (216, 230, 230)        # pale chart sea
LAND = (158, 172, 140)       # sage landmass
NAVY = (18, 38, 66)          # deep chart ink
NAVY2 = (30, 62, 96)         # lighter navy
BRASS = (176, 132, 40)       # brass / gold
BRASS_LT = (238, 214, 150)
VERMILION = (186, 58, 38)
SEAGREEN = (46, 110, 96)
INK = (28, 34, 40)
GREY = (100, 104, 100)
LINE = (196, 186, 160)
WHITE = (255, 255, 255)
BLACK = (20, 20, 24)

# region colours (pins, badges, region chips)
REG = {
    'EUROPE': (31, 93, 140),
    'N. AMERICA': (198, 84, 32),
    'MID. EAST': (122, 63, 120),
    'LAT. AM.': (150, 40, 64),
    'E & SE ASIA': (46, 125, 90),
    'S. ASIA': (178, 132, 28),
    'OCEANIA': (38, 132, 150),
    'SUB-SAH.': (120, 72, 48),
}

# ------------------------------------------------------------------- font
# 5x7 bitmap font, drawn from scratch here. '#' = ink, '.' = empty.
FONT = {
    'A': (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'B': ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    'C': (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    'D': ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    'E': ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    'F': ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    'G': (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    'H': ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'I': (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    'J': ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    'K': ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    'L': ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    'M': ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    'N': ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    'O': (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'P': ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    'Q': (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    'R': ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    'S': (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    'T': ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    'U': ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'V': ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    'W': ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    'X': ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    'Y': ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    'Z': ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    '0': (".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."),
    '1': ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    '2': (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    '3': ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    '4': ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    '5': ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    '6': (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    '7': ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."),
    '8': (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    '9': (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    ' ': (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    '.': (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ',': (".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."),
    '-': (".....", ".....", ".....", "#####", ".....", ".....", "....."),
    "'": ("..#..", "..#..", ".....", ".....", ".....", ".....", "....."),
    ':': (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    '!': ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    '/': ("....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."),
    '|': ("..#..", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    '(': ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ')': (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    '&': (".##..", "#..#.", "#..#.", ".#...", "#.#.#", "#..#.", ".##.#"),
    '+': (".....", "..#..", "..#..", ".###.", "..#..", "..#..", "....."),
    '%': ("##..#", "##.#.", "...#.", "..#..", ".#...", "#.#.#", "#..##"),
    '?': (".###.", "#...#", "....#", "..##.", "..#..", ".....", "..#.."),
    ';': (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    '$': ("..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."),
    '=': (".....", ".....", "#####", ".....", "#####", ".....", "....."),
    '"': (".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."),
    '*': (".....", ".#.#.", "..#..", ".###.", "..#..", ".#.#.", "....."),
    '<': ("...#.", "..#..", ".#...", "#....", ".#...", "..#..", "...#."),
    '>': (".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."),
    '[': (".###.", ".#...", ".#...", ".#...", ".#...", ".#...", ".###."),
    ']': (".###.", "...#.", "...#.", "...#.", "...#.", "...#.", ".###."),
}


def text_w(s, scale):
    return len(s) * 6 * scale


# ----------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i] = c[0]
            self.px[i + 1] = c[1]
            self.px[i + 2] = c[2]

    def fill_rect(self, x0, y0, x1, y1, c):
        x0 = max(0, x0)
        y0 = max(0, y0)
        x1 = min(self.w, x1)
        y1 = min(self.h, y1)
        for y in range(y0, y1):
            base = (y * self.w + x0) * 3
            for x in range(x0, x1):
                i = base + (x - x0) * 3
                self.px[i] = c[0]
                self.px[i + 1] = c[1]
                self.px[i + 2] = c[2]

    def hline(self, x0, x1, y, c):
        if x0 > x1:
            x0, x1 = x1, x0
        self.fill_rect(x0, y, x1 + 1, y + 1, c)

    def vline(self, x, y0, y1, c):
        if y0 > y1:
            y0, y1 = y1, y0
        self.fill_rect(x, y0, x + 1, y1 + 1, c)

    def line(self, x0, y0, x1, y1, c):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c):
        # Filled disc, one horizontal span per row.
        for dy in range(-r, r + 1):
            half = math.isqrt(r * r - dy * dy)
            self.hline(cx - half, cx + half, cy + dy, c)

    def ring(self, cx, cy, r, c):
        for a in range(360):
            t = math.radians(a)
            self.set(int(cx + r * math.cos(t)), int(cy + r * math.sin(t)), c)

    def ellipse(self, cx, cy, rx, ry, c):
        for y in range(cy - ry, cy + ry + 1):
            dy = (y - cy) / ry if ry else 0
            rem = 1 - dy * dy
            if rem < 0:
                continue
            dx = int(rx * rem ** 0.5)
            self.hline(cx - dx, cx + dx, y, c)

    def polygon(self, pts, c):
        ys = [p[1] for p in pts]
        for y in range(max(0, min(ys)), min(self.h, max(ys) + 1)):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    t = (y - y0) / (y1 - y0)
                    xs.append(x0 + t * (x1 - x0))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self.hline(int(xs[k]), int(xs[k + 1]), y, c)

    def text(self, s, x, y, scale, c):
        # 5x7 bitmap font; every set bit paints one scale x scale block.
        # Unknown glyphs fall back to "?".
        pen = x
        for ch in s.upper():
            glyph = FONT.get(ch, FONT["?"])
            for row, bits in enumerate(glyph):
                for col, bit in enumerate(bits):
                    if bit == "#":
                        self.fill_rect(pen + col * scale,
                                       y + row * scale,
                                       pen + (col + 1) * scale,
                                       y + (row + 1) * scale, c)
            pen += 6 * scale

    def text_centre(self, s, cx, y, scale, c):
        start = cx - (len(s) * 6 * scale) // 2
        self.text(s, start, y, scale, c)


# -------------------------------------------------------------- png write
def write_png(cv, path):
    # One PNG: signature, IHDR (8-bit RGB), a single IDAT holding every
    # scanline with filter byte 0, then IEND. zlib level 6 is
    # deterministic, so two runs write byte-identical files.
    rows = bytearray()
    row_bytes = W * 3
    for row in range(H):
        rows.append(0)
        rows += cv.px[row * row_bytes:(row + 1) * row_bytes]

    def chunk(kind, payload):
        body = kind + payload
        return (struct.pack(">I", len(payload)) + body +
                struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF))

    signature = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
    ihdr = struct.pack(">II", W, H) + bytes([8, 2, 0, 0, 0])
    parts = [signature,
             chunk(b"IHDR", ihdr),
             chunk(b"IDAT", zlib.compress(bytes(rows), level=6)),
             chunk(b"IEND", b"")]
    blob = b"".join(parts)
    with open(path, "wb") as handle:
        handle.write(blob)
    return len(blob)


# ------------------------------------------------------------------ wrap
def wrap_words(s, max_chars):
    """Greedy word wrap; returns list of lines, each <= max_chars."""
    words = s.split()
    lines = []
    cur = ""
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= max_chars:
            cur += " " + w
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def tint(c, f=0.82):
    return tuple(int(c[i] + (255 - c[i]) * f) for i in range(3))


# ------------------------------------------------------------ flat icons
# Each draws a small flat-vector scene inside a 34x34 box (x, y).
def icon(cv, kind, x, y):
    if kind == 'ballot':  # ballot box + slip + sun
        cv.fill_rect(x + 7, y + 14, x + 25, y + 30, (52, 90, 140))
        cv.fill_rect(x + 5, y + 12, x + 27, y + 15, (31, 60, 96))
        cv.polygon([(x + 15, y + 2), (x + 18, y + 7), (x + 17, y + 11),
                    (x + 13, y + 11), (x + 12, y + 7)], WHITE)
        cv.circle(x + 29, y + 6, 4, BRASS)
    elif kind == 'waves':  # flooded house + waves
        cv.polygon([(x + 4, y + 16), (x + 17, y + 6), (x + 30, y + 16)],
                   VERMILION)
        cv.fill_rect(x + 8, y + 16, x + 26, y + 26, (232, 214, 178))
        cv.fill_rect(x + 14, y + 20, x + 20, y + 26, (90, 60, 40))
        cv.hline(x + 2, x + 10, y + 29, NAVY2)
        cv.hline(x + 12, x + 20, y + 31, NAVY2)
        cv.hline(x + 22, x + 32, y + 29, NAVY2)
        cv.hline(x + 6, x + 14, y + 33, NAVY2)
        cv.hline(x + 18, x + 28, y + 33, NAVY2)
    elif kind == 'racecar':  # car + chequered flag
        cv.line(x + 26, y + 4, x + 26, y + 16, INK)
        cv.fill_rect(x + 26, y + 4, x + 33, y + 11, NAVY2)
        cv.fill_rect(x + 27, y + 5, x + 29, y + 7, WHITE)
        cv.fill_rect(x + 30, y + 8, x + 32, y + 10, WHITE)
        cv.polygon([(x + 2, y + 22), (x + 8, y + 16), (x + 16, y + 16),
                    (x + 22, y + 22), (x + 30, y + 22), (x + 30, y + 26),
                    (x + 2, y + 26)], VERMILION)
        cv.circle(x + 9, y + 27, 4, INK)
        cv.circle(x + 9, y + 27, 2, WHITE)
        cv.circle(x + 25, y + 27, 4, INK)
        cv.circle(x + 25, y + 27, 2, WHITE)
    elif kind == 'scales':  # balance scales
        cv.fill_rect(x + 16, y + 4, x + 18, y + 28, INK)
        cv.fill_rect(x + 10, y + 28, x + 24, y + 30, INK)
        cv.line(x + 4, y + 8, x + 30, y + 8, INK)
        for sx in (6, 28):
            cv.line(x + sx, y + 8, x + sx - 4, y + 15, INK)
            cv.line(x + sx, y + 8, x + sx + 4, y + 15, INK)
            cv.ellipse(x + sx, y + 16, 5, 2, BRASS)
        cv.circle(x + 17, y + 4, 2, BRASS)
    elif kind == 'plane':  # transport plane
        cv.polygon([(x + 2, y + 18), (x + 28, y + 14), (x + 32, y + 16),
                    (x + 28, y + 19), (x + 2, y + 21)], NAVY2)
        cv.polygon([(x + 12, y + 14), (x + 18, y + 6), (x + 21, y + 6),
                    (x + 17, y + 14)], NAVY2)
        cv.polygon([(x + 4, y + 15), (x + 7, y + 9), (x + 9, y + 9),
                    (x + 8, y + 15)], NAVY2)
        cv.hline(x + 14, x + 22, y + 16, WHITE)
    elif kind == 'gavel':  # judge's gavel
        cv.fill_rect(x + 6, y + 6, x + 22, y + 12, (120, 72, 48))
        cv.line(x + 17, y + 12, x + 26, y + 26, (120, 72, 48))
        cv.line(x + 18, y + 12, x + 27, y + 26, (120, 72, 48))
        cv.fill_rect(x + 20, y + 28, x + 32, y + 30, (120, 72, 48))
        cv.line(x + 27, y + 4, x + 31, y + 8, BRASS)
        cv.line(x + 29, y + 3, x + 31, y + 5, BRASS)
    elif kind == 'megaphone':  # protest megaphone
        cv.polygon([(x + 6, y + 14), (x + 6, y + 22), (x + 26, y + 28),
                    (x + 26, y + 8)], VERMILION)
        cv.fill_rect(x + 8, y + 22, x + 12, y + 30, INK)
        cv.vline(x + 26, y + 8, y + 28, INK)
        cv.vline(x + 30, y + 12, y + 24, GREY)
        cv.vline(x + 33, y + 14, y + 22, GREY)
    elif kind == 'missile':  # skyline + arc + intercept burst
        for bx, bh in [(2, 8), (9, 12), (16, 6)]:
            cv.fill_rect(x + bx, y + 30 - bh, x + bx + 5, y + 30,
                         (52, 72, 96))
        for t in range(5):
            px = x + 4 + t * 5
            py = y + 16 - int(8 * math.sin(t / 4.0 * math.pi))
            cv.circle(px, py, 1, BRASS)
        cv.circle(x + 27, y + 7, 4, BRASS)
        cv.line(x + 27, y + 1, x + 27, y + 13, WHITE)
        cv.line(x + 21, y + 7, x + 33, y + 7, WHITE)
    elif kind == 'drone':  # quadcopter
        cv.fill_rect(x + 13, y + 14, x + 21, y + 20, INK)
        cv.line(x + 6, y + 10, x + 13, y + 15, INK)
        cv.line(x + 28, y + 10, x + 21, y + 15, INK)
        cv.line(x + 6, y + 24, x + 13, y + 19, INK)
        cv.line(x + 28, y + 24, x + 21, y + 19, INK)
        cv.hline(x + 2, x + 10, y + 9, GREY)
        cv.hline(x + 24, x + 32, y + 9, GREY)
        cv.hline(x + 2, x + 10, y + 25, GREY)
        cv.hline(x + 24, x + 32, y + 25, GREY)
        cv.circle(x + 17, y + 17, 2, VERMILION)
    elif kind == 'prison':  # cell bars
        cv.fill_rect(x + 4, y + 6, x + 30, y + 30, (200, 190, 170))
        cv.hline(x + 4, x + 30, y + 6, INK)
        for bx in (9, 15, 21, 27):
            cv.vline(x + bx, y + 6, y + 30, INK)
        cv.fill_rect(x + 4, y + 28, x + 30, y + 30, INK)
    elif kind == 'syringe':  # vaccine syringe
        cv.fill_rect(x + 14, y + 6, x + 20, y + 20, WHITE)
        cv.vline(x + 14, y + 6, y + 20, INK)
        cv.vline(x + 20, y + 6, y + 20, INK)
        cv.fill_rect(x + 15, y + 12, x + 19, y + 19, SEAGREEN)
        cv.hline(x + 14, x + 17, y + 10, GREY)
        cv.hline(x + 14, x + 17, y + 14, GREY)
        cv.vline(x + 17, y + 2, y + 6, INK)
        cv.hline(x + 13, x + 21, y + 2, INK)
        cv.vline(x + 17, y + 20, y + 30, INK)


def compass_rose(cv, cx, cy, r):
    """8-point compass rose: long navy points, short brass diagonals."""
    for a in (0, 90, 180, 270):
        t = math.radians(a)
        dx = int(r * math.cos(t))
        dy = int(r * math.sin(t))
        px = int((r * 0.28) * math.cos(t + math.pi / 2))
        py = int((r * 0.28) * math.sin(t + math.pi / 2))
        cv.polygon([(cx + dx, cy + dy), (cx + px, cy + py),
                    (cx - px, cy - py)], NAVY)
    for a in (45, 135, 225, 315):
        t = math.radians(a)
        dx = int((r * 0.62) * math.cos(t))
        dy = int((r * 0.62) * math.sin(t))
        px = int((r * 0.2) * math.cos(t + math.pi / 2))
        py = int((r * 0.2) * math.sin(t + math.pi / 2))
        cv.polygon([(cx + dx, cy + dy), (cx + px, cy + py),
                    (cx - px, cy - py)], BRASS)
    cv.circle(cx, cy, 5, BRASS)
    cv.circle(cx, cy, 3, NAVY)
    cv.text("N", cx - 3, cy - r - 9, 1, NAVY)


# ------------------------------------------------------- chart world map
# Coarse equirectangular land mask: 64 cols x 28 rows, '#' = land.
MAP_SPANS = [
    [(22, 27)],
    [(3, 8), (20, 28), (40, 58)],
    [(2, 10), (11, 20), (20, 26), (30, 32), (36, 60)],
    [(3, 9), (10, 22), (27, 27), (30, 33), (37, 60)],
    [(8, 24), (28, 28), (30, 33), (34, 60)],
    [(8, 23), (28, 29), (30, 36), (37, 55), (57, 58)],
    [(6, 20), (30, 44), (45, 55), (56, 58)],
    [(5, 20), (30, 36), (37, 43), (44, 52), (56, 57)],
    [(5, 18), (29, 36), (38, 46)],
    [(9, 13), (29, 37), (38, 41), (41, 44), (46, 50), (53, 53)],
    [(10, 13), (29, 37), (38, 41), (41, 43), (46, 50), (53, 53)],
    [(11, 14), (15, 19), (29, 38), (46, 49)],
    [(15, 20), (30, 38), (48, 54)],
    [(15, 20), (30, 38), (49, 54)],
    [(16, 20), (30, 39), (50, 55)],
    [(16, 20), (30, 37), (52, 57)],
    [(16, 19), (30, 36), (38, 38), (51, 58)],
    [(17, 19), (30, 34), (51, 58)],
    [(17, 19), (31, 33), (52, 57), (59, 60)],
    [(17, 18), (53, 58), (59, 59)],
    [(17, 18)],
    [(17, 18)],
    [(17, 17)],
    [], [], [], [], [],
]
MAP = []
for _r in range(28):
    row = ['.'] * 64
    if _r < len(MAP_SPANS):
        for _a, _b in MAP_SPANS[_r]:
            for _c in range(_a, _b + 1):
                row[_c] = '#'
    MAP.append(''.join(row))

# (lon, lat) of the 11 numbered main stories, in story order.
PIN_LONLAT = [
    (-3.7, 40.4),    # 1 Spain (Madrid)
    (-80.6, -5.2),   # 2 Piura, Peru
    (51.5, 25.3),    # 3 Qatar (Doha)
    (121.0, 14.6),   # 4 Manila
    (73.1, 33.7),    # 5 Islamabad
    (44.4, 33.3),    # 6 Baghdad
    (-66.1, 18.5),   # 7 San Juan, Puerto Rico
    (46.7, 24.7),    # 8 Riyadh
    (19.8, 41.3),    # 9 Tirana
    (-74.1, 4.7),    # 10 Bogota
    (32.6, 0.3),     # 11 Kampala
]
# Display offsets (dx, dy) for pins that would collide (Gulf cluster,
# Peru/Colombia); a thin leader line joins the pin to its true spot.
PIN_OFFSET = {
    1: (-8, 8),    # Piura: clear of Bogota
    2: (22, 18),   # Doha: clear of Riyadh
    5: (-20, 18),  # Riyadh: clear of Baghdad and Doha
}


def draw_chart(cv, x0, y0, w, h, pin_regions):
    """Solid-land sea chart: pale sea, sage land, graticule, compass rose,
    numbered buoy pins (region colours) with leader lines where offset."""
    cv.fill_rect(x0, y0, x0 + w, y0 + h, SEA)
    cw = w / 64.0
    ch = h / 28.0
    # graticule
    for c in range(0, 64, 8):
        cv.vline(int(x0 + c * cw), y0, y0 + h - 1, (190, 205, 205))
    for r in range(0, 28, 4):
        cv.hline(x0, x0 + w - 1, int(y0 + r * ch), (190, 205, 205))
    # land as solid cells
    for r in range(28):
        for c in range(64):
            if MAP[r][c] == '#':
                cv.fill_rect(int(x0 + c * cw), int(y0 + r * ch),
                             int(x0 + (c + 1) * cw) + 1,
                             int(y0 + (r + 1) * ch) + 1, LAND)
    # frame
    cv.hline(x0, x0 + w - 1, y0, NAVY)
    cv.hline(x0, x0 + w - 1, y0 + h - 1, NAVY)
    cv.vline(x0, y0, y0 + h - 1, NAVY)
    cv.vline(x0 + w - 1, y0, y0 + h - 1, NAVY)
    # compass rose in the Atlantic (empty sea)
    compass_rose(cv, x0 + int(0.44 * w), y0 + int(0.47 * h), 26)
    # pins
    for i, (lon, lat) in enumerate(PIN_LONLAT):
        tx = int(x0 + (lon + 180.0) / 360.0 * w)
        ty = int(y0 + (90.0 - lat) / 180.0 * h)
        dx, dy = PIN_OFFSET.get(i, (0, 0))
        px, py = tx + dx, ty + dy
        col = REG[pin_regions[i]]
        if (dx, dy) != (0, 0):
            cv.line(tx, ty, px, py, NAVY)
            cv.circle(tx, ty, 2, NAVY)
        cv.circle(px, py, 10, WHITE)
        cv.circle(px, py, 9, col)
        n = str(i + 1)
        cv.text(n, px - (3 if len(n) == 1 else 6), py - 3, 1, WHITE)


# ------------------------------------------------------------------- data
# 11 numbered log entries, pinned on the chart. badge: OFFICIAL /
# CONFIRMED / REPORTED / CLAIM.
MAIN = [
    dict(n=1, region='EUROPE', badge='CONFIRMED', icon='ballot',
         headline="PP WINS SPAIN, VOX TO GOVERN",
         summary="CONSERVATIVES TAKE MOST SEATS; PP+VOX CLEAR 176 ON "
                 "PARTIAL COUNT. TURNOUT 79%, HIGHEST SINCE 1982. "
                 "(CNN/WSJ)"),
    dict(n=2, region='LAT. AM.', badge='CONFIRMED', icon='waves',
         headline="EL NINO FLOODS PERU-ECUADOR",
         summary="143MM RAIN IN 24H IN PIURA; 2,000 FAMILIES HIT, 400 "
                 "RESCUED. 34 DEAD IN ECUADOR SINCE LATE AUG. "
                 "(AL JAZEERA/AP)"),
    dict(n=3, region='MID. EAST', badge='CONFIRMED', icon='racecar',
         headline="ANTONELLI WINS QATAR GP",
         summary="CHAMPION'S 10TH WIN OF THE SEASON, 31.4S CLEAR OF "
                 "RUSSELL; PIASTRI 3RD. DEBRIS RUINED RUSSELL'S DAY. "
                 "(REUTERS)"),
    dict(n=4, region='E & SE ASIA', badge='CONFIRMED', icon='scales',
         headline="DUTERTE FACES ICC TRIAL",
         summary="EX-PRESIDENT'S CRIMES-AGAINST-HUMANITY TRIAL OPENS "
                 "MONDAY IN THE HAGUE; SUPPORTERS REJECT COURT. "
                 "(REUTERS/BBC)"),
    dict(n=5, region='S. ASIA', badge='CONFIRMED', icon='plane',
         headline="PAKISTAN TROOPS TO SAUDI ARABIA",
         summary="ISLAMABAD ANNOUNCES DEPLOYMENT AS HOUTHI ATTACKS RISE; "
                 "TROOPS LEFT SATURDAY FOR SAUDI SOIL. (AP)"),
    dict(n=6, region='MID. EAST', badge='OFFICIAL', icon='gavel',
         headline="7 FRENCH ISIS MEN GET LIFE",
         summary="BAGHDAD COURT GIVES LIFE TERMS FOR ISLAMIC STATE "
                 "MEMBERSHIP; TWO MORE JAILED 15 YEARS. (AP)"),
    dict(n=7, region='N. AMERICA', badge='REPORTED', icon='megaphone',
         headline="PUERTO RICO MARCHES ON PRICES",
         summary="THOUSANDS PROTEST IN SAN JUAN AS LIVING STANDARDS SLIDE; "
                 "POWER AND FOOD COSTS IN FOCUS. (CBS/AFP)"),
    dict(n=8, region='MID. EAST', badge='CONFIRMED', icon='missile',
         headline="RIYADH STOPS MORE MISSILES",
         summary="SAUDI AIR DEFENCES STOP MISSILES AFTER HOUTHIS CLAIM "
                 "HITS ON RIYADH AIRPORT AND ENERGY SITES. (REUTERS)"),
    dict(n=9, region='EUROPE', badge='REPORTED', icon='drone',
         headline="ALBANIA POLICE DRONE PROTESTERS",
         summary="POLICE USE DRONES TO DISPERSE ANTI-GOVERNMENT PROTESTS "
                 "IN TIRANA; UNREST ENTERS A NEW PHASE. (REUTERS)"),
    dict(n=10, region='LAT. AM.', badge='REPORTED', icon='prison',
         headline="COLOMBIA OPENS MEGA-PRISON",
         summary="PRESIDENT OPENS A HUGE NEW PRISON A WEEK AFTER "
                 "HEGSETH'S VISIT, IN A GANG CRACKDOWN. (AP)"),
    dict(n=11, region='SUB-SAH.', badge='REPORTED', icon='syringe',
         headline="UGANDA TRIALS EBOLA MRNA SHOT",
         summary="AFRICA'S FIRST MRNA TRIAL AGAINST BUNDIBUGYO EBOLA AIMS "
                 "AT 224 VOLUNTEERS, CHILDREN INCLUDED. (REUTERS)"),
]

# 16 more dated stories for the log (numbers 12-27).
EXTRA = [
    (12, "LOS ANGELES AFTERSHOCKS GO ON",
     "LARGEST M4.5 AFTER SATURDAY'S M5.0; NO MAJOR DAMAGE. (USGS)"),
    (13, "MSF SUSPENDS GAZA CITY CLINIC",
     "SERVICES HALT SUNDAY AFTER STAFF KILLED FRIDAY. (MSF)"),
    (14, "YEMEN FORCES HIT HOUTHI POSITIONS",
     "GOVERNMENT OFFENSIVE AS UN WARNS OF HUNGER. (AP)"),
    (15, "NETANYAHU, EISENKOT TALK UNITY",
     "PM OFFERS TO GO SECOND IN UNITY GOVERNMENT. (REUTERS)"),
    (16, "BELARUS MILITIA NEARS LITHUANIA",
     "'PEOPLE'S MILITIA' DRILLS AT THE BORDER. (AP)"),
    (17, "HUNGARY LIFTS BAN ON BROVDI",
     "UKRAINIAN COMMANDER FREE TO ENTER AGAIN. (AP)"),
    (18, "PARAGUAY MINISTER HELD, BANK PROBE",
     "EX-MINISTER ARRESTED IN UENO BANK COLLAPSE. (AP)"),
    (19, "INDIA PASSES DELIMITATION BILL",
     "MODI BACKS WOMEN'S RESERVATION IN REDRAW. (AP)"),
    (20, "ECUADOR MOVES POLLING STATIONS",
     "FIVE PROVINCES SHIFT VOTE AMID FLOODS. (AP)"),
    (21, "50+ FILIPINOS LURED TO RUSSIAN ARMY",
     "MANILA PROBES ILLEGAL RECRUITMENT. (GMA)"),
    (22, "VP SARA DUTERTE TO TESTIFY 4 DEC",
     "IN HER IMPEACHMENT TRIAL, PALACE SAYS. (GMA)"),
    (23, "REPORT: IRAN USED STARLINK IN ATTACKS",
     "ON US FORCES IN THE GULF, REPORT SAYS. (GMA)"),
    (24, "UKRAINE EYES KERCH BRIDGE",
     "KYIV 'PREPARING TO DISMANTLE' CRIMEA LINK. (CLAIM)"),
    (25, "TAIWAN SEEKS DIALOGUE, NO STRINGS",
     "AFTER LOCAL VOTE, TAIPEI URGES BEIJING TO TALK. (AP)"),
    (26, "SAUDI RED WARNING FOR KHAYBAR",
     "HEAVY RAIN ALERT AS STORMS HIT TABUK. (NCM)"),
    (27, "US COURT WEIGHS ASSAULT-WEAPONS BAN",
     "SUPREME COURT REVISITS BAN AFTER SANDY HOOK. (AP)"),
]

KEY_NUMBERS = [
    ("186", "PP+VOX SEATS (PARTIAL)"),
    ("79%", "SPAIN TURNOUT, SINCE 1982"),
    ("143MM", "RAIN IN 24H, PIURA"),
    ("34", "DEAD IN ECUADOR FLOODS"),
    ("31.4S", "ANTONELLI WIN MARGIN"),
    ("7", "FRENCH ISIS MEN JAILED"),
]

REGION_COUNTS = [
    ("EUROPE", 5), ("N. AMERICA", 3), ("MID. EAST", 8), ("LAT. AM.", 4),
    ("E & SE ASIA", 4), ("S. ASIA", 2), ("SUB-SAH.", 1),
]

TIMELINE = [
    ("08:00", "SPAIN POLLS OPEN, 38M ELIGIBLE"),
    ("10:00", "PAKISTAN ANNOUNCES SAUDI DEPLOYMENT"),
    ("14:00", "IRAQ JAILS 7 FRENCH ISIS MEMBERS"),
    ("17:30", "ANTONELLI WINS QATAR"),
    ("19:00", "SPAIN POLLS CLOSE, TURNOUT 79%"),
    ("21:00", "PP+VOX: 176 SEATS"),
]


# ------------------------------------------------------------------ layout
def draw_masthead(cv):
    compass_rose(cv, 56, 50, 28)
    cv.text_centre("THE SUNDAY CHART", 512, 8, 4, NAVY)
    cv.text_centre("SUNDAY, 29 NOVEMBER 2026", 512, 40, 2, NAVY)
    cv.text_centre("SPAIN SWINGS RIGHT | EL NINO FLOODS PERU-ECUADOR | "
                   "ANTONELLI WINS QATAR GP", 512, 62, 1, VERMILION)
    cv.text_centre("27 DATED STORIES | 7 REGIONS | ALL FROM SUNDAY "
                   "29 NOVEMBER 2026", 512, 78, 1, GREY)
    cv.text("LOG No. 29", 948, 40, 1, NAVY)
    cv.hline(0, W - 1, 94, NAVY)
    cv.hline(0, W - 1, 95, NAVY)
    cv.hline(0, W - 1, 97, BRASS)


def draw_logbook(cv):
    cv.text("THE LOGBOOK - SIX NUMBERS THAT MATTER", 16, 106, 1, NAVY)
    for i, (num, label) in enumerate(KEY_NUMBERS):
        x0 = 16 + i * 166
        cv.fill_rect(x0, 118, x0 + 162, 150, PANEL)
        cv.hline(x0, x0 + 161, 118, LINE)
        cv.hline(x0, x0 + 161, 149, LINE)
        cv.vline(x0, 118, 149, LINE)
        cv.vline(x0 + 161, 118, 149, LINE)
        cv.text_centre(num, x0 + 81, 122, 2, NAVY)
        cv.text_centre(label, x0 + 81, 138, 1, INK)


def draw_region_bar(cv):
    cv.text("BY REGION:", 16, 158, 1, INK)
    x = 96
    for name, count in REGION_COUNTS:
        col = REG[name]
        cv.fill_rect(x, 158, x + 8, 166, col)
        cv.text("%s %d" % (name, count), x + 12, 158, 1, INK)
        x += text_w("%s %d" % (name, count), 1) + 30


def draw_tide(cv):
    # Six events on one axis. Markers sit on an even grid so every event
    # gets the same width; each label is wrapped to fit its own slot
    # with a margin, so neighbours can never touch or read as one line.
    axis_y = 194
    first_x = 203
    slot = 146
    time_y = 180
    label_y = 201
    margin = 13  # px of clear space kept at each side of a label
    heading = "TIDE TABLE - THE DAY IN UTC"
    cv.text(heading, 16, 172, 1, NAVY)
    note = "(TIMES APPROX.)"
    cv.text(note, 1008 - text_w(note, 1), 172, 1, GREY)
    cv.hline(16, 1007, axis_y, LINE)
    cv.hline(16, 1007, axis_y + 1, LINE)
    # Scale-1 glyphs are 6 px wide, so the char budget follows the slot.
    budget = (slot - 2 * margin) // 6
    for k, (when, what) in enumerate(TIMELINE):
        cx = first_x + k * slot
        cv.text_centre(when, cx, time_y, 1, NAVY)
        cv.circle(cx, axis_y, 4, NAVY)
        for j, ln in enumerate(wrap_words(what, budget)[:2]):
            cv.text_centre(ln, cx, label_y + j * 8, 1, GREY)


def badge_colour(p):
    if p['badge'] == 'CLAIM':
        return VERMILION
    if p['badge'] == 'OFFICIAL':
        return SEAGREEN
    if p['badge'] == 'REPORTED':
        return NAVY2
    return REG[p['region']]


def draw_log(cv):
    cv.text("SHIP'S LOG - THE DAY'S STORIES", 16, 508, 1, NAVY)
    cv.text("NUMBERS MATCH THE CHART PINS",
            1008 - text_w("NUMBERS MATCH THE CHART PINS", 1), 508, 1, GREY)
    for i, p in enumerate(MAIN):
        col = i % 2
        row = i // 2
        x = 16 + col * 504
        y = 524 + row * 38
        w = 488
        colr = REG[p['region']]
        cv.fill_rect(x, y + 2, x + 34, y + 32, tint(colr))
        icon(cv, p['icon'], x, y + 2)
        cv.circle(x + 42, y + 10, 9, colr)
        cv.circle(x + 42, y + 10, 7, WHITE)
        n = str(p['n'])
        cv.text(n, x + 42 - (3 if len(n) == 1 else 6), y + 7, 1, INK)
        cv.text(p['headline'], x + 56, y + 3, 2, INK)
        bw = 64
        cv.fill_rect(x + w - bw, y + 2, x + w, y + 13, badge_colour(p))
        cv.text_centre(p['badge'], x + w - bw // 2, y + 4, 1, WHITE)
        sl = wrap_words(p['summary'], 70)
        for j, ln in enumerate(sl[:2]):
            cv.text(ln, x + 56, y + 20 + j * 9, 1, (60, 60, 60))
        cv.hline(x, x + w - 1, y + 37, LINE)


def draw_extras(cv):
    cv.text("MORE FROM THE LOG - 16 MORE DATED STORIES", 16, 760, 1, NAVY)
    for i, (n, head, det) in enumerate(EXTRA):
        col = i // 8
        row = i % 8
        x = 16 + col * 504
        y = 778 + row * 16
        cv.text("%d %s" % (n, head), x, y, 1, INK)
        cv.text(det, x + 12, y + 8, 1, GREY)


def draw_bottom(cv):
    cv.fill_rect(16, 912, 500, 972, PANEL)
    cv.hline(16, 499, 912, LINE)
    cv.hline(16, 499, 971, LINE)
    cv.vline(16, 912, 971, LINE)
    cv.vline(499, 912, 971, LINE)
    cv.text("CHART LEGEND - HOW SURE", 26, 918, 1, NAVY)
    cv.text("OFFICIAL = AUTHORITY RECORD | CONFIRMED = 2+ WIRES",
            26, 930, 1, INK)
    cv.text("REPORTED = 1 OUTLET | CLAIM = UNVERIFIED SIDE",
            26, 942, 1, INK)
    cv.text("BADGES ON EACH LOG ENTRY SHOW THE STRONGEST SOURCE.",
            26, 954, 1, GREY)
    cv.fill_rect(512, 912, 1008, 972, PANEL)
    cv.hline(512, 1007, 912, VERMILION)
    cv.hline(512, 1007, 913, VERMILION)
    cv.hline(512, 1007, 971, VERMILION)
    cv.vline(512, 912, 971, VERMILION)
    cv.vline(1007, 912, 971, VERMILION)
    cv.text("DATE CHECK", 522, 918, 1, VERMILION)
    cv.text("LEFT OUT ON PURPOSE: LA M5.0 QUAKE (28 NOV), TAIWAN VOTE",
            522, 928, 1, INK)
    cv.text("RESULTS (28 NOV), RAF LAKENHEATH DRONES (13 NOV, REPORTED",
            522, 939, 1, INK)
    cv.text("28 NOV), CLOUD ONE HACK (27 NOV), BLACK SEA CEASEFIRE",
            522, 950, 1, INK)
    cv.text("(27 NOV), PERU HELICOPTER CRASH (27 NOV). ONLY 29 NOV "
            "COUNTS.", 522, 961, 1, GREY)
    cv.text_centre("EVERY STORY HAPPENED OR WAS FIRST REPORTED SUNDAY "
                   "29 NOVEMBER 2026. NO SPECULATION SHOWN AS FACT.",
                   512, 980, 1, INK)
    cv.text_centre("SOURCES: REUTERS, AP, CNN, WSJ, BBC, AL JAZEERA, AFP, "
                   "CBS, MSF, GMA, NCM, USGS, F1", 512, 994, 1, GREY)
    cv.text_centre("ORIGINAL VECTOR ART | DRAWN BY CODE, NO PHOTOS",
                   512, 1008, 1, GREY)


def main():
    cv = Canvas(W, H)
    cv.fill_rect(0, 0, W, H, PAPER)
    draw_masthead(cv)
    draw_logbook(cv)
    draw_region_bar(cv)
    draw_tide(cv)
    cv.text("THE CHART - WHERE IT HAPPENED (PINS MATCH THE SHIP'S LOG)",
            16, 222, 1, NAVY)
    draw_chart(cv, 16, 230, 992, 270, [p['region'] for p in MAIN])
    draw_log(cv)
    draw_extras(cv)
    draw_bottom(cv)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    n = write_png(cv, path)
    print("wrote %s (%d bytes)" % (path, n))


if __name__ == "__main__":
    main()
