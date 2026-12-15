import cv2,sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
sys.path.insert(0,'/home/claude/omilabs-render/gta6/rank'); import cover
W,H=1080,1920
FC={(2,3):(570,440,640),(3,0):(500,440,980),(4,2):(450,430,640),(5,0):(400,500,860),(6,1):(750,420,640),(15,0):(400,330,640),(15,3):(590,330,680),(8,0):(560,450,620),(9,0):(470,540,640),(10,0):(470,450,980),(11,1):(640,400,740),(12,0):(620,500,640),(13,1):(430,530,640),(14,4):(600,480,640),(2,1):(540,440,640),(17,1):(640,480,640),(18,0):(450,450,980),(19,4):(540,400,760),(20,0):(620,330,820),(21,0):(480,450,980),(23,1):(820,430,740),(24,2):(690,390,740),(5,3):(250,300,800)}
it=[l.split()[0] for l in open('items.txt')]
F=lambda n,i:f'f/{n}_{i}.jpg'
S={1:((20,0),(1,3),"WAIT FOR #1!"),2:((2,3),(2,3),"STOLE A COP CAR!"),3:((3,0),(3,0),"SHARK ATTACK!"),4:((4,2),(4,2),"POOL BOY JOB?!"),
5:((5,0),(5,0),"52 HOURS FOR THIS?!"),6:((6,1),(6,2),"HE'S FLYING IT?!"),7:((15,0),(7,1),"#1 IS INSANE!"),8:((8,0),(8,1),"SOMETHING'S COMING!"),
9:((9,0),(9,4),"HE TOOK THE SAFE!"),10:((10,0),(10,1),"HE WRECKED IT!"),11:((11,1),(11,4),"GLITCH SAVED HIM!"),12:((12,0),(12,1),"TYRES GONE!"),
13:((13,1),(13,3),"ONE WRONG MOVE!"),14:((14,4),(14,3),"STEALING THIS?!"),15:((15,3),(15,4),"TOO MUCH MONEY!"),16:((5,3),(5,1),"#1 HURTS!"),
17:((17,1),(17,3),"ENDED BADLY!"),18:((18,0),(18,3),"HE FOUND GOLD!"),19:((19,4),(19,2),"GAME CRASHED?!"),20:((20,0),(20,2),"VAULT EXPLODED!"),
21:((21,0),(21,0),"NOT PAYING!"),22:((2,1),(2,1),"#1 IS TOO FUNNY!"),23:((23,1),(23,0),"CHEAT CAR?!"),24:((24,2),(24,3),"WE GOT SPOTTED!")}
def pop(im,c=1.4,k=1.18): return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(c)).enhance(k)
def make(k):
    (fi,fj),(gi,gj),txt=S[k]
    cam=Image.open(F(it[fi-1],fj)).convert('RGB').crop((0,0,1080,960)); raw=Image.open(F(it[gi-1],gj)).convert('RGB')
    game=raw.crop((60,310,1020,1140)) if k==1 else raw.crop((0,1290,1080,1920)) if k==7 else raw.crop((45,975,1035,1890))
    cx,cy,cw=FC[(fi,fj)]
    fh=1000; ch=cw*fh/W
    if ch>900: ch=900; cw=ch*W/fh
    x0=min(max(0,cx-cw/2),1080-cw); y0=min(max(50,cy-ch/2),925-ch) if ch<=875 else 25
    face=pop(cam.crop((int(x0),int(y0),int(x0+cw),int(y0+ch)))).resize((W,fh),Image.LANCZOS)
    face=ImageEnhance.Brightness(face).enhance(1.12).filter(ImageFilter.UnsharpMask(3,80,2))
    gm=ImageEnhance.Brightness(pop(cover._fill(game,W,1060))).enhance(1.12)
    im=Image.new('RGB',(W,H)); im.paste(gm,(0,0))
    m=Image.new('L',(W,fh),255); d=ImageDraw.Draw(m)
    for i in range(140): d.line((0,i,W,i),fill=int(255*i/140))
    im.paste(face,(0,H-fh),m)
    d=ImageDraw.Draw(im)
    ws=txt.split(); L=[txt]
    if len(txt)>11:
        L=min(([' '.join(ws[:i]),' '.join(ws[i:])] for i in range(1,len(ws))),key=lambda a:max(map(len,a)))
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
    im.paste(lg,(W-220,250),mm); im.save(f'c/{it[k-1]}.jpg',quality=93)
ks=[int(a) for a in sys.argv[1:]] or range(1,25)
for k in ks: make(k)
sh=Image.new('RGB',(8*225,3*400))
for k in range(1,25):
    try: sh.paste(Image.open(f'c/{it[k-1]}.jpg').resize((225,400)),(((k-1)%8)*225,(k-1)//8*400))
    except Exception: pass
sh.save('covers.jpg',quality=88)
