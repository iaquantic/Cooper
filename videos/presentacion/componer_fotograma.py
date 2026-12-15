import sys
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
repo='/home/user/Cooper'
# background: navy vertical gradient + violet radial glow
bg=Image.new('RGB',(W,H))
d=ImageDraw.Draw(bg)
top=(0x0E,0x14,0x24); bot=(0x07,0x0A,0x14)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3)))
glow=Image.new('L',(W,H),0); gd=ImageDraw.Draw(glow)
gd.ellipse([W/2-520,1000-520,W/2+520,1000+520],fill=150)
glow=glow.filter(ImageFilter.GaussianBlur(180))
violet=Image.new('RGB',(W,H),(0x80,0x70,0xE7))
bg=Image.composite(violet,bg,glow)
# cooper: crop to alpha bbox, scale to width ~1000
c=Image.open(f'{repo}/modelo/renders/modos/cooper_sin_accesorios_frente.png').convert('RGBA')
c=c.crop(c.getbbox())
s=1000/c.width; c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
x=(W-c.width)//2; y=H-c.height-170
bg.paste(c,(x,y),c)
# logo on top
l=Image.open(f'{repo}/personaje/marca/quantic-logo-blanco.png').convert('RGBA')
l=l.crop(l.getbbox()); s=520/l.width; l=l.resize((520,int(l.height*s)),Image.LANCZOS)
bg.paste(l,((W-l.width)//2,230),l)
bg.save('cooper_keyframe_9x16.png')  # se ejecuta desde videos/presentacion/
print(c.size,(x,y))
