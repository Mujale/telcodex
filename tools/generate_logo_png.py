#!/usr/bin/env python3
"""Generate a 5:1 aspect ratio PNG logo for Telcodex.io"""

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("Pillow not installed. Installing...")
    import subprocess
    subprocess.check_call(["pip", "install", "Pillow"])
    from PIL import Image, ImageDraw

# Create a 1000x200 image with white background
width, height = 1000, 200
img = Image.new('RGBA', (width, height), (255, 255, 255, 0))  # transparent background
draw = ImageDraw.Draw(img)

# Define colors
blue = (37, 99, 235)  # #2563eb
purple = (124, 58, 237)  # #7c3aed

# Draw left side: simplified logo (antenna tower + waves)
logo_x_start = 30
logo_x_center = logo_x_start + 40

# Antenna tower (vertical line)
draw.line([(logo_x_center, 30), (logo_x_center, 140)], fill=blue, width=6)

# Signal waves (horizontal lines with decreasing opacity)
wave_y_positions = [60, 85, 110]
opacities = [230, 180, 130]
for y, opacity in zip(wave_y_positions, opacities):
    wave_color = (37, 99, 235, opacity)
    draw.line([(logo_x_start, y), (logo_x_center + 40, y)], fill=wave_color, width=4)

# Top accent dot
draw.ellipse([(logo_x_center - 3, 20), (logo_x_center + 3, 26)], fill=blue)

# Draw right side: text
text_x_start = 130
try:
    from PIL import ImageFont
    # Try to use a system font
    font_large = ImageFont.truetype("arial.ttf", 60)
    font_small = ImageFont.truetype("arial.ttf", 24)
except:
    # Fall back to default font
    font_large = None
    font_small = None

# "Telcodex.io" - main text
draw.text((text_x_start, 45), "Telcodex.io", fill=blue, font=font_large)

# "The 6G Standards & Architecture Codex" - tagline (smaller)
draw.text((text_x_start, 130), "The 6G Standards & Architecture Codex", fill=(75, 85, 104), font=font_small)

# Add a subtle accent line
draw.rectangle([(0, 0), (8, 200)], fill=(37, 99, 235))

# Save as PNG
output_path = "images/telcodex-logo.png"
img.save(output_path, 'PNG')

# Check file size
import os
file_size_kb = os.path.getsize(output_path) / 1024
print(f"✓ Logo PNG created: {output_path}")
print(f"  Dimensions: {width}x{height} (5:1 aspect ratio)")
print(f"  File size: {file_size_kb:.1f} KB (limit: 150 KB)")
print(f"  Format: PNG (lossless)")
