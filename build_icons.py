"""Draws the app icons (green with a white ¥). Run: python3 build_icons.py"""
from PIL import Image, ImageDraw, ImageFont
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
for size in (180, 192, 512):
    s = size * 4
    im = Image.new('RGB', (s, s), (63, 165, 83))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, int(s * .62))
    d.text((s / 2, s / 2), '¥', font=f, fill='white', anchor='mm')
    im.resize((size, size), Image.LANCZOS).save(f'icon-{size}.png')
