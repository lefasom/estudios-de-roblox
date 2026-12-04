import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, outdir = sys.argv[1], sys.argv[2]
foto = Image.open(src).convert("RGB")
F = "C:/Windows/Fonts/seguibl.ttf"

def texto_con_borde(d, xy, txt, font, fill, borde, ancho, anchor="mm"):
    d.text(xy, txt, font=font, fill=fill, anchor=anchor, stroke_width=ancho, stroke_fill=borde)

def cubrir(img, W, H, cx=0.5, cy=0.5):
    w, h = img.size
    s = max(W / w, H / h)
    img = img.resize((round(w * s), round(h * s)), Image.LANCZOS)
    w, h = img.size
    x = int((w - W) * cx); y = int((h - H) * cy)
    return img.crop((x, y, x + W, y + H))

# ---- Miniatura 1920x1080 ----
W, H = 1920, 1080
t = cubrir(foto, W, H, 0.5, 0.45)
# sombra suave arriba para que se lea el título
sombra = Image.new("L", (W, H), 0)
ds = ImageDraw.Draw(sombra)
for y in range(420):
    ds.line([(0, y), (W, y)], fill=int(150 * (1 - y / 420)))
t = Image.composite(Image.new("RGB", (W, H), (20, 15, 50)), t, sombra)
d = ImageDraw.Draw(t)
f1 = ImageFont.truetype(F, 170)
f2 = ImageFont.truetype(F, 120)
texto_con_borde(d, (W // 2, 140), "CLIMB THE", f2, (255, 255, 255), (40, 25, 80), 14)
texto_con_borde(d, (W // 2, 295), "WORM TOWER", f1, (255, 215, 40), (120, 40, 0), 18)
f3 = ImageFont.truetype(F, 64)
texto_con_borde(d, (W // 2, H - 80), "Don't get caught!", f3, (255, 255, 255), (0, 0, 0), 10)
t.save(outdir + "/miniatura-1920x1080.png")

# ---- Ícono 512x512 ----
S = 512
fw, fh = foto.size
# recorte cuadrado alrededor del gusano
cx, cy, lado = int(fw * 0.50), int(fh * 0.55), int(fh * 0.75)
ic = foto.crop((cx - lado // 2, cy - lado // 2, cx + lado // 2, cy + lado // 2)).resize((S, S), Image.LANCZOS)
d = ImageDraw.Draw(ic)
fa = ImageFont.truetype(F, 78)
fb = ImageFont.truetype(F, 96)
texto_con_borde(d, (S // 2, 75), "WORM", fb, (255, 215, 40), (120, 40, 0), 11)
texto_con_borde(d, (S // 2, 440), "TOWER", fb, (255, 215, 40), (120, 40, 0), 11)
texto_con_borde(d, (S // 2, 440 - 0), "", fb, (255, 215, 40), (120, 40, 0), 0)
ic.save(outdir + "/icono-512x512.png")
print("ok")
