import sys,cv2,numpy as np,subprocess,json,os
sys.path.insert(0,'/home/claude/omilabs-render/gta6/rank'); import cover
from PIL import Image,ImageDraw
it=[l.split()[0] for l in open('items.txt')]
def peaks(n): 
    r=subprocess.run(['ffmpeg','-v','error','-i',f'm/{n}.mp4','-vn','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.int16).astype(float); k=len(a)//4000; v=np.sqrt((a[:k*4000].reshape(k,4000)**2).mean(1)); o=[]
    for i in np.argsort(-v):
        t=i*.5
        if all(abs(t-x)>3 for x in o): o.append(t)
        if len(o)==5: break
    return o
os.makedirs('f',exist_ok=True)
from concurrent.futures import ThreadPoolExecutor as P
def one(n):
    ps=peaks(n)
    for i,t in enumerate(ps): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t+.25),'-i',f'm/{n}.mp4','-frames:v','1',f'f/{n}_{i}.jpg'])
    return n,ps
R=dict(P(2).map(one,it)); json.dump(R,open('peaks.json','w'))
for s in range(0,24,8):
    im=Image.new('RGB',(5*200,8*356//1)); d=ImageDraw.Draw(im)
    im=Image.new('RGB',(10*180,4*320)); d=ImageDraw.Draw(im)
    for j,n in enumerate(it[s:s+8]):
        for i in range(5):
            try: a=Image.open(f'f/{n}_{i}.jpg').resize((180,320))
            except: continue
            x=(j%2)*900+i*180;y=j//2*320; im.paste(a,(x,y)); d.text((x+4,y+4),f'{s+j+1}.{i} {n}',fill='yellow',stroke_width=2,stroke_fill='black')
    im.save(f'sheet{s//8}.jpg',quality=85)
