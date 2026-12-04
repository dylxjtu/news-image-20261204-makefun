#!/usr/bin/env python3
"""Render v3: Inter typography + AI spot illustrations composited into cards."""
from PIL import Image, ImageDraw, ImageFont, ImageChops

W = H = 1024
FD = "fonts/extras/ttf/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)

NAVY = (16, 32, 54); INK = (24, 28, 36); GRAY = (96, 104, 116)
BG = (247, 244, 238); CARD = (255, 255, 255); RED = (200, 52, 44)

sheet = Image.open("icons.png").convert("RGB")
sw, sh = sheet.size
tiles = []
for r in range(3):
    for c in range(2):
        cell = sheet.crop((c*sw//2, r*sh//3, (c+1)*sw//2, (r+1)*sh//3))
        bg = Image.new("RGB", cell.size, (255, 255, 255))
        bbox = ImageChops.difference(cell, bg).getbbox()
        pad = 18
        bbox = (max(0, bbox[0]-pad), max(0, bbox[1]-pad), min(cell.size[0], bbox[2]+pad), min(cell.size[1], bbox[3]+pad))
        tiles.append(cell.crop(bbox))

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def tracked(text, font, tracking):
    return sum(d.textlength(ch, font=font) + tracking for ch in text) - tracking

def draw_tracked(x, y, text, font, fill, tracking, center=False):
    if center:
        x -= tracked(text, font, tracking) / 2
    cx = x
    for ch in text:
        d.text((cx, y), ch, font=font, fill=fill)
        cx += d.textlength(ch, font=font) + tracking

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

d.rectangle([0, 0, W, 196], fill=NAVY)
d.rectangle([0, 196, W, 204], fill=RED)
draw_tracked(W/2, 34, "FRIDAY · 4 DECEMBER 2026", F("Inter-Bold.ttf", 52), (255,255,255), 2, center=True)
draw_tracked(W/2, 108, "THE DAY IN WORLD NEWS", F("Inter-SemiBold.ttf", 27), (168, 188, 216), 8, center=True)
draw_tracked(W/2, 150, "SIX STORIES THAT MOVED THE WORLD TODAY", F("Inter-Medium.ttf", 16), (120, 142, 172), 4, center=True)

panels = [
    ("EUROPE · WAR", RED, "Kyiv struck overnight",
     "Missiles hit the capital; German embassy damaged, 4 killed."),
    ("USA · TECH", (38, 92, 168), "Nvidia chief grilled",
     "Jensen Huang faces a Senate hearing on China chip exports."),
    ("CLIMATE · WORLD", (214, 120, 30), "Super El Niño warning",
     "The WMO warns the warming may persist into 2027."),
    ("ASIA · DIPLOMACY", (24, 128, 92), "Kim visits Beijing",
     "North Korea's leader meets Xi Jinping for talks."),
    ("MIDDLE EAST · ENERGY", (140, 84, 20), "Hormuz standoff eases",
     "Iran vows to break the blockade; oil slips about $2."),
    ("INDIA · POLITICS", (128, 52, 140), "Women's quota passed",
     "Parliament backs 33% of seats for women."),
]

mx, my, gx, gy = 44, 228, 24, 16
cw = (W - 2*mx - gx) / 2
ch = 226
for i, (label, color, head, body) in enumerate(panels):
    col, row = i % 2, i // 2
    x0 = mx + col*(cw+gx); y0 = my + row*(ch+gy)
    x1, y1 = x0+cw, y0+ch
    d.rounded_rectangle([x0+3, y0+5, x1+3, y1+5], 14, fill=(228, 222, 210))
    d.rounded_rectangle([x0, y0, x1, y1], 14, fill=CARD)
    d.rounded_rectangle([x0, y0, x1, y0+10], 5, fill=color)
    d.rectangle([x0, y0+5, x1, y0+10], fill=color)
    draw_tracked(x0+26, y0+24, label, F("Inter-Bold.ttf", 17), color, 3)
    # illustration right
    tile = tiles[i]
    box_w, box_h = 158, 160
    tw, th = tile.size
    scale = min(box_w/tw, box_h/th)
    nw, nh = int(tw*scale), int(th*scale)
    t = tile.resize((nw, nh), Image.LANCZOS)
    img.paste(t, (int(x1-22-nw), int(y0+46+(box_h-nh)/2)))
    textw = cw - 52 - box_w - 14
    hy = y0+54
    for ln in wrap(head, F("Inter-Bold.ttf", 27), textw):
        d.text((x0+26, hy), ln, font=F("Inter-Bold.ttf", 27), fill=INK); hy += 34
    by = hy + 4
    for ln in wrap(body, F("Inter-Regular.ttf", 18), textw):
        d.text((x0+26, by), ln, font=F("Inter-Regular.ttf", 18), fill=GRAY); by += 24

fy = my + 3*(ch+gy) + 6
d.line([mx, fy, W-mx, fy], fill=(210, 204, 190), width=2)
draw_tracked(W/2, fy+16, "WAR IN EUROPE · AI UNDER SCRUTINY · A WARMING PLANET · DIPLOMACY IN ASIA", F("Inter-SemiBold.ttf", 17), INK, 2, center=True)
draw_tracked(W/2, fy+46, "Compiled from the day's wire reports · Friday 4 December 2026", F("Inter-Regular.ttf", 16), GRAY, 1, center=True)

img.save("entry.png")
print("saved entry.png")
