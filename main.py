# Entry for make.fun "Proud Cat, Obvious Crime Scene: Wordless
# Picture Contest". One original square picture, standard library
# only, no words anywhere: a smug cat sitting tall beside an
# overturned flowerpot, soil and one daisy across the floor, a
# single paw print trail leading away. Writes /output/entry.png.
# Locally: MAKEFUN_OUTPUT_DIR=out python3 main.py
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)
seed = 424242


def rnd():
    global seed
    seed = (seed * 1103515245 + 12345) % (2 ** 31)
    return seed / 2 ** 31


def span(y, x0, x1, c):
    y = int(y)
    x0 = max(0, int(x0))
    x1 = min(W - 1, int(x1))
    if x1 < x0 or not (0 <= y < H):
        return
    i = (y * W + x0) * 3
    px[i:i + (x1 - x0 + 1) * 3] = bytes(c) * (x1 - x0 + 1)


def rect(x0, y0, x1, y1, c):
    for y in range(int(y0), int(y1) + 1):
        span(y, x0, x1, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) <= 1:
            dx = rx * math.sqrt(1 - t * t)
            span(y, cx - dx, cx + dx, c)


def tri(ax, ay, bx, by, cx, cy, c):
    for y in range(int(min(ay, by, cy)), int(max(ay, by, cy)) + 1):
        xs = []
        for (x1, y1, x2, y2) in ((ax, ay, bx, by), (bx, by, cx, cy), (cx, cy, ax, ay)):
            if y1 != y2 and min(y1, y2) <= y <= max(y1, y2):
                xs.append(x1 + (x2 - x1) * (y - y1) / (y2 - y1))
        if len(xs) >= 2:
            span(y, min(xs), max(xs), c)


# Sunlit room: pale wall, window light, floorboards, round rug.
rect(0, 0, W - 1, 660, (240, 232, 214))
rect(0, 660, W - 1, H - 1, (186, 142, 96))
for i in range(9):
    rect(0, 696 + i * 38, W - 1, 699 + i * 38, (166, 124, 80))
rect(90, 90, 400, 430, (196, 220, 228))              # window
rect(90, 90, 400, 112, (150, 116, 84))
rect(90, 408, 400, 430, (150, 116, 84))
rect(90, 90, 112, 430, (150, 116, 84))
rect(378, 90, 400, 430, (150, 116, 84))
rect(234, 90, 256, 430, (150, 116, 84))
ellipse(320, 170, 42, 42, (250, 214, 110))
ellipse(160, 300, 56, 26, (255, 255, 255))
ellipse(330, 330, 48, 22, (255, 255, 255))
# The empty windowsill where the pot used to live.
rect(70, 430, 430, 458, (164, 128, 92))
ellipse(250, 424, 60, 12, (120, 92, 64))             # soil ring left behind
ellipse(512, 892, 452, 112, (104, 140, 150))
ellipse(512, 892, 404, 94, (124, 160, 168))

# Soil spill: a dark fan across the rug.
for _ in range(90):
    a = rnd() * math.pi
    r = 40 + rnd() * 300
    x = 330 + r * math.cos(a) * 1.25
    y = 838 + r * math.sin(a) * 0.42
    ellipse(x, y, 12 + rnd() * 30, 6 + rnd() * 12,
            (96, 70, 50) if rnd() > 0.35 else (76, 54, 38))
# Scattered leaves.
for _ in range(26):
    x, y = 180 + rnd() * 560, 760 + rnd() * 200
    tri(x, y, x + 34, y - 10, x + 12, y + 16, (92, 150, 84))

# The overturned terracotta pot, on its side, rim toward viewer.
for i in range(46):
    t = i / 45
    ellipse(300 - 120 * t, 800 - 30 * t, 92 - 34 * t, 96 - 30 * t,
            (196, 104, 66) if i % 2 else (184, 94, 58))
ellipse(300, 800, 92, 96, (214, 122, 78))
ellipse(300, 800, 68, 72, (70, 50, 38))              # dark mouth, soil inside
ellipse(286, 776, 40, 34, (96, 70, 50))
# A shard broken off beside it.
tri(452, 880, 540, 906, 478, 934, (196, 104, 66))
tri(452, 880, 478, 934, 430, 918, (184, 94, 58))
# The daisy, face down in the soil, one petal bent.
for i in range(8):
    a = i / 8 * 2 * math.pi
    ellipse(520 + 44 * math.cos(a), 842 + 20 * math.sin(a), 30, 13,
            (252, 250, 244))
ellipse(520, 842, 26, 18, (244, 190, 76))
for i in range(30):
    t = i / 29
    ellipse(520 + 90 * t, 842 + 34 * math.sin(t * 3), 12, 8, (92, 150, 84))

# Paw prints in soil, leading from the pot to the cat. Case closed.
for i in range(6):
    x = 430 + i * 52
    y = 918 - i * 16 + (18 if i % 2 else -6)
    ellipse(x, y, 17, 13, (96, 70, 50))
    for toe in (-16, -6, 6, 16):
        ellipse(x + toe, y - 18, 6, 8, (96, 70, 50))

# The cat: grey tabby, sitting tall, chest out, tail curled neat.
GREY = (128, 132, 140)
GREY_D = (96, 100, 110)
CREAM = (238, 236, 230)
ellipse(720, 822, 158, 138, GREY)                    # haunches
ellipse(720, 676, 116, 164, GREY)                    # upright chest
ellipse(720, 714, 72, 112, CREAM)                    # cream bib
rect(662, 772, 702, 928, GREY)                       # front legs, together
rect(738, 772, 778, 928, GREY)
ellipse(682, 934, 42, 22, CREAM)                     # paws, one soil-stained
ellipse(758, 934, 42, 22, CREAM)
ellipse(682, 934, 30, 15, (96, 70, 50))
for toe in (-14, 0, 14):
    rect(680 + toe, 920, 684 + toe, 942, GREY_D)
    rect(756 + toe, 920, 760 + toe, 942, GREY_D)
# Tail wrapped around the front, tip flicking.
for i in range(34):
    t = i / 33
    a = math.pi * (0.15 + 0.85 * t)
    ellipse(720 + 196 * math.cos(a), 884 + 62 * math.sin(a), 30, 24, GREY)
    if i % 6 == 3:
        ellipse(720 + 196 * math.cos(a), 884 + 62 * math.sin(a), 16, 20, GREY_D)
# Tabby stripes on the back.
for i in range(5):
    for j in range(40):
        span(560 + i * 52 + j // 4, 806 + j, 812 + j, GREY_D)
# Head high, ears up, eyes half closed in serene denial.
tri(624, 452, 652, 318, 700, 420, GREY)
tri(816, 452, 788, 318, 740, 420, GREY)
tri(640, 430, 656, 356, 686, 414, (232, 160, 168))
tri(800, 430, 784, 356, 754, 414, (232, 160, 168))
ellipse(720, 452, 118, 106, GREY)
ellipse(720, 512, 62, 46, CREAM)                     # muzzle
for i in range(4):                                   # forehead stripes
    rect(688 + i * 20, 356, 696 + i * 20, 396, GREY_D)
for ex in (672, 768):                                # smug half-closed eyes
    ellipse(ex, 448, 24, 15, (150, 190, 110))
    ellipse(ex, 448, 6, 13, (40, 36, 34))
    rect(ex - 26, 428, ex + 26, 442, GREY)           # heavy lids
tri(704, 492, 736, 492, 720, 510, (216, 120, 130))   # nose
for i in range(30):                                  # tiny satisfied smile
    span(522 + int(7 * math.sin(i / 29 * math.pi)), 705 + i, 707 + i, GREY_D)
for side in (-1, 1):                                 # whiskers, immaculate
    for k in range(3):
        for i in range(70):
            span(500 + k * 14 + i // 6 * (k - 1),
                 720 + side * (56 + i), 722 + side * (56 + i), (250, 250, 248))
# One speck of soil on the cheek. The only flaw in the story.
ellipse(640, 500, 10, 8, (96, 70, 50))
# A single green leaf stuck to the chest, like a medal.
tri(700, 640, 748, 612, 742, 664, (92, 150, 84))
for i in range(20):
    span(656 - i, 706 + i * 2, 710 + i * 2, (70, 120, 64))

out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))


def chunk(tag, data):
    return (struct.pack('>I', len(data)) + tag + data
            + struct.pack('>I', zlib.crc32(tag + data) & 0xFFFFFFFF))


png = (b'\x89PNG\r\n\x1a\n'
       + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(raw, 9))
       + chunk(b'IEND', b''))
with open(os.path.join(out_dir, 'entry.png'), 'wb') as f:
    f.write(png)
print(f'wrote {W}x{H} PNG, {len(png)} bytes')
