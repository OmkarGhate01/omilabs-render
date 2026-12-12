"""rank2.py spec.json outdir: ranking Short, gameplay half only (game area of split clips), list reveal #5 -> #1."""
import json, subprocess, sys, os, re
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def loud_start(path, L):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", "astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level", "-f", "null", "-"], capture_output=True, text=True).stderr
    ts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r)]; lv = [float(x) if x not in ("-inf", "inf") else -90 for x in re.findall(r"RMS_level=([-\w.]+)", r)]
    dur = ts[-1] if ts else L; best, bs = -1e9, 2.0
    step = max(1, len(ts) // 400)
    for i in range(0, len(ts), step):
        t = ts[i]
        if t < 1 or t + L > dur: continue
        w = [l for tt, l in zip(ts, lv) if t <= tt < t + L]
        s = sum(w) / max(len(w), 1)
        if s > best: best, bs = s, t
    return max(bs - 1.0, 0)
def esc(t): return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")
items = spec["items"]; n = len(items); segs = []
for k, it in enumerate(items):
    rank = n - k; L = it.get("len", 8)
    st = it.get("from") if it.get("from") is not None else loud_start(it["clip"], L)
    f = ["crop=1080:960:0:960", "pad=1080:1920:0:300:black"]
    f.append("drawtext=fontfile=%s:text='%s':fontsize=58:fontcolor=white:x=(w-text_w)/2:y=50" % (F, esc(spec["head1"])))
    f.append("drawtext=fontfile=%s:text='%s':fontsize=58:fontcolor=%s:x=(w-text_w)/2:y=140" % (F, esc(spec["head2"]), spec.get("color", "yellow")))
    f.append("drawtext=fontfile=%s:text='#%d':fontsize=150:fontcolor=yellow:borderw=8:bordercolor=black:x=40:y=330" % (F, rank))
    for r in range(1, n + 1):
        y = 1300 + (r - 1) * 100
        shown = [x for j, x in enumerate(items) if n - j == r and j <= k]
        txt = "%d." % r + (" " + shown[0]["label"] if shown else "")
        f.append("drawtext=fontfile=%s:text='%s':fontsize=50:fontcolor=%s:borderw=5:bordercolor=black:x=50:y=%d" % (F, esc(txt), "yellow" if r == rank else "white", y))
    o = os.path.join(out, "seg%d.mp4" % k)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "%.2f" % st, "-t", str(L), "-i", it["clip"], "-vf", ",".join(f) + ",fps=30,format=yuv420p",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-ac", "2", o], check=True)
    segs.append(o); print("seg", rank, "from %.1f" % st, flush=True)
lst = os.path.join(out, "l.txt"); open(lst, "w").write("".join("file '%s'\n" % os.path.abspath(s) for s in segs))
final = os.path.join(out, spec["file"])
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", final], check=True)
print(final)
