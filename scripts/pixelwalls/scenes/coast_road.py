"""City pop: an open-top car on the coast road at sundown."""
import math

from pixlib import H, INK, PAPER, W, Scene

s = Scene(9)
HZ, RAILING, ROAD = 384, 426, 432
SIL = "#2A1452"

s.bands(0, HZ, [
    (0, "#170D4A"), (64, "#27126A"), (128, "#431886"), (186, "#6B1F9E"), (236, "#9A29A8"),
    (278, "#C93AA0"), (312, "#EE5488"), (340, "#FF7A6A"), (362, "#FFA25E"), (HZ, "#FFCB6B"),
], soft=0.62)
s.stars(46, 190, ["#8E5BD0", "#C9A0EE", PAPER], power=1.5)
for x, y in [(34, 46), (188, 28), (150, 112), (72, 150)]:
    s.twinkle(x, y, tip="#A06BD8")
s.crescent(196, 82, 11, "#FFF6D6", cut=(-6, -3))

SX, SY, SR = 120, HZ - 2, 44
s.glow(SX, SY, 84, "#FFB86B", 0.6)
s.glow(SX, SY, 58, "#FFD98A", 0.8)
for y in range(SY - SR, HZ):
    half = (SR ** 2 - (y - SY) ** 2) ** 0.5
    rel = (y - (SY - SR)) / SR
    c = "#FFF6C4" if rel < 0.3 else "#FFE48A" if rel < 0.58 else "#FFC56B" if rel < 0.82 else "#FF9E66"
    for x in range(round(SX - half), round(SX + half) + 1):
        s.put(x, y, c)
s.streak(20, 300, 76, "#8A259E", "#FF7F8A")
s.streak(130, 268, 90, "#7A22A4", "#E0509A")
s.streak(70, HZ - 22, 92, "#D4407F", "#FF9E66")
s.streak(150, HZ - 34, 60, "#C93AA0", "#FF8A6A")
s.streak(40, 226, 52, "#5A1C96", "#9A29A8")

# headland, city, sea
s.hill(-30, 80, HZ, 18, "#5A2190", 3)
x = 150
for w, h in [(6, 10), (5, 18), (7, 26), (4, 34), (8, 20), (5, 28), (7, 14), (6, 22), (9, 12), (6, 17), (8, 9), (8, 24), (8, 13)]:
    s.rect(x, HZ - h, x + w, HZ, fill="#4A1B80")
    for _ in range(h // 6):
        s.put(x + s.rnd.randrange(1, w), HZ - s.rnd.randrange(2, h), "#FFD06B")
    x += w + 1
s.bands(HZ, RAILING, [(HZ, "#7A2CA0"), (HZ + 12, "#5A2190"), (HZ + 28, "#431A78"), (RAILING, "#35166A")], soft=0.6)
s.line(0, HZ, W, HZ, "#FFB07A")
for y in range(HZ + 1, RAILING):
    spread = 12 + (y - HZ) * 0.6
    for _ in range(3):
        cx = SX + s.rnd.gauss(0, spread / 2.2)
        n = s.rnd.randint(2, 9)
        c = s.rnd.choice(["#FFE48A", "#FFC56B", "#FF9E66", "#FF7A8A"]) if (y - HZ) % 2 else "#FFF6C4"
        s.line(int(cx - n / 2), y, int(cx + n / 2), y, c)
for _ in range(40):
    xx, yy = s.rnd.randrange(W), s.rnd.randrange(HZ + 3, RAILING)
    s.line(xx, yy, xx + s.rnd.randint(2, 5), yy, "#8A3AB0")

# palms in silhouette
for px, h, lean, size, seed in [(16, 128, 8, 26, 1), (62, 164, -10, 30, 2), (112, 112, 6, 24, 3), (168, 176, 12, 31, 4), (220, 138, -8, 27, 5)]:
    s.palm(px, RAILING, h, lean=lean, trunk=(SIL, SIL), leaf=(SIL, SIL), size=size, seed=seed)

# railing and road
s.rect(0, RAILING, W, ROAD - 1, fill="#7A4AB0")
s.line(0, RAILING, W, RAILING, "#FFB08A")
for x in range(0, W, 10):
    s.line(x, RAILING + 1, x, ROAD - 1, "#5A3390")
s.bands(ROAD, 500, [(ROAD, "#40286E"), (466, "#33205E"), (500, "#2A1A52")], soft=0.8)
s.line(0, ROAD + 4, W, ROAD + 4, "#B7A6EF")
s.line(0, 494, W, 494, "#B7A6EF")
for x in range(-6, W, 30):
    s.rect(x, 487, x + 16, 488, fill="#FFD23F")
s.rect(0, 499, W, H, fill="#1B1140")
s.line(0, 499, W, 499, "#4A3480")

# ---------- car ----------
CX, CY = 60, 462
BODY, LIGHT, DARK = "#FF6FA8", "#FFB3CF", "#C94A8A"
s.d.ellipse([CX - 2, CY + 13, CX + 76, CY + 18], fill="#1B1140")
s.glow(CX + 92, CY + 8, 30, "#8A6AB8", 0.7, squash=0.3, only=lambda x, y: x > CX + 72)
s.glow(CX + 84, CY + 8, 16, "#FFE48A", 0.7, squash=0.3, only=lambda x, y: x > CX + 72)
s.poly([(CX, CY - 2), (CX + 4, CY - 4), (CX + 14, CY), (CX + 62, CY), (CX + 72, CY + 3), (CX + 73, CY + 10),
        (CX, CY + 10)], fill=BODY)
s.line(CX + 4, CY - 4, CX + 14, CY, LIGHT)
s.line(CX + 14, CY, CX + 62, CY, LIGHT)
s.line(CX + 62, CY, CX + 72, CY + 3, LIGHT)
s.rect(CX, CY + 7, CX + 73, CY + 10, fill=DARK)
s.line(CX + 2, CY + 4, CX + 71, CY + 4, PAPER)
# cabin: seats, screen, driver, cat
s.rect(CX + 20, CY - 4, CX + 30, CY - 1, fill=PAPER)
s.rect(CX + 34, CY - 4, CX + 42, CY - 1, fill=PAPER)
s.line(CX + 48, CY - 1, CX + 44, CY - 9, INK)
s.line(CX + 49, CY - 1, CX + 45, CY - 9, "#B7A6EF")
s.rect(CX + 36, CY - 9, CX + 39, CY - 5, fill="#F6C7A8")
s.rect(CX + 35, CY - 10, CX + 39, CY - 8, fill=INK)
s.rect(CX + 34, CY - 9, CX + 35, CY - 5, fill=INK)
s.rect(CX + 35, CY - 4, CX + 41, CY - 1, fill="#57C9B0")
s.line(CX + 41, CY - 3, CX + 45, CY - 2, INK)
s.sprite([".#..#", ".####", ".####", "#####"], CX + 23, CY - 8, {"#": INK})
# bumpers, lights, door
s.rect(CX - 2, CY + 6, CX + 1, CY + 8, fill="#DDD3F5")
s.rect(CX + 72, CY + 7, CX + 75, CY + 9, fill="#DDD3F5")
s.rect(CX, CY - 1, CX + 1, CY + 2, fill="#FF3B5C")
s.rect(CX + 71, CY + 4, CX + 72, CY + 5, fill="#FFF6C4")
s.line(CX + 32, CY + 1, CX + 32, CY + 7, DARK)
s.line(CX + 47, CY + 1, CX + 47, CY + 7, DARK)
s.rect(CX + 36, CY + 2, CX + 38, CY + 2, fill="#DDD3F5")
for wx in (CX + 14, CX + 58):
    s.d.pieslice([wx - 7, CY + 3, wx + 7, CY + 17], 180, 360, fill=INK)
    s.disc(wx, CY + 11, 6, INK)
    s.disc(wx, CY + 11, 4, PAPER)
    s.disc(wx, CY + 11, 2, "#B7A6EF")
    s.put(wx, CY + 11, INK)

# ---------- verge ----------
def bush(blobs, flowers):
    for cx, cy, r in blobs:
        s.disc(cx, cy, r, "#140C33")
    for cx, cy, r in blobs:
        for _ in range(int(r * 1.4)):
            a = s.rnd.uniform(math.pi, 2 * math.pi)
            rr = r * s.rnd.uniform(0.55, 0.98)
            xx, yy = round(cx + math.cos(a) * rr), round(cy + math.sin(a) * rr)
            s.put(xx, yy, "#3A2470")
            s.put(xx + 1, yy, "#3A2470")
    for cx, cy, c, hi in flowers:
        s.disc(cx, cy, 2, c)
        s.put(cx, cy, hi)


bush([(6, 522, 16), (30, 530, 12), (56, 534, 9), (-6, 506, 10)],
     [(8, 510, "#FF6FA8", "#FFD23F"), (22, 520, "#FF9E5E", "#FFD23F"), (2, 524, "#FF6FA8", "#FFD23F"), (40, 526, "#FF6FA8", "#FFD23F")])
bush([(236, 520, 16), (212, 530, 12), (186, 534, 8), (246, 502, 10)],
     [(230, 508, "#FF9E5E", "#FFD23F"), (218, 522, "#FF6FA8", "#FFD23F"), (238, 526, "#FF6FA8", "#FFD23F"), (198, 528, "#FF9E5E", "#FFD23F")])
for x in range(70, 180, 9):
    h = s.rnd.randint(3, 8)
    for dx in (-2, 0, 2):
        s.line(x + dx, H - 1, x + dx + (dx // 2), H - h - s.rnd.randint(0, 4), "#140C33")

s.save("coast_road")
