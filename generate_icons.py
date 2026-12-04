"""Génère les icônes Android : M blanc sur carré orange (#FF7F00).
Usage : pip install pillow && python tools/generate_icons.py
"""
from PIL import Image, ImageDraw
import os

ORANGE = (255, 127, 0, 255)
WHITE = (255, 255, 255, 255)
SS = 4  # supersampling pour des bords nets
OUT = os.path.join(os.path.dirname(__file__), "..", "resources", "android", "res")

# Forme du M dans une boîte 1x1
M = [(0, 1), (0, 0), (.2, 0), (.5, .5), (.8, 0), (1, 0), (1, 1),
     (.8, 1), (.8, .36), (.5, .86), (.2, .36), (.2, 1)]

def draw_m(draw, size, frac):
    m = size * frac
    x0 = (size - m) / 2
    y0 = (size - m) / 2
    draw.polygon([(x0 + x * m, y0 + y * m) for x, y in M], fill=WHITE)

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
    draw_m(ImageDraw.Draw(im), s, 0.38)  # reste dans la zone sûre (66 %)
    return im.resize((size, size), Image.LANCZOS)

DENSITIES = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
for name, k in DENSITIES.items():
    folder = os.path.join(OUT, f"mipmap-{name}")
    os.makedirs(folder, exist_ok=True)
    legacy(round(48 * k)).save(os.path.join(folder, "ic_launcher.png"))
    legacy(round(48 * k), True).save(os.path.join(folder, "ic_launcher_round.png"))
    foreground(round(108 * k)).save(os.path.join(folder, "ic_launcher_foreground.png"))
print("Icônes générées.")
