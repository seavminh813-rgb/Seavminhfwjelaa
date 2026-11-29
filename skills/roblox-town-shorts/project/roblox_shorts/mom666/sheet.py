import sys, glob
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 7
fs = sorted(glob.glob(d + "/f_*.png")); w, h = 270, 480
O = Image.new("RGB", (w * cols, h * ((len(fs) + cols - 1) // cols)), (0, 0, 0)); dr = ImageDraw.Draw(O)
for i, f in enumerate(fs):
    x, y = (i % cols) * w, (i // cols) * h
    O.paste(Image.open(f).convert("RGB").resize((w, h)), (x, y)); dr.text((x + 4, y + 4), f[-8:-4], fill=(255, 255, 0))
O.save(out, quality=85)
