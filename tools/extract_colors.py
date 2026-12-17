#!/usr/bin/env python3
"""Extract exact colors from PNG horizontal bars"""

from PIL import Image

# Load the PNG
img = Image.open("images/telcodex-logo.png")
pixels = img.load()

# Sample colors from the horizontal bars (antenna crossbars)
# Bar 1 at y=70
bar1_color = pixels[60, 70]
print(f"Bar 1 (y=70): RGB{bar1_color[:3]} = #{bar1_color[0]:02x}{bar1_color[1]:02x}{bar1_color[2]:02x}")

# Bar 2 at y=90
bar2_color = pixels[60, 90]
print(f"Bar 2 (y=90): RGB{bar2_color[:3]} = #{bar2_color[0]:02x}{bar2_color[1]:02x}{bar2_color[2]:02x}")

# Bar 3 at y=110
bar3_color = pixels[60, 110]
print(f"Bar 3 (y=110): RGB{bar3_color[:3]} = #{bar3_color[0]:02x}{bar3_color[1]:02x}{bar3_color[2]:02x}")

# Bar 4 at y=130
bar4_color = pixels[60, 130]
print(f"Bar 4 (y=130): RGB{bar4_color[:3]} = #{bar4_color[0]:02x}{bar4_color[1]:02x}{bar4_color[2]:02x}")
