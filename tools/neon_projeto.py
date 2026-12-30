"""Arte neon 'projeto personalizado': telhado (drone) + projeto das placas + estudo de sol/sombra.
uso: python3 tools/neon_projeto.py pasta_saida"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import arte
BG1=(4,14,10); BG2=(9,30,22); GREEN=(34,197,94); NEON=(57,255,140); YEL=(250,204,21); WHITE=(255,255,255); SOFT=(200,220,210)

def bg(W,H):
    c=Image.new('RGB',(W,H),BG1); d=ImageDraw.Draw(c)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(BG1[i]+(BG2[i]-BG1[i])*(1-abs(t-0.45)*1.6 if abs(t-0.45)<0.62 else 0)) for i in range(3)))
    g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
    for x in range(0,W,60): gd.line([(x,0),(x,H)],fill=(57,255,140,10))
    for y in range(0,H,60): gd.line([(0,y),(W,y)],fill=(57,255,140,10))
    c=c.convert('RGBA'); c.alpha_composite(g)
    # brilho difuso
    b=Image.new('RGBA',(W,H),(0,0,0,0)); bd=ImageDraw.Draw(b)
    bd.ellipse([W*0.55,-H*0.1,W*1.3,H*0.35],fill=(34,197,94,60)); bd.ellipse([-W*0.3,H*0.7,W*0.4,H*1.1],fill=(250,204,21,28))
    c.alpha_composite(b.filter(ImageFilter.GaussianBlur(160)))
    return c

def neon_box(c,box,r=26,color=NEON,w=4):
    W,H=c.size; L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle(box,r,outline=color+(255,),width=w+8)
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(22)))
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(9)))
    L2=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L2).rounded_rectangle(box,r,outline=(220,255,235,255),width=w-1)
    c.alpha_composite(L2)

def panel(c,path,box,fy=0.5,r=26):
    x0,y0,x1,y1=box; w,h=x1-x0,y1-y0
    im=Image.open(path).convert('RGB'); im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.1)).enhance(1.05)
    im=arte.cover(im,w,h,fy).convert('RGBA')
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w-1,h-1],r,fill=255)
    c.paste(im,(x0,y0),m)
    neon_box(c,box,r)

def chip(c,xy,num,txt):
    d=ImageDraw.Draw(c); fn=arte.bebas(40); ft=arte.poppins('Bold',22)
    x,y=xy; tw=d.textlength(txt,font=ft); nw=d.textlength(num,font=fn)
    d.rounded_rectangle([x,y,x+nw+tw+58,y+52],26,fill=(4,14,10,225),outline=NEON+(255,),width=2)
    d.text((x+18,y+6),num,font=fn,fill=YEL); d.text((x+nw+38,y+13),txt,font=ft,fill=WHITE)

def glow_text(c,xy,t,f,fill,glow):
    W,H=c.size; L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).text(xy,t,font=f,fill=glow+(255,))
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(14))); ImageDraw.Draw(c).text(xy,t,font=f,fill=fill)

def render(W,H,out,P):
    story=H>1500; c=bg(W,H); d=ImageDraw.Draw(c); M=40
    top=90 if story else 44
    lg=arte.LOGO.copy(); lg.thumbnail((150,150)); c.alpha_composite(lg,(W-lg.width-M,top-6))
    fs=arte.poppins('Bold',24); t='PROJETO PERSONALIZADO'; tw=d.textlength(t,font=fs)
    d.rounded_rectangle([M,top,M+tw+40,top+48],24,outline=NEON,width=2,fill=(4,14,10)); d.text((M+20,top+9),t,font=fs,fill=NEON)
    y=top+(90 if story else 74); ft=arte.bebas(112 if story else 100)
    d.text((M,y),'CADA TELHADO TEM',font=ft,fill=WHITE); y+=int(ft.size*0.92)
    glow_text(c,(M,y),'A SUA GERAÇÃO',ft,YEL,(250,170,0)); y+=int(ft.size+(34 if story else 22))
    if story:
        b1=[M,y,W-M,y+520]; panel(c,P['drone'],b1,0.5); chip(c,(M+20,b1[3]-72),'01','O TELHADO DO CLIENTE'); y=b1[3]+34
        hw=(W-2*M-30)//2; b2=[M,y,M+hw,y+460]; b3=[M+hw+30,y,W-M,y+460]
        panel(c,P['layout'],b2,0.5,22); panel(c,P['heat'],b3,0.5,22)
        chip(c,(b2[0]+14,b2[3]-64),'02','O PROJETO'); chip(c,(b3[0]+14,b3[3]-64),'03','SOL E SOMBRA'); y=b3[3]+30
    else:
        b1=[M,y,W-M,y+390]; panel(c,P['drone'],b1,0.5); chip(c,(M+20,b1[3]-72),'01','O TELHADO DO CLIENTE'); y=b1[3]+26
        hw=(W-2*M-30)//2; b2=[M,y,M+hw,y+270]; b3=[M+hw+30,y,W-M,y+270]
        panel(c,P['layout'],b2,0.5,22); panel(c,P['heat'],b3,0.5,22)
        chip(c,(b2[0]+14,b2[3]-64),'02','O PROJETO'); chip(c,(b3[0]+14,b3[3]-64),'03','SOL E SOMBRA'); y=b3[3]+22
    # legenda do estudo
    fl=arte.poppins('Medium',22 if not story else 26); lx=M
    for col,lab in (((255,215,60),'mais sol'),((240,130,40),'sol médio'),((120,20,140),'sombra')):
        d.ellipse([lx,y+6,lx+18,y+24],fill=col); d.text((lx+26,y),lab,font=fl,fill=SOFT); lx+=d.textlength(lab,font=fl)+60
    y+= 42 if not story else 60
    fb=arte.poppins('Medium',30 if story else 28)
    txt='Antes de fechar, você vê onde cada placa vai ficar e quanto o seu telhado gera, com o sol e a sombra de verdade.'
    for l in arte.wrap(d,txt,fb,W-2*M): d.text((M,y),l,font=fb,fill=WHITE); y+=int(fb.size*1.38)
    # CTA
    fy=H-(150 if story else 104); fw=arte.poppins('Bold',30); w='Simulação gratuita · (17) 99671-7575'; ww=d.textlength(w,font=fw)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle([M,fy,M+ww+64,fy+72],36,fill=GREEN+(255,))
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(18))); d=ImageDraw.Draw(c)
    d.rounded_rectangle([M,fy,M+ww+64,fy+72],36,fill=GREEN); d.text((M+32,fy+14),w,font=fw,fill=BG1)
    d.text((M,fy+86 if story else fy-0+0),'',font=fw)
    fr=arte.poppins('Medium',22); r='Rio Preto e região'; d.text((W-M-d.textlength(r,font=fr),fy+24),r,font=fr,fill=SOFT)
    c.convert('RGB').save(out,quality=93)

if __name__=='__main__':
    o=sys.argv[1]; P={'drone':'fotos/143.png','layout':'fotos/144.jpg','heat':'fotos/145.jpg'}
    render(1080,1350,os.path.join(o,'arte_feed.jpg'),P); render(1080,1920,os.path.join(o,'arte_story.jpg'),P)
