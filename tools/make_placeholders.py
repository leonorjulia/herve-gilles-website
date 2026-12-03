"""Generates 20 premium-looking placeholder photos (1.jpg ... 20.jpg).
Replace each file with a real photo of the same name; no code changes needed."""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

PALETTES = [  # (top, bottom, glow)
 ((11,11,13),(42,15,26),(201,162,39)),
 ((16,21,31),(11,11,13),(230,211,163)),
 ((42,15,26),(16,21,31),(232,180,160)),
 ((11,11,13),(16,21,31),(201,162,39)),
]
# (width, height) per image; portraits for 2, 5, 8, 11, 14, 17, 20
SIZES = {i:((1200,1600) if i in (2,5,8,11,14,17,20) else (1920,1080) if i==1 else (1600,1066)) for i in range(1,21)}

def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))

def make(i):
    w,h = SIZES[i]; random.seed(i*97)
    top,bot,glow = PALETTES[i%4]
    img = Image.new('RGB',(w,h)); d = ImageDraw.Draw(img)
    for y in range(h): d.line([(0,y),(w,y)], fill=lerp(top,bot,y/h))
    # bokeh / candlelight
    bok = Image.new('RGBA',(w,h),(0,0,0,0)); bd = ImageDraw.Draw(bok)
    for _ in range(26):
        r = random.randint(int(min(w,h)*.03), int(min(w,h)*.12))
        x,y = random.randint(0,w), random.randint(0,int(h*.8))
        bd.ellipse([x-r,y-r,x+r,y+r], fill=glow+(random.randint(18,60),))
    bok = bok.filter(ImageFilter.GaussianBlur(10)); img = Image.alpha_composite(img.convert('RGBA'),bok)
    # soft spotlight
    sp = Image.new('RGBA',(w,h),(0,0,0,0)); sd = ImageDraw.Draw(sp)
    cx,cy = int(w*random.uniform(.3,.7)), int(h*.35)
    sd.ellipse([cx-w//3,cy-h//3,cx+w//3,cy+h//3], fill=glow+(40,))
    img = Image.alpha_composite(img, sp.filter(ImageFilter.GaussianBlur(120)))
    # piano keys along the bottom
    d = ImageDraw.Draw(img); kh = int(h*.14); kw = max(24,w//28)
    for k in range(w//kw+1):
        d.rectangle([k*kw,h-kh,(k+1)*kw-2,h], fill=(235,229,214,200))
    for k in range(w//kw+1):
        if k%7 not in (2,6): d.rectangle([k*kw+int(kw*.68),h-kh,k*kw+int(kw*1.32),h-int(kh*.4)], fill=(11,11,13,235))
    veil = Image.new('RGBA',(w,h),(0,0,0,0)); vd = ImageDraw.Draw(veil)
    for y in range(h-kh-40,h): vd.line([(0,y),(w,y)], fill=(11,11,13,int(150*(y-(h-kh-40))/(kh+40))))
    img = Image.alpha_composite(img,veil)
    # gold frame + label
    d = ImageDraw.Draw(img); m = int(min(w,h)*.04)
    d.rectangle([m,m,w-m,h-m], outline=glow+(150,), width=2)
    try: f1 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', int(min(w,h)*.09)); f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', int(min(w,h)*.022))
    except Exception: f1 = f2 = ImageFont.load_default()
    t = f'{i}.jpg'; tw = d.textlength(t,font=f1); d.text(((w-tw)/2,h*.40), t, font=f1, fill=glow+(235,))
    s = 'PLACEHOLDER  ·  REPLACE WITH YOUR PHOTO'; sw = d.textlength(s,font=f2); d.text(((w-sw)/2,h*.40+int(min(w,h)*.13)), s, font=f2, fill=(245,240,230,190))
    img.convert('RGB').save(f'assets/images/{i}.jpg', quality=84, optimize=True, progressive=True)

for i in range(1,21): make(i)
print('done')
