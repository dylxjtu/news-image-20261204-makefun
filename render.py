from PIL import Image, ImageDraw, ImageFont
import math

W = H = 1024
NAVY = (13, 38, 68)
BG = (244, 246, 249)
INK = (24, 32, 44)
MUT = (92, 104, 122)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size): return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# header
d.rectangle([0, 0, W, 158], fill=NAVY)
# globe icon
cx, cy, r = 84, 79, 46
d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=(255,255,255), width=5)
d.ellipse([cx-r*0.45, cy-r, cx+r*0.45, cy+r], outline=(255,255,255), width=3)
d.line([cx-r, cy, cx+r, cy], fill=(255,255,255), width=3)
d.arc([cx-r, cy-r*0.75, cx+r, cy+r*0.1], 0, 180, fill=(255,255,255), width=3)
d.text((150, 30), "FRIDAY 4 DECEMBER 2026", font=font(FB, 44), fill=(255,255,255))
d.text((152, 92), "THE DAY IN WORLD NEWS", font=font(FR, 30), fill=(160, 190, 225))
d.rectangle([0, 158, W, 166], fill=(214, 48, 49))

panels = [
    ("EUROPE · WAR", (214,48,49), "Russian strikes hit Kyiv",
     "Mall and German embassy damaged; Rubio warns the war must not widen", "war"),
    ("USA · TECH", (38,120,200), "Nvidia chief faces Senate",
     "Jensen Huang questioned over China chip exports", "chip"),
    ("CLIMATE · WORLD", (232,126,34), "Super El Niño into 2027",
     "WMO warns extreme weather risk will persist", "climate"),
    ("ASIA · DIPLOMACY", (39,174,96), "Kim Jong Un in Beijing",
     "North Korea's leader meets Xi Jinping on state visit", "diplo"),
    ("MIDDLE EAST · ENERGY", (142,68,173), "Hormuz standoff",
     "Iran vows to break blockade; oil slips about $2", "oil"),
    ("INDIA · POLITICS", (22,160,160), "Women's reservation passed",
     "Parliament backs 33% of seats for women", "india"),
]

def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def icon(kind, x, y, s, color):
    # simple flat glyphs inside a 96x96 box at (x,y)
    if kind == "war":
        d.rectangle([x+14, y+38, x+82, y+88], fill=color)
        for wx in (24, 44, 64):
            for wy in (48, 66):
                d.rectangle([x+wx, y+wy, x+wx+9, y+wy+10], fill=(255,255,255))
        d.polygon([(x+66,y+6),(x+90,y+30),(x+74,y+34),(x+84,y+48),(x+64,y+40),(x+58,y+22)], fill=(250,180,40))
    elif kind == "chip":
        d.rounded_rectangle([x+24,y+24,x+72,y+72], 8, fill=color)
        d.rounded_rectangle([x+38,y+38,x+58,y+58], 4, fill=(255,255,255))
        for i in range(4):
            p = x+30+i*12
            d.line([p,y+24,p,y+12], fill=color, width=5); d.line([p,y+72,p,y+84], fill=color, width=5)
            p = y+30+i*12
            d.line([x+24,p,x+12,p], fill=color, width=5); d.line([x+72,p,x+84,p], fill=color, width=5)
    elif kind == "climate":
        # thermometer: stem with white inner column, filled bulb, heat waves
        d.rounded_rectangle([x+40,y+6,x+56,y+64], 8, fill=color)
        d.rounded_rectangle([x+45,y+14,x+51,y+60], 3, fill=(255,255,255))
        d.ellipse([x+30,y+56,x+66,y+92], fill=color)
        d.ellipse([x+40,y+66,x+56,y+82], fill=(255,255,255))
        for wx in (14, 74):
            pts = [(x+wx+3*math.sin(i/2.2), y+20+i*4) for i in range(12)]
            d.line(pts, fill=color, width=4)
    elif kind == "diplo":
        d.line([x+28,y+88,x+28,y+14], fill=color, width=6)
        d.polygon([(x+28,y+14),(x+58,y+24),(x+28,y+36)], fill=color)
        d.line([x+68,y+88,x+68,y+14], fill=color, width=6)
        d.polygon([(x+68,y+14),(x+38,y+24),(x+68,y+36)], fill=(250,180,40))
        d.ellipse([x+36,y+56,x+60,y+80], fill=color)
    elif kind == "oil":
        d.polygon([(x+48,y+8),(x+70,y+46),(x+62,y+78),(x+34,y+78),(x+26,y+46)], fill=color)
        d.ellipse([x+26,y+40,x+70,y+84], fill=color)
        d.ellipse([x+38,y+52,x+50,y+66], fill=(255,255,255))
        pts = [(x+6+i*4, y+90-5*math.sin(i/3.0)) for i in range(22)]
        d.line(pts, fill=color, width=5)
    elif kind == "india":
        d.arc([x+22,y+16,x+74,y+64], 180, 360, fill=color, width=9)
        d.rectangle([x+14,y+58,x+82,y+66], fill=color)
        for i in range(4):
            px = x+22+i*16
            d.rectangle([px,y+70,px+8,y+86], fill=color)
        d.rectangle([x+12,y+88,x+84,y+94], fill=color)

mx, my = 36, 190
pw, ph = (W - 2*mx - 24)//2, 240
for i, (tag, color, head, sub, kind) in enumerate(panels):
    x = mx + (i % 2) * (pw + 24)
    y = my + (i // 2) * (ph + 20)
    d.rounded_rectangle([x+3, y+5, x+pw+3, y+ph+5], 18, fill=(226,231,240))
    d.rounded_rectangle([x, y, x+pw, y+ph], 18, fill=(255,255,255), outline=(220,226,235), width=2)
    d.rounded_rectangle([x, y, x+pw, y+44], 18, fill=color)
    d.rectangle([x, y+26, x+pw, y+44], fill=color)
    d.text((x+20, y+9), tag, font=font(FB, 23), fill=(255,255,255))
    icon(kind, x+18, y+62, 96, color)
    hx = x + 132
    lines = wrap(head, font(FB, 31), pw - 152)
    ly = y + 64
    for ln in lines[:3]:
        d.text((hx, ly), ln, font=font(FB, 31), fill=INK); ly += 38
    ly += 6
    for ln in wrap(sub, font(FR, 21), pw - 152)[:4]:
        d.text((hx, ly), ln, font=font(FR, 21), fill=MUT); ly += 27

fy = my + 3*(ph+20) + 4
d.text((mx, fy), "War, tech, climate, diplomacy, energy and democracy — six stories that shaped the day.",
       font=font(FR, 22), fill=MUT)

img.save("/home/hatch/workspace/makefun/news-image/entry/entry.png", optimize=True)
print("saved")
