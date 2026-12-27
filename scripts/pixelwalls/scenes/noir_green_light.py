"""Noir: a traffic light on green at an empty crossing."""
from noir import AURORA, G, dim, fade_out, noir, ramp
from pixlib import CAT_SMALL, W

s = noir(633, stars=120, star_floor=450)
PX, ARM = 204, 262
GREEN, RED = ramp(AURORA, 0.35), "#FF3B5C"
LX, LY = 118, 276

s.wire(PX + 2, 238, -8, 310, 20, G[2])
s.wire(PX + 2, 246, -8, 332, 18, G[1])
s.wire(PX + 2, 238, W + 8, 250, 3, G[2])

s.glow(LX, LY, 62, dim(GREEN, 0.1), 0.9)
s.glow(LX, LY, 40, dim(GREEN, 0.2), 0.85)
s.glow(LX, LY, 22, dim(GREEN, 0.4), 0.8)

s.rect(PX, 230, PX + 3, 470, fill=G[3])
s.line(PX, 280, PX, 400, dim(GREEN, 0.35))
s.rect(PX - 1, 228, PX + 4, 230, fill=G[4])
s.rect(98, ARM, PX, ARM + 1, fill=G[4])
s.line(98, ARM, PX, ARM, G[5])
s.line(160, ARM + 2, PX, ARM + 34, G[3])
s.rect(PX + 5, 250, PX + 14, 268, fill=G[2], outline=G[3])
# street name plate
s.rect(176, ARM + 4, 200, ARM + 13, fill=G[5], outline=G[6])
s.line(179, ARM + 7, 196, ARM + 7, G[8])
s.line(179, ARM + 10, 190, ARM + 10, G[7])

# the lights
s.rect(LX - 12, ARM + 2, LX + 48, ARM + 26, fill=G[2], outline=G[4])
for x in (LX + 6, LX + 30):
    s.line(x, ARM + 1, x, ARM + 2, G[4])
for i, cx in enumerate((LX, LX + 18, LX + 36)):
    s.d.pieslice([cx - 9, LY - 10, cx + 9, LY + 8], 180, 360, fill=G[4])
    if i == 0:
        s.disc(cx, LY, 7, GREEN)
        s.disc(cx - 1, LY - 1, 4, ramp(AURORA, 0.9))
        s.put(cx - 3, LY - 3, G[9])
        s.put(cx - 2, LY - 3, G[9])
    else:
        s.disc(cx, LY, 7, G[1])
        s.d.ellipse([cx - 7, LY - 7, cx + 7, LY + 7], outline=G[3])
        s.put(cx - 3, LY - 3, G[4])
s.line(LX - 12, ARM + 2, LX - 12, ARM + 26, dim(GREEN, 0.7))
s.line(LX - 11, ARM + 26, LX + 10, ARM + 26, dim(GREEN, 0.5))

# pedestrian signal
s.glow(PX - 11, 338, 16, dim(RED, 0.22), 0.8)
s.rect(PX - 18, 328, PX - 4, 362, fill=G[2], outline=G[4])
s.rect(PX - 16, 331, PX - 6, 343, fill=dim(RED, 0.9))
s.sprite([".##.", ".##.", "####", ".##.", ".##.", ".##.", ".#.#"], PX - 13, 334, {"#": dim(RED, 0.35)})
s.rect(PX - 16, 347, PX - 6, 359, fill=G[1], outline=G[3])
s.line(PX - 4, 344, PX, 344, G[4])

# cat on the arm
s.sprite(CAT_SMALL, 150, ARM - 9, {"#": G[2]})
for dx, dy in [(1, 0), (1, 1), (1, 2), (0, 6), (0, 7)]:
    s.put(150 + dx, ARM - 9 + dy, dim(GREEN, 0.6))

fade_out(s, 392, 440)
s.save("noir_green_light")
