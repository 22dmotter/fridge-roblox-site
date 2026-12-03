"""Regenerate raster brand assets from 1024px renders of the logo SVGs.

The production Docker image only has Pillow, so this script is run locally when
the logo changes. The mark is Inter Black (SIL OFL 1.1), weight 900, optical
size 14, with R and G converted to SVG paths (no live text).

Writes:
  assets/apple-touch-icon.png  (180)   — from the main logo
  assets/icon-192.png                  — from the main logo
  assets/icon-512.png                  — from the main logo
  favicon.ico                  (16, 32, 48) — from the tighter favicon render if given
  assets/og-default.png        (1200x630, logo + "Roblox Guides by Fridge")

Usage, from the repo root:

  python3 _build/brand_images.py /tmp/logo-1024.png [/tmp/favicon-1024.png]
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
ASSETS = os.path.join(ROOT, "assets")
INTER = "/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf"

def main(logo_path, favicon_path=None):
    src = Image.open(logo_path).convert("RGBA")
    fav = Image.open(favicon_path).convert("RGBA") if favicon_path else src

    def resize(im, n):
        return im.resize((n, n), Image.Resampling.LANCZOS)

    for n, name in ((180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png")):
        resize(src, n).convert("RGB").save(os.path.join(ASSETS, name), "PNG", optimize=True)

    ico = resize(fav, 48).filter(ImageFilter.UnsharpMask(radius=1, percent=90, threshold=2))
    ico.save(os.path.join(ROOT, "favicon.ico"), format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])

    W, H = 1200, 630
    BG, ACC, TXT = (10, 15, 20), (255, 176, 32), (230, 238, 245)
    im = Image.new("RGBA", (W, H), BG + (255,))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([-420, -640, 720, 560], fill=(255, 150, 20, 70))
    im = Image.alpha_composite(im, glow.filter(ImageFilter.GaussianBlur(140)))

    logo = resize(src, 240)
    mask = Image.new("L", (240, 240), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, 239, 239], radius=60, fill=255)
    badge = Image.new("RGBA", (240, 240), (0, 0, 0, 0))
    badge.paste(logo, (0, 0), mask)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sm = Image.new("L", (240, 240), 0)
    ImageDraw.Draw(sm).rounded_rectangle([0, 0, 239, 239], radius=60, fill=90)
    sh.paste((0, 0, 0, 255), (118, 200), sm)
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(18)))
    im.paste(badge, (110, 195), badge)

    def font(size, weight):
        f = ImageFont.truetype(INTER, size)
        try:
            f.set_variation_by_axes([14, weight])
        except Exception:
            pass
        return f

    dr = ImageDraw.Draw(im)
    f1, f2 = font(72, 800), font(36, 600)
    line1, line2, gap = "Roblox Guides", "by Fridge", 10
    b1, b2 = dr.textbbox((0, 0), line1, font=f1), dr.textbbox((0, 0), line2, font=f2)
    h1, h2 = b1[3] - b1[1], b2[3] - b2[1]
    stack = h1 + gap + h2
    y1 = 315 - stack / 2
    tx = 110 + 240 + 48
    dr.text((tx, y1 - b1[1]), line1, font=f1, fill=TXT)
    dr.text((tx, y1 + h1 + gap - b2[1]), line2, font=f2, fill=ACC)
    im.convert("RGB").save(os.path.join(ASSETS, "og-default.png"), "PNG", optimize=True)
    print("wrote apple-touch-icon, icon-192, icon-512, favicon.ico, og-default")

if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit("usage: python3 _build/brand_images.py /tmp/logo-1024.png [/tmp/favicon-1024.png]")
    main(sys.argv[1], sys.argv[2] if len(sys.argv) == 3 else None)
