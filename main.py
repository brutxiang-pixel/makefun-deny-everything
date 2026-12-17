"""Editorial cartoon: golden retriever in exploded sofa cushion fluff.

Pure-stdlib PNG renderer (zlib + struct), deterministic.
Title: The Cushion Did It. Caption: I have never met this sofa. The fluff on
my nose is circumstantial. My lawyer is a tennis ball and he advises silence.
"""
import os, struct, zlib, math, random

W = H = 1024
px = bytearray(W * H * 3)

def set_px(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(rgb)

def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0,y0), min(H,y1)):
        for x in range(max(0,x0), min(W,x1)):
            set_px(x, y, rgb)

def ellipse(cx, cy, rx, ry, rgb):
    for y in range(int(cy-ry), int(cy+ry)+1):
        for x in range(int(cx-rx), int(cx+rx)+1):
            if ((x-cx)/rx)**2 + ((y-cy)/ry)**2 <= 1:
                set_px(x, y, rgb)

def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)

# background wall + floor
rect(0, 0, W, 700, (245, 238, 220))
rect(0, 700, W, H, (196, 160, 120))
# sofa: back, arms, burst seat
rect(140, 330, 884, 640, (90, 120, 160))
rect(110, 470, 230, 760, (75, 105, 145))
rect(794, 470, 914, 760, (75, 105, 145))
rect(200, 600, 824, 760, (105, 135, 175))
# torn cushion hole
ellipse(512, 660, 230, 80, (60, 60, 70))
# dog body sitting proudly in the middle
ellipse(512, 620, 150, 170, (222, 170, 90))
ellipse(512, 660, 100, 120, (240, 200, 130))      # chest
ellipse(400, 770, 80, 45, (222, 170, 90))          # haunches
ellipse(624, 770, 80, 45, (222, 170, 90))
rect(455, 720, 495, 830, (222, 170, 90))           # front legs
rect(529, 720, 569, 830, (222, 170, 90))
ellipse(475, 835, 45, 22, (240, 200, 130))         # paws
ellipse(549, 835, 45, 22, (240, 200, 130))
# tail wagging innocently
for t in range(60):
    circle(650 + t*3, 760 - int(60*math.sin(t/12)), 26, (222, 170, 90))
# head: calm, unshakeable denial
circle(512, 400, 130, (232, 182, 100))
ellipse(392, 420, 45, 95, (200, 145, 70))          # ears
ellipse(632, 420, 45, 95, (200, 145, 70))
ellipse(512, 460, 75, 55, (248, 220, 170))         # muzzle
circle(512, 435, 22, (50, 40, 40))                 # nose
circle(520, 428, 7, (255, 255, 255))               # fluff ON the nose
circle(462, 385, 14, (40, 35, 35))                 # eyes looking away
circle(562, 385, 14, 40 and (40, 35, 35))
circle(466, 380, 5, (255, 255, 255))
circle(566, 380, 5, (255, 255, 255))
# flat innocent mouth line
rect(482, 492, 542, 498, (90, 60, 40))
# exploded fluff everywhere (seeded, deterministic)
rng = random.Random(7)
for _ in range(260):
    x = rng.randint(60, 964); y = rng.randint(180, 960)
    r = rng.randint(8, 34)
    circle(x, y, r, (255, 255, 255))
    circle(x - r//3, y - r//3, max(3, r//2), (240, 240, 245))
# a few fluff bits on the dog's head
for (x, y, r) in [(460,300,20),(560,290,16),(512,272,14)]:
    circle(x, y, r, (255,255,255))
# tennis-ball lawyer at his side
circle(760, 850, 42, (190, 220, 60))
for t in range(-40, 41, 4):
    set_px(760 + t, 850 + int(30*math.sin(t/14)), (255,255,255))

raw = b"".join(b"\x00" + bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
def chunk(tag, data):
    c = struct.pack(">I", len(data)) + tag + data
    return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 6))
       + chunk(b"IEND", b""))
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as f:
    f.write(png)
print(len(png), "bytes")
