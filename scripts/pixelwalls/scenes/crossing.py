"""A seaside train crossing at dusk."""
import math

from pixlib import H, INK, PAPER, W, Scene, threshold

HZ = 362          # horizon
WALL = HZ + 42    # top of the sea wall
RAIL = HZ + 60    # rail level
GROUND = RAIL + 4

s = Scene(7)
d, rnd = s.d, s.rnd
put, bands, glow, disc, wire, streak, cumulus = s.put, s.bands, s.glow, s.disc, s.wire, s.streak, s.cumulus


def hill(x0, x1, height, colour, seed):
    s.hill(x0, x1, HZ, height, colour, seed)


# ---------- sky ----------
SKY = [
    (0, "#281D69"), (46, "#33258A"), (92, "#4632A8"), (136, "#5B43C6"), (176, "#765CDD"),
    (212, "#957AE9"), (244, "#B595EE"), (272, "#D7A3EA"), (296, "#F3A9D6"), (316, "#FFB1BA"),
    (334, "#FFC0A0"), (350, "#FFD494"), (HZ, "#FFE3A0"),
]
bands(0, HZ, SKY, soft=0.62)

for _ in range(70):
    x, y = rnd.randrange(W), int(rnd.random() ** 1.6 * 230)
    put(x, y, rnd.choice(["#8E7BE0", "#B7A6EF", "#B7A6EF", PAPER]))
for x, y in [(26, 34), (118, 18), (196, 62), (72, 118), (214, 150), (150, 96), (20, 176)]:
    for dx, dy in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]:
        put(x + dx, y + dy, PAPER)
    for dx, dy in [(2, 0), (-2, 0), (0, 2), (0, -2)]:
        put(x + dx, y + dy, "#B7A6EF")

s.crescent(52, 70, 12, "#FFF6D6")

SUN = (176, HZ + 3, 35)
glow(SUN[0], SUN[1], 78, "#FFE7A8", 0.75)
glow(SUN[0], SUN[1], 48, "#FFF3C4", 0.9)
for y in range(SUN[1] - SUN[2], HZ):
    half = math.sqrt(max(0, SUN[2] ** 2 - (y - SUN[1]) ** 2))
    rel = (y - (SUN[1] - SUN[2])) / (2 * SUN[2])
    colour = "#FFF8D0" if rel < 0.16 else "#FFE88F" if rel < 0.34 else "#FFCB6B"
    for x in range(round(SUN[0] - half), round(SUN[0] + half) + 1):
        put(x, y, colour)


cumulus(
    [(-6, 322, 20), (14, 308, 20), (40, 318, 17), (58, 328, 12), (30, 294, 14), (74, 333, 8), (2, 298, 13),
     (50, 306, 10), (22, 326, 14), (66, 322, 8)],
    340, "#8F70DB", "#B98FE4", "#FFB3B8", 13
)
cumulus([(226, 268, 11), (240, 260, 15), (212, 274, 7), (232, 256, 9)], 280, "#8468DC", "#A586EA", "#F6B0D8", 8)
streak(96, 304, 70, "#8D6FDD", "#FF9DB0")
streak(18, 262, 54, "#9C82EA", "#F0A6DA")
streak(150, 234, 46, "#8468DC", "#C9A0EE")
streak(134, HZ - 14, 84, "#C26BB0", "#FF8F8F")
streak(60, 346, 46, "#E08BB8", "#FFB08A")

for x, y in [(104, 282), (114, 276), (124, 284), (92, 268), (136, 272)]:
    for dx, dy in [(-2, -1), (-1, 0), (0, 1), (1, 0), (2, -1)]:
        put(x + dx, y + dy, "#3A2C63")

# ---------- headlands and sea ----------
hill(-30, 96, 24, "#6C4FB5", 3)
hill(-40, 44, 15, "#553C9C", 5)
d.rectangle([40, HZ - 31, 41, HZ - 22], fill="#553C9C")
put(40, HZ - 32, "#FFF3B0")
put(41, HZ - 32, "#FFF3B0")
for x, y in [(12, HZ - 3), (20, HZ - 5), (27, HZ - 2), (58, HZ - 4), (66, HZ - 2), (74, HZ - 3), (51, HZ - 7)]:
    put(x, y, "#FFE08A")
hill(214, 262, 10, "#6C4FB5", 9)

bands(HZ, WALL, [(HZ, "#7A62CE"), (HZ + 12, "#5F4AB8"), (HZ + 26, "#4B3AA0"), (WALL, "#3F3090")], soft=0.5)
for x in range(W):
    put(x, HZ, "#FFC79A")
for y in range(HZ + 1, WALL):
    spread = 10 + (y - HZ) * 0.55
    for _ in range(3):
        cx = SUN[0] + rnd.gauss(0, spread / 2.2)
        length = rnd.randint(2, 8)
        colour = rnd.choice(["#FFE88F", "#FFCB6B", "#FFB08A", "#FF93A6"]) if (y - HZ) % 2 else "#FFF3C4"
        for x in range(int(cx - length / 2), int(cx + length / 2)):
            put(x, y, colour)
for _ in range(46):
    x, y = rnd.randrange(W), rnd.randrange(HZ + 3, WALL)
    for i in range(rnd.randint(2, 5)):
        put(x + i, y, "#8C76DC")

# ---------- sea wall and the coast road behind the track ----------
d.rectangle([0, WALL, W, WALL + 4], fill="#8A74C8")
d.line([0, WALL, W, WALL], fill="#FFB8A8")
for x in range(0, W, 12):
    d.line([x, WALL + 1, x, WALL + 4], fill="#6C58AE")
d.rectangle([0, WALL + 5, W, RAIL], fill="#463874")

# catenary masts and wires
for x in (36, 168):
    d.rectangle([x, HZ + 12, x + 1, RAIL], fill=INK)
    d.line([x - 9, HZ + 15, x + 1, HZ + 15], fill=INK)
    d.line([x - 9, HZ + 15, x - 9, HZ + 17], fill=INK)
for a, b in [(-96, 36), (36, 168), (168, 300)]:
    wire(a - 9, HZ + 14, b - 9, HZ + 14, 4)
d.line([0, HZ + 19, W, HZ + 19], fill=INK)

# ---------- train ----------
TOP, BOT, FRONT = RAIL - 29, RAIL - 4, 130
d.rectangle([14, TOP - 5, 40, TOP - 2], fill="#3A2C63", outline=INK)
d.rectangle([78, TOP - 5, 104, TOP - 2], fill="#3A2C63", outline=INK)
for a, b in [((52, TOP - 2), (59, TOP - 10)), ((59, TOP - 10), (66, TOP - 2)), ((54, TOP - 10), (64, TOP - 10))]:
    d.line([a, b], fill=INK)
body = [(-4, TOP), (FRONT - 4, TOP), (FRONT, TOP + 4), (FRONT, BOT), (-4, BOT)]
d.polygon(body, fill="#FFEBD3")
d.rectangle([-4, TOP + 17, FRONT - 1, BOT - 1], fill="#35AFA2")
d.rectangle([-4, BOT - 3, FRONT - 1, BOT - 1], fill="#268880")
d.line([-4, TOP + 16, FRONT, TOP + 16], fill="#FF8A6B")
d.line([-4, TOP + 1, FRONT - 4, TOP + 1], fill=PAPER)
d.polygon(body, outline=INK)


def window(x0, x1, y0, y1, rider=False):
    d.rectangle([x0, y0, x1, y1], fill="#FFE9A6", outline=INK)
    d.line([x0 + 1, y1 - 2, x1 - 1, y1 - 2], fill="#FFD27A")
    d.line([x0 + 1, y1 - 1, x1 - 1, y1 - 1], fill="#FFD27A")
    if rider:
        hx = x0 + 2 + rnd.randrange(max(1, x1 - x0 - 4))
        d.rectangle([hx, y1 - 4, hx + 1, y1 - 3], fill="#4A3A78")
        d.rectangle([hx - 1, y1 - 2, hx + 2, y1 - 1], fill="#4A3A78")


x = FRONT - 22
d.rectangle([FRONT - 9, TOP + 4, FRONT - 3, TOP + 13], fill="#7A62CE", outline=INK)
d.line([FRONT - 8, TOP + 5, FRONT - 6, TOP + 5], fill="#C9B8F5")
d.rectangle([FRONT - 17, TOP + 3, FRONT - 12, BOT - 2], outline=INK)
d.rectangle([FRONT - 16, TOP + 5, FRONT - 13, TOP + 12], fill="#FFE9A6")
d.rectangle([FRONT - 10, TOP + 1, FRONT - 5, TOP + 2], fill="#FF9E5E")
unit = 0
while x > -12:
    if unit % 4 == 3:
        d.rectangle([x - 11, TOP + 3, x, BOT - 2], outline=INK)
        d.line([x - 6, TOP + 3, x - 6, BOT - 2], fill=INK)
        d.rectangle([x - 10, TOP + 5, x - 7, TOP + 13], fill="#FFE9A6")
        d.rectangle([x - 5, TOP + 5, x - 1, TOP + 13], fill="#FFE9A6")
        x -= 14
    else:
        window(x - 9, x, TOP + 4, TOP + 13, rider=rnd.random() < 0.6)
        x -= 12
    unit += 1
d.rectangle([FRONT - 2, BOT - 7, FRONT - 1, BOT - 6], fill="#FFF8D0")
d.rectangle([FRONT - 2, BOT - 4, FRONT - 1, BOT - 4], fill="#FF5A6E")
for x0 in (6, 22, 86, 104):
    d.rectangle([x0, BOT + 1, x0 + 5, RAIL - 1], fill=INK)
d.rectangle([40, BOT + 1, 70, BOT + 2], fill="#2F2358")
d.rectangle([-4, BOT + 1, 0, BOT + 2], fill="#2F2358")
d.rectangle([112, BOT + 1, FRONT - 3, BOT + 2], fill="#2F2358")
glow(FRONT + 6, BOT - 6, 12, "#FFF3C4", 0.8, squash=0.5, only=lambda x, y: x > FRONT)

# ---------- track bed, ground and road ----------
d.rectangle([0, RAIL, W, GROUND], fill="#2B2150")
d.line([0, RAIL, W, RAIL], fill="#C9A9E8")
d.line([0, RAIL + 3, W, RAIL + 3], fill="#9A80D0")
for x in range(2, W, 6):
    d.line([x, RAIL + 1, x + 2, RAIL + 1], fill="#4A3A78")
bands(GROUND + 1, H, [(GROUND + 1, "#3B2D6B"), (GROUND + 40, "#33265F"), (H - 30, "#2A1F52"), (H, "#241B49")], soft=0.5)
for _ in range(150):
    x, y = rnd.randrange(W), rnd.randrange(GROUND + 3, H)
    c = rnd.choice(["#4C3C86", "#4C3C86", "#221942"])
    put(x, y, c)
    put(x + 1, y - 1, c)

ROAD_TOP, ROAD_BOT = (102, 138), (44, 196)


def road_edges(y):
    t = (y - GROUND) / (H - GROUND)
    return ROAD_TOP[0] + (ROAD_BOT[0] - ROAD_TOP[0]) * t, ROAD_TOP[1] + (ROAD_BOT[1] - ROAD_TOP[1]) * t


def on_road(x, y):
    if y < GROUND:
        return False
    a, b = road_edges(y)
    return a <= x <= b


ROAD = [(RAIL, "#7B64A8"), (GROUND + 14, "#63508F"), (GROUND + 44, "#4E3F7A"), (H - 24, "#40336A"), (H, "#382C60")]
for y in range(RAIL, H):
    a, b = (ROAD_TOP if y <= GROUND else road_edges(y))
    i = max(k for k, (sy, _) in enumerate(ROAD) if sy <= y)
    ca = ROAD[i][1]
    cb, f = ca, 0
    if i < len(ROAD) - 1:
        cb = ROAD[i + 1][1]
        f = (y - ROAD[i][0]) / (ROAD[i + 1][0] - ROAD[i][0])
        f = min(1, max(0, (f - 0.25) / 0.5))
    for x in range(round(a), round(b) + 1):
        put(x, y, cb if f > threshold(x, y) else ca)
    if y > GROUND:
        width = b - a
        put(round(a + width * 0.07), y, "#D9CEF7")
        put(round(b - width * 0.07), y, "#D9CEF7")
        if (y - GROUND) % 14 < 8 and y > GROUND + 22:
            put(round((a + b) / 2), y, "#D9CEF7")
for y in range(GROUND + 14, GROUND + 17):
    a, b = road_edges(y)
    for x in range(round(a + (b - a) * 0.07), round((a + b) / 2)):
        put(x, y, "#D9CEF7")
d.line([ROAD_TOP[0], RAIL, ROAD_TOP[1], RAIL], fill="#E3C9F0")
d.line([ROAD_TOP[0], RAIL + 3, ROAD_TOP[1], RAIL + 3], fill="#B79CDD")
# ---------- crossing signals and gates ----------
def signal(x0, lit_left, gate_to):
    base = GROUND + 2
    for y in range(base - 20, base + 1):
        c = "#FFD23F" if ((base - y) // 3) % 2 == 0 else INK
        d.line([x0 - 1, y, x0 + 1, y], fill=c)
    d.rectangle([x0 - 1, base - 37, x0 + 1, base - 21], fill=INK)
    d.rectangle([x0 - 3, base, x0 + 3, base + 1], fill=INK)
    step = 1 if gate_to > x0 else -1
    for i, x in enumerate(range(x0 + 2 * step, gate_to, step)):
        c = "#FFD23F" if (i // 4) % 2 == 0 else INK
        put(x, base - 12, c)
        put(x, base - 11, c)
    d.rectangle([x0 - 2, base - 14, x0 + 2, base - 9], fill=INK)
    d.line([x0 - 7, base - 40, x0 + 7, base - 32], fill=INK, width=3)
    d.line([x0 - 7, base - 32, x0 + 7, base - 40], fill=INK, width=3)
    d.line([x0 - 6, base - 39, x0 + 6, base - 33], fill="#FFD23F")
    d.line([x0 - 6, base - 33, x0 + 6, base - 39], fill="#FFD23F")
    d.rectangle([x0 - 8, base - 29, x0 + 8, base - 23], fill=INK)
    for side, cx in ((True, x0 - 5), (False, x0 + 5)):
        on = side == lit_left
        d.rectangle([cx - 1, base - 28, cx + 1, base - 24], fill="#FF4D6D" if on else "#7A2647")
        d.rectangle([cx - 2, base - 27, cx + 2, base - 25], fill="#FF4D6D" if on else "#7A2647")
        if on:
            put(cx, base - 27, "#FFD0D8")
            glow(cx, base - 26, 9, "#FF8FA3", 0.55, only=lambda x, y, cx=cx, b=base: abs(x - cx) > 2 or abs(y - (b - 26)) > 2)


signal(96, True, 120)
signal(144, False, 122)

# ---------- house and vending machine ----------
d.rectangle([0, 446, 56, 492], fill="#2C2156")
for y in range(450, 492, 5):
    d.line([0, y, 56, y], fill="#342862")
roof = [(-6, 448), (20, 430), (60, 448), (60, 451), (-6, 451)]
d.polygon(roof, fill=INK)
d.line([21, 431, 59, 448], fill="#FF9E7A")
for x0 in range(26, 58, 6):
    y0 = 431 + round((x0 - 20) * 18 / 40)
    d.line([x0, y0 + 2, x0 - 5, y0 + 2 + 6], fill="#3A2C63")
d.rectangle([6, 458, 17, 468], fill="#FFE08A", outline=INK)
d.line([11, 458, 11, 468], fill=INK)
d.line([6, 463, 17, 463], fill=INK)
d.rectangle([7, 464, 10, 467], fill="#FFC978")
d.rectangle([0, 488, 62, 492], fill="#40336A")
d.line([0, 488, 62, 488], fill="#5A4A8C")

VX, VY = 30, 452
glow(VX + 11, VY + 42, 30, "#5E4E96", 0.9, squash=0.45, only=lambda x, y: y > VY + 34)
glow(VX + 11, VY + 42, 16, "#8672BE", 0.9, squash=0.45, only=lambda x, y: y > VY + 36)
d.rectangle([VX, VY, VX + 21, VY + 40], fill=PAPER, outline=INK)
d.rectangle([VX + 1, VY + 1, VX + 20, VY + 5], fill="#FF8FB8")
d.line([VX + 5, VY + 3, VX + 16, VY + 3], fill=PAPER)
d.rectangle([VX + 2, VY + 7, VX + 19, VY + 24], fill="#FFF3C4", outline=INK)
cans = ["#FF6B8B", "#35AFA2", "#FFD23F", "#6B4FD8", "#FF9E5E", "#8FB8FF"]
for row in range(3):
    y0 = VY + 9 + row * 5
    for i in range(5):
        x0 = VX + 4 + i * 3
        c = cans[(i + row * 2) % len(cans)]
        d.rectangle([x0, y0, x0 + 1, y0 + 2], fill=c)
    d.line([VX + 3, y0 + 3, VX + 18, y0 + 3], fill="#E0C98A")
for i in range(5):
    put(VX + 4 + i * 3, VY + 26, "#6B4FD8")
    put(VX + 5 + i * 3, VY + 26, "#FF6B8B")
d.rectangle([VX + 1, VY + 28, VX + 20, VY + 39], fill="#E9E2FF")
d.rectangle([VX + 16, VY + 29, VX + 17, VY + 31], fill=INK)
d.rectangle([VX + 3, VY + 33, VX + 14, VY + 37], fill=INK)
d.line([VX + 4, VY + 34, VX + 13, VY + 34], fill="#4A3A78")
d.line([VX + 22, VY + 2, VX + 22, VY + 40], fill="#1D1540")

# ---------- cat watching the train ----------
CAT = [
    "..#.....#.....",
    "..##...##.....",
    "..#######.....",
    "..#######.....",
    "..#######.....",
    "...#####......",
    "..#######.....",
    ".#########....",
    ".#########..#.",
    ".#########...#",
    ".#########...#",
    ".##########.##",
    ".############.",
]
cx0, cy0 = 66, 482
for j, row in enumerate(CAT):
    for i, ch in enumerate(row):
        if ch == "#":
            put(cx0 + i, cy0 + j, INK)
for x, y in [(cx0 + 8, cy0 + 2), (cx0 + 8, cy0 + 3), (cx0 + 9, cy0 + 7), (cx0 + 9, cy0 + 8), (cx0 + 9, cy0 + 9)]:
    put(x, y, "#FF9E7A")

# ---------- utility pole, mirror and wires ----------
PX = 212
d.rectangle([PX, 300, PX + 3, H], fill=INK)
for y in range(300, GROUND + 10):
    put(PX, y, "#FF9E7A" if y < RAIL - 30 else "#B0708F")
d.rectangle([PX - 14, 308, PX + 17, 309], fill=INK)
d.rectangle([PX - 10, 322, PX + 13, 323], fill=INK)
for x in (PX - 13, PX - 6, PX + 8, PX + 15):
    d.rectangle([x, 305, x + 1, 307], fill=INK)
for x in (PX - 9, PX + 11):
    d.rectangle([x, 319, x + 1, 321], fill=INK)
d.rectangle([PX + 5, 332, PX + 14, 349], fill="#3A2C63", outline=INK)
d.line([PX + 6, 337, PX + 13, 337], fill=INK)
d.line([PX + 6, 344, PX + 13, 344], fill=INK)
d.line([PX + 4, 340, PX + 5, 340], fill=INK)
wire(PX - 13, 305, -4, 246, 16)
wire(PX - 6, 305, -4, 256, 17)
wire(PX - 9, 319, -4, 276, 15)
wire(PX + 15, 305, W + 4, 296, 3)
wire(PX + 11, 319, W + 4, 312, 3)
wire(PX + 10, 349, PX + 2, 322, -3)
# street lamp
d.line([PX - 16, 366, PX, 366], fill=INK)
d.line([PX - 16, 366, PX - 16, 367], fill=INK)
d.rectangle([PX - 20, 367, PX - 13, 368], fill=INK)
d.line([PX - 19, 369, PX - 14, 369], fill="#FFF8D0")
# convex mirror
d.line([PX - 8, 446, PX, 446], fill="#FF9E5E")
disc(PX - 14, 446, 8, INK)
disc(PX - 14, 446, 7, "#FF9E5E")
disc(PX - 14, 446, 5, "#C9A0EE")
d.rectangle([PX - 17, 447, PX - 11, 450], fill="#7B64A8")
d.line([PX - 16, 443, PX - 14, 442], fill=PAPER)

# ---------- hydrangea bushes framing the bottom ----------
def bush(blobs, flowers):
    for cx, cy, r in blobs:
        disc(cx, cy, r, "#1D1540")
    for cx, cy, r in blobs:
        for _ in range(int(r * 1.6)):
            a = rnd.uniform(math.pi, 2 * math.pi)
            rr = r * rnd.uniform(0.55, 0.98)
            x, y = round(cx + math.cos(a) * rr), round(cy + math.sin(a) * rr)
            put(x, y, "#3B2D6B")
            put(x + 1, y, "#3B2D6B")
    for cx, cy, c, hi in flowers:
        disc(cx, cy, 3, c)
        put(cx - 2, cy - 2, "#1D1540")
        put(cx + 2, cy + 2, "#1D1540")
        for dx, dy in [(-1, -1), (0, -2), (1, -1), (-2, 0)]:
            put(cx + dx, cy + dy, hi)


bush(
    [(4, 516, 20), (28, 524, 14), (-4, 498, 12), (46, 530, 10)],
    [(8, 502, "#B7A6EF", "#E3DAFB"), (20, 512, "#FF8FB8", "#FFC9DD"), (2, 518, "#8FB8FF", "#CFE0FF"),
     (34, 520, "#B7A6EF", "#E3DAFB"), (14, 526, "#FF8FB8", "#FFC9DD"), (44, 528, "#8FB8FF", "#CFE0FF")],
)
bush(
    [(236, 514, 20), (210, 526, 13), (244, 494, 12), (192, 532, 9)],
    [(230, 500, "#FF8FB8", "#FFC9DD"), (222, 514, "#B7A6EF", "#E3DAFB"), (236, 522, "#8FB8FF", "#CFE0FF"),
     (206, 524, "#B7A6EF", "#E3DAFB"), (196, 530, "#FF8FB8", "#FFC9DD")],
)

s.save("crossing")
