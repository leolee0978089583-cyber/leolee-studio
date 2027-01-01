# Makes the picture that shows up when someone shares a link.  python3 _source/og.py dish-id
import sys, pathlib
from PIL import Image
root = pathlib.Path(__file__).resolve().parent.parent
for i in sys.argv[1:]:
    im = Image.open(root / f"{i}.webp").convert("RGBA")
    k = min(1140 / im.width, 566 / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    bg = Image.new("RGB", (1200, 630), "#cdbba1")
    bg.paste(im, ((1200 - im.width) // 2, (630 - im.height) // 2), im)
    bg.save(root / f"og-{i}.jpg", quality=88)
    print("og-" + i + ".jpg")
