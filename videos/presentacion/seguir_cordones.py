import cv2, numpy as np, json
cap=cv2.VideoCapture('cooper_presentacion_intone_original.mp4'); out=[]; i=0
while True:
    ok,f=cap.read()
    if not ok: break
    h,w=f.shape[:2]
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    m=((hsv[...,2]>185)&(hsv[...,1]<40)).astype(np.uint8)
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    cands=[]
    for k in range(1,n):
        x,y,bw,bh,a=st[k]
        if a>40 and bh>2.5*bw and y>h*0.3:
            cands.append((a,x,y,bw,bh))
    cands=sorted(cands,reverse=True)[:2]
    if len(cands)==2:
        cands=sorted(cands,key=lambda c:c[1])
        tips=[(float(c[1]+c[3]/2),float(c[2]+c[4])) for c in cands]
        out.append([i,*tips[0],*tips[1]])
    else: out.append([i,None])
    i+=1
json.dump(out,open('cordones.json','w'))
ok=[o for o in out if o[1] is not None]
print(len(out),'frames,',len(ok),'tracked')
for o in ok[::60]: print(o)
