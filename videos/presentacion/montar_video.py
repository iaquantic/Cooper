import cv2, numpy as np, json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
REPO='/home/user/Cooper'; W,H=1080,1920; S=W/480; FPS=24; CUT=297
test = len(sys.argv)>1
tr=json.load(open('cordones.json'))
arr=np.array([o[1:] for o in tr],float)  # x1,y1,x2,y2
# smooth each shot separately (moving median 9)
sm=arr.copy()
for a,b in [(0,CUT),(CUT,len(arr))]:
    for i in range(a,b):
        lo,hi=max(a,i-4),min(b,i+5); sm[i]=np.median(arr[lo:hi],axis=0)
logo=Image.open(f'{REPO}/personaje/marca/quantic-logo-blanco.png').convert('RGBA'); logo=logo.crop(logo.getbbox())
top=logo.resize((400,int(logo.height*400/logo.width)),Image.LANCZOS)
font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',66)
subs=[(0.0,2.2,'¡Hola, hola! Soy Cooper,'),(2.2,3.6,'el pulpo de Quantic.'),(3.7,5.6,'Sí, tengo ocho tentáculos...'),
(5.6,7.6,'¡y los uso todos!'),(7.7,9.5,'Soy la mascota del equipo'),(9.6,10.5,'y me vas a ver mucho'),
(10.5,12.3,'por nuestras redes sociales.'),(12.4,14.0,'Traigo ideas nuevas,'),(14.1,15.8,'te ayudo con la tecnología'),
(15.9,17.9,'y celebro cada avance contigo.'),(18.0,19.7,'En Quantic transformamos negocios'),(19.7,21.2,'con tecnología...'),
(21.3,22.5,'¡y yo vengo a contártelo'),(22.5,24.1,'de la forma más divertida!'),(24.2,26.1,'¡Síguenos y nos vemos pronto!')]
def wrap(t,maxw=940):
    words=t.split(); lines=['']
    for w in words:
        c=(lines[-1]+' '+w).strip()
        if font.getlength(c)<=maxw: lines[-1]=c
        else: lines.append(w)
    return lines
def frame_out(i,f):
    f=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4)
    im=Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB)).convert('RGBA')
    x1,y1,x2,y2=sm[i]*S; d=x2-x1
    lw=int(0.80*d); l=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
    a=np.array(l); a[...,3]=(a[...,3]*0.94).astype(np.uint8); l=Image.fromarray(a)
    cx=(x1+x2)/2; cy=(y1+y2)/2-0.12*d
    im.alpha_composite(l,(int(cx-l.width/2),int(cy-l.height/2)))
    im.alpha_composite(top,((W-top.width)//2,110))
    t=i/FPS
    for s,e,txt in subs:
        if s<=t<e:
            lines=wrap(txt); lh=84; y0=1640-len(lines)*lh//2
            ov=Image.new('RGBA',im.size,(0,0,0,0)); dr=ImageDraw.Draw(ov)
            bw=max(font.getlength(x) for x in lines)+70
            dr.rounded_rectangle([(W-bw)/2,y0-22,(W+bw)/2,y0+len(lines)*lh+14],radius=34,fill=(14,20,36,205),outline=(0x80,0x70,0xE7,255),width=5)
            for k,x in enumerate(lines):
                dr.text((W/2,y0+k*lh+lh/2-6),x,font=font,fill=(255,255,255,255),anchor='mm')
            im.alpha_composite(ov)
    return im.convert('RGB')
cap=cv2.VideoCapture('cooper_presentacion_intone_original.mp4')
if test:
    for i in map(int,sys.argv[1:]):
        cap.set(cv2.CAP_PROP_POS_FRAMES,i); ok,f=cap.read(); frame_out(i,f).save(f'prueba_{i}.png')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
 '-i','cooper_presentacion_intone_original.mp4','-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','cooper_presentacion.mp4'],stdin=subprocess.PIPE)
i=0
while True:
    ok,f=cap.read()
    if not ok: break
    p.stdin.write(frame_out(i,f).tobytes()); i+=1
p.stdin.close(); p.wait(); print('frames',i)
