#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import os, math
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#d94f8e"; ACCENT2 = "#f08a4b"; TITLE = "ARA 1358 · Craft Explorer"; SUB = "Technique map · hidden connections"
CARDS = [('NODES', '32'), ('LINKS', '113'), ('AVG DEGREE', '7.1')]
def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()
def hx(col): return tuple(int(col[i:i+2], 16) for i in (1, 3, 5))
def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (32, 13, 22)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        f = y / H
        d.line([(0, y), (W, y)], fill=tuple(int((32, 13, 22)[i] + ((18, 8, 16)[i]-(32, 13, 22)[i])*f) for i in range(3)))
    d.ellipse([-200, -240, 440, 300], fill=hx(ACCENT) + (52,))
    d.ellipse([840, 430, 1380, 920], fill=hx(ACCENT2) + (44,))
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255,255,255,16), outline=(255,255,255,50), width=2)
    pts = [(140,580),(260,360),(400,520),(520,300),(620,470),(330,240)]
    for i,a in enumerate(pts):
        for b in pts[i+1:]:
            d.line([a,b], fill=hx(ACCENT)+(90,), width=3)
    for i,(x,y) in enumerate(pts):
        r = 24 + int(5*t) if i == 2 else 18
        d.ellipse([x-r,y-r,x+r,y+r], fill=hx(ACCENT2) if i%2 else hx(ACCENT), outline=(255,255,255), width=3)
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255,255,255,18), outline=(255,255,255,45))
    d.text((72, 50), TITLE, font=font(26, True), fill=(247,242,234))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i*72
        d.rounded_rectangle([x, 36, x+60, 92], 28, fill=hx(ACCENT) if i == 0 else (255,255,255,20))
        d.text((x+16, 52), lab, font=font(20, True), fill=(28,16,8) if i == 0 else (235,225,210))
    d.text((52, 118), SUB, font=font(30, True), fill=(247,242,234))
    for i, (lab, val) in enumerate(CARDS):
        y = 180 + i*132
        d.rounded_rectangle([732, y, 1152, y+112], 28, fill=(255,255,255,18), outline=(255,255,255,45))
        d.text((762, y+18), lab, font=font(19, True), fill=hx(ACCENT))
        d.text((762, y+48), val, font=font(38, True), fill=(255,255,255))
    return img
def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i/11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
if __name__ == "__main__":
    main()
