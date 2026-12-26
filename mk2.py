import cv2,sys
sys.path.insert(0,'/tmp/claude-0/ig2'); import cover
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H=1080,1920
S={"carry-airport-c01":(0,0,"INTO THE ENGINE?!"),"techno-1-c05":(2,2,"A TIGER?!"),"insaan-bank-c02":(2,3,"GLITCH WORKED!"),
"myth-onepad-c05":(2,3,"JUMPED OFF A JET!"),"raka-lambo-c02":(3,3,"INTO THE RIVER?!"),"speed-end-c02":(2,0,"BAD ENDING!"),
"techno-house-c01":(0,4,"ROBBED A TRAIN!"),"carry-airport-c02":(1,1,"CRASH LANDING!"),"myth-hospital-c03":(1,0,"KNOCKED HIM OUT!"),
"insaan-plane-c01":(3,0,"STOLE A JET!"),"techno-2-c10":(2,4,"BIGFOOT?!"),"carry-gta6-c06":(0,3,"FLEW OUT!"),
"raka-1-c06":(1,2,"WRONG HOUSE!"),"techno-collection-c01":(2,3,"WENT BACK IN?!")}
FC={'carry-airport-c01':(450,350,680),'techno-1-c05':(470,380,820),'insaan-bank-c02':(550,300,700),'myth-onepad-c05':(420,320,1000),'raka-lambo-c02':(525,375,600),'speed-end-c02':(330,350,700),'techno-house-c01':(500,300,700),'carry-airport-c02':(550,300,680),'myth-hospital-c03':(550,300,700),'insaan-plane-c01':(500,275,700),'techno-2-c10':(525,275,700),'carry-gta6-c06':(560,430,620),'raka-1-c06':(525,400,600),'techno-collection-c01':(525,250,700)}
def pop(im,c=1.4,k=1.18): return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(c)).enhance(k)
def facebox(cam):
    g=cv2.cvtColor(cv2.imread('/tmp/claude-0/ig2/_cam.jpg'),cv2.COLOR_BGR2GRAY)
    fs=casc.detectMultiScale(g,1.1,6,minSize=(120,120))
    if len(fs)==0: return 540,450,700
    x,y,w,h=max(fs,key=lambda f:f[2]*f[3]); return x+w/2,y+h/2,min(1080,w*2.6)
def make(n):
    fj,gj,txt=S[n]
    cam=Image.open(f'f/{n}_{fj}.jpg').convert('RGB').crop((0,0,1080,960)); cam.save('/tmp/claude-0/ig2/_cam.jpg')
    raw=Image.open(f'f/{n}_{gj}.jpg').convert('RGB'); game=raw.crop((45,975,1035,1890))
    cx,cy,cw=FC[n]; fh=1000; ch=cw*fh/W
    if ch>900: ch=900; cw=ch*W/fh
    x0=min(max(0,cx-cw/2),1080-cw); y0=min(max(0,cy-ch/2),960-ch)
    face=pop(cam.crop((int(x0),int(y0),int(x0+cw),int(y0+ch)))).resize((W,fh),Image.LANCZOS)
    face=ImageEnhance.Brightness(face).enhance(1.1).filter(ImageFilter.UnsharpMask(3,80,2))
    gm=ImageEnhance.Brightness(pop(cover._fill(game,W,1060))).enhance(1.12)
    im=Image.new('RGB',(W,H)); im.paste(gm,(0,0))
    m=Image.new('L',(W,fh),255); d=ImageDraw.Draw(m)
    for i in range(140): d.line((0,i,W,i),fill=int(255*i/140))
    im.paste(face,(0,H-fh),m); d=ImageDraw.Draw(im)
    ws=txt.split(); L=[txt]
    if len(txt)>11: L=min(([' '.join(ws[:i]),' '.join(ws[i:])] for i in range(1,len(ws))),key=lambda a:max(map(len,a)))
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
ks=list(S)
for n in ks: make(n)
sh=Image.new('RGB',(7*216,2*384))
for k,n in enumerate(ks): sh.paste(Image.open(f'c/{n}.jpg').resize((216,384)),((k%7)*216,k//7*384))
sh.save('covers.jpg',quality=88)
