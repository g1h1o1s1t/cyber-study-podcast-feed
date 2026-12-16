import sys
from PIL import Image, ImageDraw, ImageFont

out = sys.argv[1]
W = 1400
BG, INK, ACC, DIM = (14, 27, 45), (242, 237, 228), (242, 165, 65), (64, 86, 112)
F = "/usr/share/fonts/opentype/inter/"
img = Image.new("RGB", (W, W), BG)
d = ImageDraw.Draw(img)

# panel table: host seat plus four panelists, one (Pete) in accent
cy, r, gap = 470, 74, 64
xs = [W / 2 + (i - 2) * (2 * r + gap) for i in range(5)]
for i, x in enumerate(xs):
    col = ACC if i == 4 else (INK if i == 0 else DIM)
    d.ellipse([x - r, cy - r, x + r, cy + r], fill=col)
d.rounded_rectangle([xs[0] - r - 40, cy + r + 34, xs[-1] + r + 40, cy + r + 58], radius=12, fill=DIM)

def center(text, font, y, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)

center("THE PANEL", ImageFont.truetype(F + "InterDisplay-Black.otf", 220), 700, INK)
center("Cyber Study Sessions", ImageFont.truetype(F + "InterDisplay-SemiBold.otf", 92), 960, ACC)
center("Three topics. Five voices. One pun at a time.",
       ImageFont.truetype(F + "Inter-Medium.otf", 46), 1180, (160, 176, 196))
img.save(out, quality=90)
