import numpy as np, json, sys, scipy.signal as ss, subprocess
v=sys.argv[1]; E=json.load(open(f'ev-{v}.json')); SR=44100; D=E['dur']; N=int(SR*D)
rng=np.random.default_rng({'traffic':1,'cops':2,'beach':3}[v])
out=np.zeros(N)
BPM={'traffic':118,'cops':128,'beach':110}[v]; beat=60/BPM
def env(n,a=.005,r=.2):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
def add(x,at,g=1.0):
    i=int(at*SR); 
    if i>=N: return
    x=x[:N-i]; out[i:i+len(x)]+=x*g
def sine(f,dur): t=np.arange(int(dur*SR))/SR; return np.sin(2*np.pi*f*t) if np.isscalar(f) else np.sin(2*np.pi*np.cumsum(f)/SR)
def kick():
    n=int(.35*SR); t=np.arange(n)/SR; f=50+120*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*8)
def snare():
    n=int(.25*SR); t=np.arange(n)/SR; nz=rng.standard_normal(n); b,a=ss.butter(2,[1500/(SR/2),8000/(SR/2)],'band'); return (ss.lfilter(b,a,nz)*.7+np.sin(2*np.pi*190*t)*.4)*np.exp(-t*18)
def hat():
    n=int(.06*SR); nz=rng.standard_normal(n); b,a=ss.butter(2,7000/(SR/2),'high'); return ss.lfilter(b,a,nz)*np.exp(-np.arange(n)/SR*60)
def saw(f,dur):
    t=np.arange(int(dur*SR))/SR; return 2*((f*t)%1)-1
def pluck(f,dur,bright=3000):
    x=(saw(f,dur)+saw(f*1.005,dur))*.5; b,a=ss.butter(2,bright/(SR/2)); return ss.lfilter(b,a,x)*env(len(x),.003,dur*.35)
K,Sn,H=kick(),snare(),hat()
# chord progression (minor)
roots={'traffic':[57,53,48,55],'cops':[50,50,46,48],'beach':[60,57,53,55]}[v]
mf=lambda m:440*2**((m-69)/12)
dark_t=E['phases'][-1]; fast_t=E['phases'][1] if v=='cops' else 1e9
t=0; i=0
while t<D:
    bar=int(i//8); r=roots[bar%4]
    step=i%8
    if step%2==0: add(K,t,.9 if t>2 else .5)
    if step in (2,6): add(Sn,t,.45)
    add(H,t+beat/4,.18); add(H,t,.12)
    # bass
    add(pluck(mf(r-12),beat*.45,900),t,.55); add(pluck(mf(r-12),beat*.45,900),t+beat/2,.4)
    # arp
    if t>2 and not (dark_t<=t<dark_t+.01):
        ch=[r,r+3,r+7,r+12]; note=ch[(i*2)%4]
        add(pluck(mf(note+12),beat*.4,2500 if t<dark_t else 1200),t,.18); add(pluck(mf(ch[(i*2+1)%4]+12),beat*.4,2500),t+beat/2,.13)
    t+=beat*(0.8 if t>=fast_t else 1); i+=1
# pad
for b in range(int(D/(beat*8))+1):
    r=roots[b%4]; dur=beat*8
    x=sum(saw(mf(r+o),dur) for o in (0,3,7)); bb,aa=ss.butter(2,700/(SR/2)); x=ss.lfilter(bb,aa,x)*np.minimum(1,np.arange(len(x))/SR/.4)*np.minimum(1,(dur-np.arange(len(x))/SR)/.4)
    add(x,b*dur,.06)
# whoosh at each pass + tick when cue appears
def whoosh(dur=.55):
    n=int(dur*SR); nz=rng.standard_normal(n); t=np.arange(n)/SR; y=np.zeros(n)
    for k in range(0,n,512):
        fc=600+3500*np.sin(np.pi*min(1,k/n)); b,a=ss.butter(2,[max(200,fc*.5)/(SR/2),min(SR/2-100,fc*1.6)/(SR/2)],'band'); seg=nz[k:k+512]; y[k:k+512]=ss.lfilter(b,a,seg)
    return y*np.sin(np.pi*t/dur)**2
def tick(f=1400): return sine(f,.08)*env(int(.08*SR),.002,.03)
for e in E['events']:
    add(whoosh(),e['t']-.3,.55); add(tick(1500 if e['mode']!='lie' else 900),e['t']-1.05,.25)
    add(kick()*.6,e['t'],.35)
for p in E['phases']:
    n=int(.9*SR); t=np.arange(n)/SR; add(np.sin(2*np.pi*np.cumsum(300+900*t)/SR)*np.exp(-t*3),p,.35); add(snare(),p,.6)
# intro riser
n=int(2*SR); t=np.arange(n)/SR; add(rng.standard_normal(n)*t/2*.15,0); add(K,2.0,1.2); add(Sn,2.0,.8)
# dark phase: lowpass the music part
b,a=ss.butter(2,1800/(SR/2)); di=int(dark_t*SR); ed=int((D-1.6)*SR)
out[di:ed]=out[di:ed]*.35+ss.lfilter(b,a,out[di:ed])*.65
out*=np.minimum(1,(D-np.arange(N)/SR)/.6)
out=out/np.max(np.abs(out))*.9
st=np.stack([out,out],1)
open(f'a-{v}.raw','wb').write((st*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','2','-i',f'a-{v}.raw','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',f'a-{v}.wav'],check=True)
print('ok',v)
