"""Arte de NATAL (pedido do Maicon 24/12: "enfeita mais com as cores de natal").
Base = modelo foto em destaque (foto clara, texto na faixa de baixo) + enfeites:
varal de luzes no topo, bolas penduradas, brilhos dourados, faixa vermelha/dourada
e selo vermelho. Destaque do título em dourado.
uso: python3 tools/natal.py spec.json pasta_saida   (spec igual ao foto_destaque.py)"""
import sys, os, json, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw, ImageFilter
import arte
from tools.foto_destaque import photo

DARK = (8, 24, 18); GREEN = (34, 197, 94); GOLD = (250, 204, 21); WHITE = (255, 255, 255)
RED = (200, 30, 45); DRED = (120, 12, 24); XGREEN = (14, 90, 48)
BULBS = [(235, 40, 50), (250, 204, 21), (40, 200, 90), (255, 245, 220)]


def grad(W, H, y0, y1, col, amax=240):
    g = Image.new('L', (1, H), 0)
    for y in range(H):
        a = 0 if y < y0 else amax if y >= y1 else int(amax * ((y - y0) / (y1 - y0)) ** 1.3)
        g.putpixel((0, y), a)
    ov = Image.new('RGBA', (W, H), col + (0,)); ov.putalpha(g.resize((W, H))); return ov


def top_shade(W, H, h):
    g = Image.new('L', (1, H), 0)
    for y in range(h): g.putpixel((0, y), int(150 * (1 - y / h) ** 1.6))
    ov = Image.new('RGBA', (W, H), (10, 4, 6, 0)); ov.putalpha(g.resize((W, H))); return ov


def glow_layer(W, H):
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))


def lights(c, W, y0, sag, n, r, seed=3):
    """Varal de luzes em curva (duas ondas) atravessando o topo."""
    glow = glow_layer(*c.size); gd = ImageDraw.Draw(glow)
    d = ImageDraw.Draw(c)
    pts = []
    for i in range(0, W + 1, 6):
        t = i / W
        pts.append((i, y0 + sag * abs(math.sin(t * math.pi * 2))))
    d.line(pts, fill=(25, 40, 30), width=4)
    for k in range(n):
        t = (k + 0.5) / n; x = t * W; y = y0 + sag * abs(math.sin(t * math.pi * 2))
        col = BULBS[k % len(BULBS)]
        gd.ellipse([x - r * 3, y - r * 1.2, x + r * 3, y + r * 4.8], fill=col + (120,))
        # soquete + lâmpada
        d.rectangle([x - r * 0.55, y, x + r * 0.55, y + r * 0.9], fill=(30, 45, 35))
        d.ellipse([x - r, y + r * 0.7, x + r, y + r * 3.1], fill=col)
        d.ellipse([x - r * 0.45, y + r * 1.0, x - r * 0.05, y + r * 1.7], fill=(255, 255, 255, 200))
    glow = glow.filter(ImageFilter.GaussianBlur(r * 1.6))
    c.alpha_composite(glow)
    # redesenha lâmpadas por cima do brilho
    for k in range(n):
        t = (k + 0.5) / n; x = t * W; y = y0 + sag * abs(math.sin(t * math.pi * 2))
        col = BULBS[k % len(BULBS)]
        d.rectangle([x - r * 0.55, y, x + r * 0.55, y + r * 0.9], fill=(30, 45, 35))
        d.ellipse([x - r, y + r * 0.7, x + r, y + r * 3.1], fill=col)
        d.ellipse([x - r * 0.45, y + r * 1.0, x - r * 0.05, y + r * 1.7], fill=(255, 255, 255))


def ornament(c, x, top, length, R, col):
    d = ImageDraw.Draw(c)
    d.line([(x, top), (x, top + length)], fill=GOLD, width=3)
    cy = top + length + R
    sh = glow_layer(*c.size); ImageDraw.Draw(sh).ellipse([x - R + 6, cy - R + 10, x + R + 6, cy + R + 10], fill=(0, 0, 0, 110))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d.rounded_rectangle([x - R * 0.32, top + length - 4, x + R * 0.32, top + length + R * 0.28], 4, fill=GOLD)
    dark = tuple(int(v * 0.6) for v in col)
    for i in range(int(R), 0, -1):  # bola com volume
        f = i / R; cc = tuple(int(dark[j] + (col[j] - dark[j]) * (1 - f) ** 0.6) for j in range(3))
        ox = -R * 0.25 * (1 - f); oy = -R * 0.25 * (1 - f)
        d.ellipse([x + ox - i, cy + oy - i, x + ox + i, cy + oy + i], fill=cc)
    d.arc([x - R * 0.8, cy - R * 0.25, x + R * 0.8, cy + R * 0.35], 0, 180, fill=GOLD, width=3)
    d.ellipse([x - R * 0.5, cy - R * 0.6, x - R * 0.2, cy - R * 0.3], fill=(255, 255, 255, 220))


def star(d, x, y, s, col):
    p = []
    for i in range(8):
        a = i * math.pi / 4; rr = s if i % 2 == 0 else s * 0.28
        p.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(p, fill=col)


def sparkles(c, W, area_h, n, seed=7):
    rnd = random.Random(seed)
    glow = glow_layer(*c.size); gd = ImageDraw.Draw(glow)
    d = ImageDraw.Draw(c)
    for _ in range(n):
        x = rnd.randint(30, W - 30); y = rnd.randint(int(area_h * 0.15), area_h)
        s = rnd.choice([6, 8, 10, 14])
        gd.ellipse([x - s * 2, y - s * 2, x + s * 2, y + s * 2], fill=(255, 230, 150, 90))
        star(d, x, y, s, (255, 236, 170))
    c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(6)))


def snow(c, W, H, n, seed=11):
    rnd = random.Random(seed)
    lay = glow_layer(W, H); d = ImageDraw.Draw(lay)
    for _ in range(n):
        x = rnd.randint(0, W); y = rnd.randint(0, H); r = rnd.choice([2, 2, 3, 4, 5])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rnd.randint(110, 200)))
    c.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))


def holly(c, x, y, s):
    d = ImageDraw.Draw(c)
    for ang in (-35, 35):
        a = math.radians(ang - 90)
        ex, ey = x + s * 1.9 * math.cos(a) * (1 if ang > 0 else 1), y + s * 1.9 * math.sin(a)
        d.polygon([(x, y), ((x + ex) / 2 + s * 0.45 * math.sin(a), (y + ey) / 2 - s * 0.45 * math.cos(a)), (ex, ey),
                   ((x + ex) / 2 - s * 0.45 * math.sin(a), (y + ey) / 2 + s * 0.45 * math.cos(a))], fill=(24, 130, 60))
    for dx, dy in ((-s * 0.35, s * 0.1), (s * 0.35, s * 0.1), (0, -s * 0.3)):
        d.ellipse([x + dx - s * 0.32, y + dy - s * 0.32, x + dx + s * 0.32, y + dy + s * 0.32], fill=RED)


def render(spec, W, H, out):
    story = H > 1500
    bar = int(H * (0.31 if story else 0.34))
    c = Image.new('RGB', (W, H), DARK)
    c.paste(photo(spec['fotos'][0], W, H, spec.get('fy', 0.55)), (0, 0))
    c = c.convert('RGBA')
    c.alpha_composite(top_shade(W, H, int(H * 0.22)))
    snow(c, W, H - bar, 70 if story else 55)
    # faixa de baixo: verde-natal escuro
    c.alpha_composite(grad(W, H, H - bar - 150, H - bar + 50, (6, 34, 20), 245))
    sparkles(c, W, int(H * 0.30), 9)
    # varal de luzes
    ly0 = 150 if story else 0
    lights(c, W, ly0 - 6, 70 if story else 62, 13, 12 if story else 11)
    # bolas penduradas (lado esquerdo, abaixo do selo; e entre selo e logo)
    M = 56
    ornament(c, M + 380, ly0 + 40, 70 if story else 55, 30, RED)
    ornament(c, M + 470, ly0 + 50, 120 if story else 95, 24, GOLD)
    ornament(c, M + 555, ly0 + 35, 60 if story else 45, 20, (30, 150, 80))
    d = ImageDraw.Draw(c)
    # logo
    lw = int(W * (0.17 if story else 0.15)); lg = arte.LOGO.copy(); lg.thumbnail((lw, lw * 2))
    ly = (230 if story else 96)
    sh = Image.new('RGBA', (lg.width + 40, lg.height + 40), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([0, 0, lg.width + 40, lg.height + 40], 28, fill=(8, 24, 18, 170), outline=GOLD, width=3)
    c.alpha_composite(sh, (W - lg.width - M - 20, ly - 20)); c.alpha_composite(lg, (W - lg.width - M, ly))
    holly(c, W - M - 14, ly - 14, 22)
    # selo vermelho com borda dourada
    fs = arte.poppins('Bold', 30); t = spec['selo']; tw = d.textlength(t, font=fs)
    sy = ly
    d.rounded_rectangle([M, sy, M + tw + 76, sy + 58], 29, fill=RED, outline=GOLD, width=3)
    star(d, M + 26, sy + 29, 13, GOLD)
    d.text((M + 48, sy + 10), t, font=fs, fill=WHITE)
    # fita vermelha + filete dourado no topo da faixa de texto
    fy_ = H - bar - 40
    d.rectangle([0, fy_, W, fy_ + 12], fill=RED); d.rectangle([0, fy_ + 12, W, fy_ + 16], fill=GOLD)
    d.rectangle([0, fy_ - 4, W, fy_], fill=GOLD)
    # laço no meio da fita
    bx, by = W - 150, fy_ + 7
    d.polygon([(bx, by), (bx - 52, by - 30), (bx - 52, by + 30)], fill=DRED)
    d.polygon([(bx, by), (bx + 52, by - 30), (bx + 52, by + 30)], fill=DRED)
    d.polygon([(bx, by), (bx - 40, by - 22), (bx - 40, by + 22)], fill=RED)
    d.polygon([(bx, by), (bx + 40, by - 22), (bx + 40, by + 22)], fill=RED)
    d.polygon([(bx - 6, by + 6), (bx - 30, by + 58), (bx - 14, by + 52), (bx - 4, by + 64)], fill=RED)
    d.polygon([(bx + 6, by + 6), (bx + 30, by + 58), (bx + 14, by + 52), (bx + 4, by + 64)], fill=RED)
    d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=GOLD)
    # texto
    y = H - bar + (30 if story else 14)
    ft = arte.bebas(100 if story else 94)
    for l in spec['titulo'].split('\n'):
        cor = GOLD if l.startswith('*') else WHITE; l = l.strip('*')
        d.text((M + 3, y + 4), l, font=ft, fill=(0, 0, 0)); d.text((M, y), l, font=ft, fill=cor)
        y += ft.size * 0.95
    y += 12; fsub = arte.poppins('Medium', 34 if story else 30)
    for l in arte.wrap(d, spec['sub'], fsub, W - 2 * M): d.text((M, y), l, font=fsub, fill=(232, 240, 235)); y += fsub.size * 1.35
    # rodapé
    fy2 = H - (130 if story else 92); fr = arte.poppins('Medium', 25)
    d.text((M, fy2 + 22), 'Economia média de 80% · Rio Preto e região', font=fr, fill=(205, 220, 210))
    fw = arte.poppins('Bold', 32); w = '(17) 99671-7575'; ww = d.textlength(w, font=fw)
    d.rounded_rectangle([W - M - ww - 56, fy2, W - M, fy2 + 70], 35, fill=GREEN, outline=GOLD, width=3)
    d.text((W - M - ww - 28, fy2 + 13), w, font=fw, fill=DARK)
    c.convert('RGB').save(out, quality=92)


if __name__ == '__main__':
    s = json.load(open(sys.argv[1])); o = sys.argv[2]
    render(s, 1080, 1350, os.path.join(o, 'arte_feed.jpg')); render(s, 1080, 1920, os.path.join(o, 'arte_story.jpg'))
