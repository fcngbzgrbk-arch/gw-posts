"""Arte com a FOTO EM DESTAQUE (pedido do Maicon 04/12): foto clara em tela cheia,
texto só numa faixa curta embaixo. Modos: 'unica' (1 foto) e 'mosaico' (1 grande + 2 menores).
uso: python3 tools/foto_destaque.py spec.json pasta_saida"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw, ImageEnhance
import arte
DARK=(8,24,18); GREEN=(34,197,94); YEL=(250,204,21); WHITE=(255,255,255)

def grad(W,H,y0,y1,amax=235):
    g=Image.new('L',(1,H),0)
    for y in range(H):
        a=0 if y<y0 else amax if y>=y1 else int(amax*((y-y0)/(y1-y0))**1.3)
        g.putpixel((0,y),a)
    g=g.resize((W,H)); ov=Image.new('RGBA',(W,H),DARK+(0,)); ov.putalpha(g); return ov

def photo(p,W,H,fy):
    im=Image.open(p).convert('RGB')
    im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.05)
    return arte.cover(im,W,H,fy)

def render(spec,W,H,out):
    story=H>1500
    bar=int(H*(0.30 if story else 0.33))
    c=Image.new('RGB',(W,H),DARK)
    fotos=spec['fotos']
    if spec.get('modo')=='mosaico' and len(fotos)>=3:
        gap=8; top=H-bar+60
        bw=int(W*0.62); c.paste(photo(fotos[0],bw,top,spec.get('fy',0.55)),(0,0))
        sh=(top-gap)//2; sw=W-bw-gap
        c.paste(photo(fotos[1],sw,sh,0.5),(bw+gap,0)); c.paste(photo(fotos[2],sw,top-sh-gap,0.5),(bw+gap,sh+gap))
    elif spec.get('modo')=='mosaico_h' and len(fotos)>=3:
        # foto principal deitada em cima (largura toda) + 2 menores embaixo
        gap=8; top=H-bar+60; mh=int(top*0.58)
        c.paste(photo(fotos[0],W,mh,spec.get('fy',0.55)),(0,0))
        sw=(W-gap)//2; sh2=top-mh-gap
        c.paste(photo(fotos[1],sw,sh2,spec.get('fy1',0.4)),(0,mh+gap)); c.paste(photo(fotos[2],W-sw-gap,sh2,spec.get('fy2',0.3)),(sw+gap,mh+gap))
    else:
        c.paste(photo(fotos[0],W,H,spec.get('fy',0.55)),(0,0))
    c=c.convert('RGBA')
    c.alpha_composite(grad(W,H,H-bar-140,H-bar+60))
    d=ImageDraw.Draw(c); M=56
    # logo topo com sombra leve
    lw=int(W*(0.17 if story else 0.15)); lg=arte.LOGO.copy(); lg.thumbnail((lw,lw*2))
    ly=70 if story else 40
    sh=Image.new('RGBA',(lg.width+40,lg.height+40),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([0,0,lg.width+40,lg.height+40],28,fill=(8,24,18,150))
    c.alpha_composite(sh,(W-lg.width-M-20,ly-20)); c.alpha_composite(lg,(W-lg.width-M,ly))
    # selo
    fs=arte.poppins('Bold',30); t=spec['selo']; tw=d.textlength(t,font=fs)
    d.rounded_rectangle([M,ly,M+tw+40,ly+56],28,fill=GREEN); d.text((M+20,ly+9),t,font=fs,fill=DARK)
    # texto
    y=H-bar+(10 if story else 0)
    ft=arte.bebas(96 if story else 92)
    for i,l in enumerate(spec['titulo'].split('\n')):
        cor=YEL if l.startswith('*') else WHITE; l=l.strip('*')
        d.text((M,y),l,font=ft,fill=cor); y+=ft.size*0.95
    y+=14; fsub=arte.poppins('Medium',34 if story else 31)
    for l in arte.wrap(d,spec['sub'],fsub,W-2*M): d.text((M,y),l,font=fsub,fill=(225,235,230)); y+=fsub.size*1.35
    # rodapé
    fy2=H-(130 if story else 96); fr=arte.poppins('Medium',26)
    d.text((M,fy2+22),'Economia média de 80% · Rio Preto e região',font=fr,fill=(200,215,208))
    fw=arte.poppins('Bold',32); w='(17) 99671-7575'; ww=d.textlength(w,font=fw)
    d.rounded_rectangle([W-M-ww-56,fy2,W-M,fy2+70],35,fill=GREEN); d.text((W-M-ww-28,fy2+13),w,font=fw,fill=DARK)
    c.convert('RGB').save(out,quality=92)

if __name__=='__main__':
    s=json.load(open(sys.argv[1])); o=sys.argv[2]
    render(s,1080,1350,os.path.join(o,'arte_feed.jpg')); render(s,1080,1920,os.path.join(o,'arte_story.jpg'))
