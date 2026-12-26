#!/usr/bin/env python3
"""Generate a 5:1 aspect ratio PNG logo matching the SVG design"""

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("Pillow not installed. Installing...")
    import subprocess
    subprocess.check_call(["pip", "install", "Pillow"])
    from PIL import Image, ImageDraw

# Create a 1000x200 image with white background
width, height = 1000, 200
img = Image.new('RGBA', (width, height), (255, 255, 255, 255))  # white background
draw = ImageDraw.Draw(img)

# Define colors
blue = (37, 99, 235)  # #2563eb
purple = (124, 58, 237)  # #7c3aed

# LEFT SIDE: Antenna tower logo - with DETAILED structure
antenna_x = 60
antenna_top = 50
antenna_bottom = 150

# Vertical center pole
draw.line([(antenna_x, antenna_top), (antenna_x, antenna_bottom)], fill=blue, width=8)

# Horizontal crossbars (representing signal/antenna elements)
# These create the distinctive H-like or cross-hatched antenna look
crossbar_configs = [
    (70, 12, blue, 0.8),      # (y_pos, half_width, color, opacity)
    (90, 14, purple, 0.65),
    (110, 16, blue, 0.5),
    (130, 18, purple, 0.35),
]

for y_pos, half_width, color, opacity in crossbar_configs:
    alpha = int(255 * opacity)
    color_with_alpha = color + (alpha,)
    draw.line([(antenna_x - half_width, y_pos), (antenna_x + half_width, y_pos)], 
              fill=color_with_alpha, width=6)

# RIGHT SIDE: Text branding
text_x_start = 140
try:
    from PIL import ImageFont
    font_main = ImageFont.truetype("arial.ttf", 70)
    font_tagline = ImageFont.truetype("arial.ttf", 18)
except:
    font_main = None
    font_tagline = None

# "telcodex.io" - main text (blue)
draw.text((text_x_start, 55), "telcodex.io", fill=blue, font=font_main)

# "The 6G Standards & Architecture Codex" - tagline (gray)
draw.text((text_x_start, 135), "The 6G Standards & Architecture Codex", fill=(156, 163, 175), font=font_tagline)

# Save as PNG
output_path = "images/telcodex-logo.png"
img.save(output_path, 'PNG', optimize=False)

# Check file size
import os
file_size_kb = os.path.getsize(output_path) / 1024
print(f"✓ Logo PNG created: {output_path}")
print(f"  Dimensions: {width}x{height} (5:1 aspect ratio)")
print(f"  File size: {file_size_kb:.1f} KB (limit: 150 KB)")
print(f"  Design: Antenna tower with crossbars + gradient colors")


# ---------------------------------------------------------------------------
# Social card, touch icon and favicon (original artwork, blue -> purple)
# ---------------------------------------------------------------------------
from PIL import ImageFont


def _font(size, bold=True):
    for name in (("arialbd.ttf" if bold else "arial.ttf"), "arial.ttf", "DejaVuSans-Bold.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except Exception:
            continue
    return ImageFont.load_default()


def _gradient(w, h):
    g = Image.new("RGB", (w, h))
    px = g.load()
    for y in range(h):
        for x in range(w):
            t = (x / (w - 1) + y / (h - 1)) / 2
            px[x, y] = tuple(int(blue[i] + (purple[i] - blue[i]) * t) for i in range(3))
    return g


def _mark(draw, cx, cy, s, col=(255, 255, 255)):
    """Antenna mark: mast with four widening crossbars, scaled by s."""
    draw.line([(cx, cy - 0.5 * s), (cx, cy + 0.5 * s)], fill=col, width=max(2, int(0.09 * s)))
    for i, hw in enumerate((0.12, 0.20, 0.28, 0.36)):
        y = cy - 0.3 * s + i * 0.2 * s
        draw.line([(cx - hw * s, y), (cx + hw * s, y)], fill=col, width=max(2, int(0.07 * s)))


# 1200x630 social card
card = _gradient(1200, 630)
d = ImageDraw.Draw(card)
_mark(d, 200, 315, 300)
d.text((380, 230), "telcodex.io", fill=(255, 255, 255), font=_font(96))
d.text((384, 360), "The 6G Standards & Architecture Codex", fill=(235, 235, 255), font=_font(36, False))
d.text((384, 430), "Plain-language guide to 6G in 3GPP", fill=(220, 220, 250), font=_font(28, False))
card.save("images/og-image.png", "PNG", optimize=True)

# Square icons
for size, path in ((180, "images/apple-touch-icon.png"), (512, "images/telcodex-logo-512.png"), (48, "images/favicon-48.png")):
    ic = _gradient(size, size)
    _mark(ImageDraw.Draw(ic), size / 2, size / 2, size * 0.8)
    ic.save(path, "PNG", optimize=True)
Image.open("images/favicon-48.png").save("favicon.ico", sizes=[(48, 48)])
print("  Social/touch assets: images/og-image.png (1200x630), apple-touch-icon.png, telcodex-logo-512.png, favicon.ico")


