"""Instagram reel = clip + English captions + GTA VI logo + click cover on the first 0.4 s (Instagram uses frame 0 as the cover)."""
import sys, subprocess, textwrap
n = sys.argv[1]
def srt():
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg","-nostdin","-v","error","-i","in.mp4","-f","s16le","-ac","1","-ar","16000","-"],capture_output=True,check=True).stdout
    segs,_ = WhisperModel("small",device="cpu",compute_type="int8").transcribe(np.frombuffer(raw,np.int16).astype(np.float32)/32768,task="translate",vad_filter=True,beam_size=1)
    ts = lambda t: "%02d:%02d:%02d,%03d"%(t//3600,t%3600//60,int(t%60),int(t%1*1000))
    out=[];k=0
    for s in segs:
        ch=textwrap.wrap(s.text.strip(),52)
        for i,c in enumerate(ch):
            k+=1;d=(s.end-s.start)/len(ch);a=s.start+i*d;out.append("%d\n%s --> %s\n%s\n"%(k,ts(a),ts(a+d),"\n".join(textwrap.wrap(c,26))))
    open("c.srt","w").write("\n".join(out)); return k
v="[0:v]null[a]"
if not n.startswith("rank") and srt():
    v="[0:v]subtitles=c.srt:force_style='FontName=DejaVu Sans,Bold=1,FontSize=11,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=1.6,Shadow=0,Alignment=2,MarginV=118'[a]"
fc=v+";[1:v]scale=150:150[l];[a][l]overlay=W-w-30:30[b];[2:v]scale=1080:1920,setsar=1[c];[b][c]overlay=0:0:enable='lt(t,0.4)',format=yuv420p[v]"
subprocess.run(["ffmpeg","-y","-v","error","-i","in.mp4","-i","logo.png","-i","covers/%s.jpg"%n,"-filter_complex",fc,"-map","[v]","-map","0:a?","-r","30","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","8M","-bufsize","16M","-c:a","aac","-b:a","160k","-ar","48000","-movflags","+faststart","ig-%s.mp4"%n],check=True)
