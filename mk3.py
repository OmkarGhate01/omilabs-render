import cv2,sys,os
W0=sys.argv[1]; os.chdir(W0); sys.path.insert(0,W0+'/lib'); import cover
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H=1080,1920
S={"rank-1-c01":(3,0,"#1 IS INSANE!"),"speed-end-c03":(0,0,"HE BEAT IT!"),"speed-s3-c01":(2,0,"SHE SNITCHED!"),
"insaan-bank-c04":(2,0,"60 SEC ROBBERY!"),"insaan-bikes-c01":(2,4,"SCAM CALL!"),"myth-burnt-c04":(2,4,"JASON WENT ROGUE!"),
"raka-1-c01":(1,0,"WRONG TIMING!"),"raka-2-c07":(0,2,"SNEAKING IN!"),"techno-car-c01":(2,0,"COPS ARE HERE!"),
"techno-house-c02":(0,1,"GANG HIDEOUT!"),"techno-rob-c01":(4,3,"BULLETPROOF?!"),"carry-dommy-c02":(1,1,"TOTALLY WRECKED!"),
"carry-gta6-c10":(4,0,"INTO THE WATER!"),"carry-billionaire-c02":(1,1,"BILLIONAIRE LOOT!"),"carry-airport-c03":(0,1,"FIGHT ON A PLANE!"),
"carry-gta6-c07":(1,0,"IT WENT WRONG!"),"carry-gta6-c29":(3,0,"FLIPPED IT!"),"carry-bank-c04":(1,2,"NITRO CAR!")}
FC={}
import json
if os.path.exists('fc.json'): FC=json.load(open('fc.json'))
casc=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
def pop(im,c=1.4,k=1.18): return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(c)).enhance(k)
def facebox(p):
    g=cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2GRAY)[:960]
    fs=casc.detectMultiScale(g,1.1,6,minSize=(100,100))
    if len(fs)==0: return [540,450,700]
    x,y,w,h=max(fs,key=lambda f:f[2]*f[3]); return [int(x+w/2),int(y+h/2),int(min(1080,w*2.6))]
def make(n):
    fj,gj,txt=S[n]
    cam=Image.open(f'f/{n}_{fj}.jpg').convert('RGB').crop((0,0,1080,960))
    raw=Image.open(f'f/{n}_{gj}.jpg').convert('RGB'); game=raw.crop((45,975,1035,1890))
    if n not in FC: FC[n]=facebox(f'f/{n}_{fj}.jpg')
    cx,cy,cw=FC[n]; fh=1000; ch=cw*fh/W
    if ch>900: ch=900; cw=ch*W/fh
    x0=min(max(0,cx-cw/2),1080-cw); y0=min(max(0,cy-ch/2),960-ch)
    face=pop(cam.crop((int(x0),int(y0),int(x0+cw),int(y0+ch)))).resize((W,fh),Image.LANCZOS)
    face=ImageEnhance.Brightness(face).enhance(1.1).filter(ImageFilter.UnsharpMask(3,80,2))
    gm=ImageEnhance.Brightness(pop(cover._fill(game,W,1060))).enhance(1.35 if n.startswith('techno') else 1.12)
    im=Image.new('RGB',(W,H)); im.paste(gm,(0,0))
    m=Image.new('L',(W,fh),255); d=ImageDraw.Draw(m)
    for i in range(140): d.line((0,i,W,i),fill=int(255*i/140))
    im.paste(face,(0,H-fh),m); d=ImageDraw.Draw(im)
    ws=txt.split(); L=[txt]
    if len(txt)>11 and len(ws)>1: L=min(([' '.join(ws[:i]),' '.join(ws[i:])] for i in range(1,len(ws))),key=lambda a:max(map(len,a)))
    f=230
    while True:
        ft=ImageFont.truetype(cover.FONT,f)
        if max(d.textlength(l,font=ft) for l in L)<=960: break
        f-=4
    f=min(f,170) if len(L)>1 else f; ft=ImageFont.truetype(cover.FONT,f)
    y=990-int(f*1.12*len(L)/2)
    cover._arrow(d,(850,y+10),(600,600),26)
    for i,l in enumerate(L):
        tw=d.textlength(l,font=ft); d.text(((W-tw)/2,y-int(f*.15)),l,font=ft,fill='#FFE600' if i==len(L)-1 else 'white',stroke_width=int(f*.1),stroke_fill='black'); y+=int(f*1.15)
    lg=Image.open(cover.LOGO).convert('RGB').resize((190,190)); mm=Image.new('L',(190,190),0); ImageDraw.Draw(mm).rounded_rectangle((0,0,189,189),30,fill=255)
    im.paste(lg,(W-220,250),mm); im.save(f'c/{n}.jpg',quality=93)
os.makedirs('c',exist_ok=True)
ks=list(S)
for n in ks: make(n)
json.dump(FC,open('fc.json','w'))
sh=Image.new('RGB',(6*225,3*400))
for k,n in enumerate(ks): sh.paste(Image.open(f'c/{n}.jpg').resize((225,400)),((k%6)*225,k//6*400))
sh.save('covers.jpg',quality=88)
print(FC)
