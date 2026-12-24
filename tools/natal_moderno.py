"""Arte de NATAL moderna (pedido do Maicon 24/12: "não ficou moderno").
HTML/CSS renderizado com Playwright: fundo esmeralda escuro com luzes desfocadas (bokeh),
foto da obra em card arredondado com borda dourada, bolas minimalistas penduradas por fios finos,
título enorme FELIZ (branco) NATAL (dourado em degradê) e rodapé com WhatsApp.
uso: python3 tools/natal_moderno.py spec.json pasta_saida   (spec igual ao foto_destaque.py)"""
import sys, os, json, random, base64
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(ROOT, 'assets', 'fonts')


def font(n):
    return 'data:font/ttf;base64,' + base64.b64encode(open(os.path.join(FD, n), 'rb').read()).decode()


def b64(p):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()


def html(spec, W, H):
    story = H > 1500
    foto = spec['fotos'][0]; foto = foto if os.path.isabs(foto) else os.path.join(ROOT, foto)
    logo = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(ROOT, 'assets', 'logo_branco.png'), 'rb').read()).decode()
    rnd = random.Random(7)
    bokeh = ''
    for _ in range(26 if story else 20):
        s = rnd.choice([30, 44, 60, 80, 100]); x = rnd.randint(-30, W); y = rnd.randint(-30, int(H * 0.95))
        col = rnd.choice(['255,196,64', '255,60,70', '255,230,160', '60,210,120'])
        bokeh += f'<i class="bk" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:radial-gradient(circle,rgba({col},1),rgba({col},0) 70%);opacity:{rnd.uniform(.25, .6):.2f}"></i>'
    card_top = 300 if story else 150
    card_h = 900 if story else 660
    orn = ''
    # bolas penduradas: (x, comprimento do fio, raio, estilo)
    for x, ln, r, k in [(150, card_top + 60, 46, 'r'), (290, card_top - 10, 30, 'g'), (430, card_top + 120, 38, 'w'),
                        (W - 330, card_top + 30, 34, 'g'), (W - 420, card_top + 110, 44, 'r'), (W - 90, card_top - 40, 26, 'w')]:
        orn += f'<div class="orn" style="left:{x}px"><span class="fio" style="height:{ln}px"></span><span class="cap"></span><span class="ball {k}" style="width:{2*r}px;height:{2*r}px"></span></div>'
    spark = ''
    for x, y, s in [(110, card_top + card_h - 30, 34), (W - 120, card_top + card_h + 40, 26), (W - 380, card_top + 40, 22), (500, card_top - 60, 18)]:
        spark += f'<svg class="sp" style="left:{x-s}px;top:{y-s}px" width="{2*s}" height="{2*s}" viewBox="-10 -10 20 20"><path d="M0-10C1-2 2-1 10 0C2 1 1 2 0 10C-1 2-2 1-10 0C-2-1-1-2 0-10Z" fill="#FFE27A"/></svg>'
    t1, t2 = (spec['titulo'].split('\n') + [''])[:2]
    t2 = t2.strip('*')
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Bebas;src:url({font('BebasNeue-Regular.ttf')})}}
@font-face{{font-family:Pop;font-weight:500;src:url({font('Poppins-Medium.ttf')})}}
@font-face{{font-family:Pop;font-weight:700;src:url({font('Poppins-Bold.ttf')})}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Pop;color:#fff;
 background:radial-gradient(900px 700px at 85% 8%,rgba(200,20,40,.55),transparent 60%),
 radial-gradient(800px 800px at 0% 100%,rgba(200,20,40,.35),transparent 60%),
 linear-gradient(180deg,#05301d 0%,#03170e 100%);position:relative}}
.bk{{position:absolute;border-radius:50%;filter:blur(1px);mix-blend-mode:screen}}
.card{{position:absolute;left:56px;right:56px;top:{card_top}px;height:{card_h}px;border-radius:40px;overflow:hidden;
 box-shadow:0 30px 80px rgba(0,0,0,.55),0 0 0 3px rgba(250,204,21,.85),0 0 0 10px rgba(250,204,21,.12)}}
.card img{{width:100%;height:100%;object-fit:cover;object-position:50% {int(spec.get('fy',0.55)*100)}%}}
.card:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),transparent 25%,transparent 70%,rgba(3,23,14,.55))}}
.orn{{position:absolute;top:0;display:flex;flex-direction:column;align-items:center;transform:translateX(-50%);z-index:3}}
.fio{{width:2px;background:linear-gradient(#FACC15,#f5d76e)}}
.cap{{width:16px;height:12px;border-radius:3px;background:linear-gradient(90deg,#b8860b,#FFE27A,#b8860b);margin-bottom:-3px}}
.ball{{border-radius:50%;box-shadow:0 14px 30px rgba(0,0,0,.45)}}
.ball.r{{background:radial-gradient(circle at 32% 28%,#fff 0 6%,#ff5a66 10%,#d0102a 45%,#6d0612 100%)}}
.ball.g{{background:radial-gradient(circle at 32% 28%,#fff 0 6%,#ffe68a 12%,#e0a800 50%,#7a5200 100%)}}
.ball.w{{background:radial-gradient(circle at 32% 28%,#fff 0 10%,rgba(255,255,255,.55) 30%,rgba(255,255,255,.12) 70%);
 border:2px solid rgba(255,255,255,.7);backdrop-filter:blur(6px)}}
.sp{{position:absolute;z-index:4;filter:drop-shadow(0 0 10px rgba(255,220,120,.9))}}
.top{{position:absolute;left:56px;right:56px;top:{card_top - 100}px;display:flex;justify-content:space-between;align-items:center;z-index:5}}
.selo{{background:#D0102A;border-radius:40px;padding:12px 26px;font-weight:700;font-size:26px;letter-spacing:3px;box-shadow:0 8px 24px rgba(208,16,42,.5)}}
.logo{{position:absolute;right:86px;top:{card_top + 30}px;z-index:5;padding:18px 20px;border-radius:26px;
 background:rgba(3,23,14,.55);backdrop-filter:blur(10px);border:1.5px solid rgba(255,255,255,.25)}}
.logo img{{width:{140 if story else 120}px;display:block}}
.txt{{position:absolute;left:56px;right:56px;top:{card_top + card_h + (70 if story else 40)}px;z-index:5}}
.h1{{font-family:Bebas;line-height:.82;font-size:{262 if story else 250}px;letter-spacing:2px}}
.h1 .a{{color:#fff}}
.h1 .b{{background:linear-gradient(180deg,#FFF1B0 0%,#FACC15 45%,#C98A00 100%);-webkit-background-clip:text;color:transparent;
 filter:drop-shadow(0 0 24px rgba(250,204,21,.35))}}
.h2{{margin-top:{18 if story else 12}px;font-weight:700;font-size:{30 if story else 26}px;letter-spacing:8px;color:#FACC15}}
.sub{{margin-top:{20 if story else 12}px;font-weight:500;font-size:{32 if story else 26}px;line-height:1.4;color:rgba(255,255,255,.86);max-width:{900 if story else 920}px}}
.foot{{position:absolute;left:56px;right:56px;bottom:{150 if story else 48}px;display:flex;justify-content:space-between;align-items:center;z-index:5}}
.foot span{{font-size:22px;color:rgba(255,255,255,.7)}}
.wa{{background:#22C55E;color:#08180F;font-weight:700;font-size:30px;border-radius:40px;padding:12px 30px;box-shadow:0 8px 28px rgba(34,197,94,.45)}}
.line{{position:absolute;left:56px;right:56px;top:{card_top + card_h + (40 if story else 18)}px;height:2px;background:linear-gradient(90deg,#FACC15,rgba(250,204,21,0));z-index:5;display:none}}
</style></head><body>
{bokeh}
<div class="card"><img src="{b64(foto)}"></div>
{orn}{spark}
<div class="logo"><img src="{logo}"></div>
<div class="selo" style="position:absolute;left:86px;top:{card_top + card_h - 90}px;z-index:5">✦ {spec["selo"]}</div>
<div class="txt"><div class="h1"><span class="a">FELIZ </span><span class="b">NATAL</span></div>
<div class="h2">{t2.upper()}</div><div class="sub">{spec['sub']}</div></div>
<div class="foot"><div class="wa">(17) 99671-7575</div><span>Economia média de 80% · Rio Preto e região</span></div>
</body></html>'''


def render(spec, outdir):
    with sync_playwright() as p:
        b = p.chromium.launch()
        for W, H, name in [(1080, 1350, 'arte_feed.jpg'), (1080, 1920, 'arte_story.jpg')]:
            pg = b.new_page(viewport={'width': W, 'height': H})
            pg.set_content(html(spec, W, H)); pg.wait_for_timeout(400)
            pg.screenshot(path=os.path.join(outdir, name), type='jpeg', quality=92)
        b.close()


if __name__ == '__main__':
    render(json.load(open(sys.argv[1])), sys.argv[2])
