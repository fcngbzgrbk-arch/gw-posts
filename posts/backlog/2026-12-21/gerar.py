import sys,json; sys.path[:0]=['/home/claude/gw-posts','/home/claude/gw-posts/tools']
import foto_destaque as f
from PIL import Image
D='posts/2026-12-21/'; s=json.load(open(D+'spec.json'))
S=sys.argv[1]
for k,H in (('feed',1350),('story',1920)):
    bar=int(H*(0.30 if H>1500 else 0.33)); top=H-bar+60
    c=Image.new('RGB',(1080,H),f.DARK)
    c.paste(Image.open(s['fotos'][0]).convert('RGB').crop(s['crop_'+k]).resize((1080,top),Image.LANCZOS),(0,0))
    p=f'{S}/{k}.png'; c.save(p); f.render({**s,'fotos':[p]},1080,H,D+f'arte_{k}.jpg')
