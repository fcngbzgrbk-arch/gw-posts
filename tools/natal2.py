"""Arte de NATAL forte (pedido do Maicon 24/12: "faça algo mais forte pro natal, enfeite mais").
Foto da obra no centro + guirlanda de pinheiro com luzes e bolas no topo, faixa vermelha
com guirlanda e laço, árvore de Natal com presentes, neve e flocos, moldura dourada.
uso: python3 tools/natal2.py spec.json pasta_saida   (spec igual ao foto_destaque.py)"""
import sys, os, json, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw, ImageFilter
import arte
from tools.foto_destaque import photo

GOLD = (250, 204, 21); LGOLD = (255, 228, 120); WHITE = (255, 255, 255); GREEN = (34, 197, 94)
DARK = (8, 24, 18); RED = (205, 22, 40); DRED = (110, 6, 18); RED2 = (160, 10, 28)
PINE = [(10, 70, 35), (16, 95, 45), (22, 120, 55), (8, 55, 28), (30, 140, 65)]
BULBS = [(255, 50, 60), (255, 210, 40), (60, 220, 110), (255, 250, 230), (80, 160, 255)]


def L(W, H): return Image.new('RGBA', (W, H), (0, 0, 0, 0))


def garland_path(W, base, sag, swags):
    return [(x, base + sag * abs(math.sin(x / W * math.pi * swags))) for x in range(-20, W + 21, 4)]


def pine(c, path, thick, seed=1, density=9):
    rnd = random.Random(seed)
    W, H = c.size
    sh = L(W, H); sd = ImageDraw.Draw(sh)
    for x, y in path[::3]:
        sd.ellipse([x - thick, y - thick * 0.6 + 10, x + thick, y + thick * 0.9 + 10], fill=(0, 0, 0, 120))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(c)
    for x, y in path:
        for _ in range(density):
            a = rnd.uniform(0, 2 * math.pi); ln = rnd.uniform(thick * 0.35, thick)
            ox = rnd.uniform(-6, 6); oy = rnd.uniform(-thick * 0.3, thick * 0.3)
            x0, y0 = x + ox, y + oy
            d.line([(x0, y0), (x0 + ln * math.cos(a), y0 + ln * math.sin(a) * 0.8)], fill=rnd.choice(PINE), width=rnd.choice([2, 3, 3, 4]))


def bulbs_on(c, path, n, r, seed=5, skip=None):
    W, H = c.size
    rnd = random.Random(seed)
    g = L(W, H); gd = ImageDraw.Draw(g)
    spots = []
    for k in range(n):
        x, y = path[int((k + 0.5) / n * (len(path) - 1))]
        y += rnd.uniform(-r, r)
        if skip and abs(x - skip) < 90: continue
        col = BULBS[k % len(BULBS)]; spots.append((x, y, col))
        gd.ellipse([x - r * 3.2, y - r * 3.2, x + r * 3.2, y + r * 3.2], fill=col + (150,))
    c.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * 1.5)))
    d = ImageDraw.Draw(c)
    for x, y, col in spots:
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        d.ellipse([x - r * 0.45, y - r * 0.55, x, y - r * 0.1], fill=WHITE)


def ball(c, x, top, length, R, col, string=True):
    d = ImageDraw.Draw(c); W, H = c.size
    if string: d.line([(x, top), (x, top + length)], fill=GOLD, width=3)
    cy = top + length + R
    s = L(W, H); ImageDraw.Draw(s).ellipse([x - R + 8, cy - R + 12, x + R + 8, cy + R + 12], fill=(0, 0, 0, 120))
    c.alpha_composite(s.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([x - R * 0.3, cy - R - R * 0.28, x + R * 0.3, cy - R + 4], 4, fill=GOLD)
    dark = tuple(int(v * 0.5) for v in col)
    for i in range(int(R), 0, -1):
        f = i / R; cc = tuple(int(dark[j] + (col[j] - dark[j]) * (1 - f) ** 0.5) for j in range(3))
        o = -R * 0.3 * (1 - f)
        d.ellipse([x + o - i, cy + o - i, x + o + i, cy + o + i], fill=cc)
    d.arc([x - R * 0.85, cy - R * 0.35, x + R * 0.85, cy + R * 0.3], 0, 180, fill=GOLD, width=4)
    d.arc([x - R * 0.85, cy - R * 0.05, x + R * 0.85, cy + R * 0.6], 0, 180, fill=LGOLD, width=2)
    d.ellipse([x - R * 0.55, cy - R * 0.65, x - R * 0.2, cy - R * 0.3], fill=(255, 255, 255))


def star(d, x, y, s, col, pts=5, inner=0.42, rot=-math.pi / 2):
    p = []
    for i in range(pts * 2):
        a = rot + i * math.pi / pts; rr = s if i % 2 == 0 else s * inner
        p.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(p, fill=col)


def flake(d, x, y, s, col):
    for k in range(6):
        a = k * math.pi / 3; ex, ey = x + s * math.cos(a), y + s * math.sin(a)
        d.line([(x, y), (ex, ey)], fill=col, width=3)
        for f in (0.55,):
            mx, my = x + s * f * math.cos(a), y + s * f * math.sin(a)
            for b in (-0.6, 0.6):
                d.line([(mx, my), (mx + s * 0.3 * math.cos(a + b), my + s * 0.3 * math.sin(a + b))], fill=col, width=2)


def snow(c, n, y1, seed=11):
    W, H = c.size; rnd = random.Random(seed)
    s = L(W, H); d = ImageDraw.Draw(s)
    for _ in range(n):
        x = rnd.randint(0, W); y = rnd.randint(0, y1); r = rnd.choice([2, 3, 3, 4, 5, 6])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rnd.randint(130, 230)))
    c.alpha_composite(s.filter(ImageFilter.GaussianBlur(0.9)))
    d = ImageDraw.Draw(c)
    for _ in range(9):
        flake(d, rnd.randint(40, W - 40), rnd.randint(int(y1 * 0.25), y1 - 40), rnd.choice([12, 16, 20]), (255, 255, 255))


def tree(c, cx, base, h):
    d = ImageDraw.Draw(c); W, H = c.size
    w = h * 0.72
    d.rectangle([cx - w * 0.08, base - h * 0.1, cx + w * 0.08, base], fill=(100, 60, 30))
    tiers = 4
    for t in range(tiers):
        tb = base - h * 0.08 - t * h * 0.2; tt = tb - h * 0.36; tw = w * (1 - t * 0.2) / 2
        d.polygon([(cx - tw, tb), (cx + tw, tb), (cx, tt)], fill=PINE[1 + (t % 2)])
        d.polygon([(cx - tw, tb), (cx, tb), (cx, tt)], fill=PINE[0])
    # festão dourado + bolinhas + luzes
    rnd = random.Random(4)
    for t in range(tiers):
        tb = base - h * 0.08 - t * h * 0.2 - 6; tw = w * (1 - t * 0.2) / 2 * 0.86
        pts = [(cx - tw + i, tb - 18 * math.sin(i / (2 * tw) * math.pi)) for i in range(0, int(2 * tw), 6)]
        d.line(pts, fill=GOLD, width=4)
        for k in range(4 - t // 2):
            x = cx - tw + (k + 0.5) * 2 * tw / (4 - t // 2); y = tb - rnd.uniform(28, 55)
            col = [RED, GOLD, (60, 130, 255), WHITE][(k + t) % 4]
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=col); d.ellipse([x - 5, y - 6, x - 1, y - 2], fill=WHITE)
    top = base - h * 0.08 - (tiers - 1) * h * 0.2 - h * 0.36
    g = L(W, H); star(ImageDraw.Draw(g), cx, top - 4, 46, (255, 230, 120, 200))
    c.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)))
    star(ImageDraw.Draw(c), cx, top - 4, 30, GOLD)


def gift(c, x, y, w, h, col, rib):
    d = ImageDraw.Draw(c)
    d.rectangle([x, y, x + w, y + h], fill=col)
    d.rectangle([x - 5, y - h * 0.22, x + w + 5, y], fill=tuple(min(255, v + 25) for v in col))
    d.rectangle([x + w / 2 - 7, y - h * 0.22, x + w / 2 + 7, y + h], fill=rib)
    d.ellipse([x + w / 2 - 26, y - h * 0.22 - 22, x + w / 2 - 2, y - h * 0.22 + 2], outline=rib, width=6)
    d.ellipse([x + w / 2 + 2, y - h * 0.22 - 22, x + w / 2 + 26, y - h * 0.22 + 2], outline=rib, width=6)


def bow(c, bx, by, s):
    d = ImageDraw.Draw(c)
    for sg in (-1, 1):
        d.polygon([(bx, by), (bx + sg * s * 1.5, by - s), (bx + sg * s * 1.7, by + s * 0.2), (bx + sg * s * 1.3, by + s * 0.9)], fill=DRED)
        d.polygon([(bx, by), (bx + sg * s * 1.2, by - s * 0.7), (bx + sg * s * 1.3, by + s * 0.6)], fill=RED)
        d.polygon([(bx + sg * 6, by + 6), (bx + sg * s * 0.9, by + s * 2.1), (bx + sg * s * 0.5, by + s * 1.9), (bx + sg * s * 0.3, by + s * 2.3)], fill=RED)
    d.ellipse([bx - s * 0.38, by - s * 0.38, bx + s * 0.38, by + s * 0.38], fill=RED2, outline=GOLD, width=3)


def render(spec, W, H, out):
    story = H > 1500
    bar = int(H * (0.33 if story else 0.37))
    by = H - bar
    c = Image.new('RGB', (W, H), DRED)
    c.paste(photo(spec['fotos'][0], W, by + 60, spec.get('fy', 0.55)), (0, 0))
    c = c.convert('RGBA')
    # topo levemente escuro (luzes brilham mais)
    g = Image.new('L', (1, H), 0)
    for y in range(int(H * 0.25)): g.putpixel((0, y), int(170 * (1 - y / (H * 0.25)) ** 1.4))
    ov = Image.new('RGBA', (W, H), (25, 4, 8, 0)); ov.putalpha(g.resize((W, H))); c.alpha_composite(ov)
    # faixa vermelha (gradiente)
    band = Image.new('RGBA', (W, bar + 60))
    bd = ImageDraw.Draw(band)
    for y in range(bar + 60):
        t = y / (bar + 60); col = tuple(int(RED2[j] * (1 - t) + DRED[j] * t) for j in range(3))
        bd.line([(0, y), (W, y)], fill=col + (255,))
    c.alpha_composite(band, (0, by))
    # brilho e estrelinhas na faixa
    rnd = random.Random(9); d = ImageDraw.Draw(c)
    for _ in range(22):
        x = rnd.randint(int(W * 0.68), W - 30); y = rnd.randint(by + 60, H - (230 if story else 190))
        star(d, x, y, rnd.choice([3, 4, 5]), (255, 200, 200, 255), pts=4, inner=0.3)
    snow(c, 120 if story else 95, by)
    top0 = 150 if story else 0
    # bolas penduradas atrás da guirlanda
    xs = [0.10, 0.22, 0.36, 0.50, 0.64]
    lens = [70, 150, 95, 175, 60] if story else [55, 120, 75, 140, 48]
    cols = [RED, GOLD, (30, 150, 80), RED, GOLD]
    Rs = [36, 30, 26, 38, 24]
    for x, ln, col, R in zip(xs, lens, cols, Rs):
        ball(c, int(x * W), top0 + 30, ln, R, col)
    # guirlanda do topo + luzes
    p = garland_path(W, top0 + 18, 48, 3)
    pine(c, p, 46, seed=2)
    bulbs_on(c, p, 18, 10)
    for i, (x, y) in enumerate(p[::max(1, len(p) // 7)][1:-1]):
        ImageDraw.Draw(c).ellipse([x - 11, y - 11, x + 11, y + 11], fill=[RED, GOLD][i % 2])
    # logo
    M = 56
    lw = int(W * (0.16 if story else 0.145)); lg = arte.LOGO.copy(); lg.thumbnail((lw, lw * 2))
    ly = top0 + (175 if story else 150); lx = W - lg.width - M
    s = Image.new('RGBA', (lg.width + 40, lg.height + 40), (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle([0, 0, lg.width + 40, lg.height + 40], 28, fill=(60, 6, 14, 200), outline=GOLD, width=4)
    c.alpha_composite(s, (lx - 20, ly - 20)); c.alpha_composite(lg, (lx, ly))
    # selo
    d = ImageDraw.Draw(c)
    fs = arte.poppins('Bold', 30); t = spec['selo']; tw = d.textlength(t, font=fs)
    sy = ly + (lg.height - 58) // 2 + 60
    d.rounded_rectangle([M, sy, M + tw + 80, sy + 60], 30, fill=RED, outline=GOLD, width=4)
    star(d, M + 30, sy + 31, 15, GOLD)
    d.text((M + 52, sy + 11), t, font=fs, fill=WHITE)
    # guirlanda da faixa + laço
    p2 = [(x, by + 8 * math.sin(x / 70)) for x in range(-20, W + 21, 4)]
    pine(c, p2, 38, seed=8, density=8)
    bulbs_on(c, p2, 14, 9, seed=3, skip=W // 2)
    for i, (x, y) in enumerate(p2[::38][1:]):
        ball(c, int(x), int(y) - 4, 0, 15, [GOLD, RED, WHITE][i % 3], string=False)
    bow(c, W // 2, by + 2, 44)
    # árvore + presentes (à direita, dentro da faixa)
    tx = W - 175; tb = H - (175 if story else 128)
    th = 300 if story else 265
    tree(c, tx, tb, th)
    gift(c, tx - 150, tb - 62, 78, 62, (30, 140, 70), GOLD)
    gift(c, tx + 70, tb - 50, 66, 50, GOLD, RED)
    gift(c, tx - 75, tb - 40, 56, 40, WHITE, RED)
    # texto
    d = ImageDraw.Draw(c)
    y = by + (100 if story else 72)
    lines = spec['titulo'].split('\n')
    ft1 = arte.bebas(150 if story else 132); ft2 = arte.bebas(78 if story else 70)
    for i, l in enumerate(lines):
        hi = l.startswith('*'); l = l.strip('*'); f = ft1 if i == 0 else ft2
        d.text((M + 4, y + 5), l.upper(), font=f, fill=(40, 0, 6)); d.text((M, y), l.upper(), font=f, fill=GOLD if hi else WHITE)
        y += f.size * 0.93
    y += 10
    fsub = arte.poppins('Medium', 30 if story else 26)
    for l in arte.wrap(d, spec['sub'], fsub, W - 2 * M - 300): d.text((M, y), l, font=fsub, fill=(255, 232, 232)); y += fsub.size * 1.35
    # rodapé
    fy2 = H - (130 if story else 92); fr = arte.poppins('Medium', 22)
    fw = arte.poppins('Bold', 32); w = '(17) 99671-7575'; ww = d.textlength(w, font=fw)
    d.rounded_rectangle([M, fy2, M + ww + 56, fy2 + 70], 35, fill=GREEN, outline=GOLD, width=3)
    d.text((M + 28, fy2 + 13), w, font=fw, fill=DARK)
    d.text((M + ww + 80, fy2 + 24), 'Economia média de 80% · Rio Preto e região', font=fr, fill=(255, 220, 220))
    # moldura dourada
    d.rectangle([10, 10, W - 11, H - 11], outline=GOLD, width=5)
    d.rectangle([20, 20, W - 21, H - 21], outline=(255, 235, 160, 140), width=1)
    c.convert('RGB').save(out, quality=92)


if __name__ == '__main__':
    s = json.load(open(sys.argv[1])); o = sys.argv[2]
    render(s, 1080, 1350, os.path.join(o, 'arte_feed.jpg')); render(s, 1080, 1920, os.path.join(o, 'arte_story.jpg'))
