"""Génère les icônes Android (M blanc sur carré orange) directement dans le projet.
Usage : python generate_icons.py android/app/src/main/res
"""
from PIL import Image, ImageDraw
import os, sys

ORANGE = (255, 127, 0, 255)
WHITE = (255, 255, 255, 255)
SS = 4
OUT = sys.argv[1] if len(sys.argv) > 1 else "android/app/src/main/res"

M = [(0, 1), (0, 0), (.2, 0), (.5, .5), (.8, 0), (1, 0), (1, 1),
     (.8, 1), (.8, .36), (.5, .86), (.2, .36), (.2, 1)]

def draw_m(draw, size, frac):
    m = size * frac
    o = (size - m) / 2
    draw.polygon([(o + x * m, o + y * m) for x, y in M], fill=WHITE)

def legacy(size, round_=False):
    s = size * SS
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if round_:
        d.ellipse([0, 0, s - 1, s - 1], fill=ORANGE)
    else:
        d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 0.12), fill=ORANGE)
    draw_m(d, s, 0.46)
    return im.resize((size, size), Image.LANCZOS)

def foreground(size):
    s = size * SS
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    draw_m(ImageDraw.Draw(im), s, 0.38)
    return im.resize((size, size), Image.LANCZOS)

for name, k in {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}.items():
    f = os.path.join(OUT, f"mipmap-{name}")
    os.makedirs(f, exist_ok=True)
    legacy(round(48 * k)).save(os.path.join(f, "ic_launcher.png"))
    legacy(round(48 * k), True).save(os.path.join(f, "ic_launcher_round.png"))
    foreground(round(108 * k)).save(os.path.join(f, "ic_launcher_foreground.png"))

ADAPTIVE = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
</adaptive-icon>
"""
os.makedirs(os.path.join(OUT, "mipmap-anydpi-v26"), exist_ok=True)
for n in ("ic_launcher.xml", "ic_launcher_round.xml"):
    open(os.path.join(OUT, "mipmap-anydpi-v26", n), "w").write(ADAPTIVE)

os.makedirs(os.path.join(OUT, "values"), exist_ok=True)
open(os.path.join(OUT, "values", "ic_launcher_background.xml"), "w").write(
    '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
    '    <color name="ic_launcher_background">#FF7F00</color>\n</resources>\n')

# supprime l'icône par défaut de Capacitor
for p in ("drawable-v24/ic_launcher_foreground.xml", "drawable/ic_launcher_background.xml"):
    fp = os.path.join(OUT, p)
    if os.path.exists(fp):
        os.remove(fp)
print("Icônes générées dans", OUT)

