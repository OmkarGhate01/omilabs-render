"""Daily ranking Short for GTA 6 Moments (12 Dec 2026 audit: "Ranking the Funniest GTA 6 Moments (Part N)" is the
format breaking out on the GTA 6 Shorts feed). Picks 5 unused clips of ONE mood from the clip library (media/gta-*
branches + their pkg/gta-* metadata), renders the ranking with rank2.py (gameplay half only, list reveal #5 -> #1),
pushes media/gta-rank-<mood><N>-c01.mp4 + pkg/gta-rank-<mood><N>. The private publisher puts it in the daily ranking slot.
State: gta6/rank/used.json (clips already used in a ranking + part counters)."""
import json, os, re, subprocess, sys, tempfile
R = os.getcwd(); ST = "gta6/rank/used.json"
MOODS = {"funny": ("RANKING THE FUNNIEST", "GTA 6 MOMENTS", "Ranking the Funniest GTA 6 Moments (Part %d) 😂 #gta6 #shorts", "FUNNIEST GTA 6"),
         "heist": ("RANKING THE CRAZIEST", "GTA 6 HEISTS", "Ranking the Craziest GTA 6 Heists (Part %d) 💰 #gta6 #shorts", "CRAZIEST HEISTS"),
         "fails": ("RANKING THE BIGGEST", "GTA 6 FAILS", "Ranking the Biggest GTA 6 Fails (Part %d) 💀 #gta6 #shorts", "BIGGEST FAILS")}
KEY = {"heist": r"heist|robb|rob |steal|stole|safe|bank|train|cash|money|\$", "fails": r"crash|fail|died|dead|wreck|rage|glitch|wasted|burst|flew|lost|bad ending|shot"}
def sh(*a, **k): return subprocess.run(a, capture_output=True, text=True, **k)
def mood_of(t):
    t = t.lower()
    for m in ("heist", "fails"):
        if re.search(KEY[m], t): return m
    return "funny"
def label_of(t):
    t = re.sub(r"#\w+", "", t); t = "".join(ch for ch in t if ord(ch) < 0x2000)
    if ":" in t: t = t.split(":", 1)[1]
    t = t.replace("GTA 6's", "the game's").replace("GTA 6’s", "the game's")
    for n in ["CarryMinati's", "CarryMinati", "Carry", "Techno Gamerz", "Live Insaan", "Mythpat's", "Mythpat", "RakaZone", "Raka", "IShowSpeed", "Speed", "in GTA 6", "GTA 6"]:
        t = t.replace(n, "")
    t = re.sub(r"(^|\s)['’]s\b", " ", t)
    t = re.sub(r"\s+", " ", t).strip(" -.,!?:'")
    w = t.split(); out = ""
    for x in w:
        if len(out) + len(x) + 1 > 30: break
        out = (out + " " + x).strip()
    return out or "Wild moment"
st = json.load(open(ST)) if os.path.exists(ST) else {"used": [], "part": {}}
media = {l.split("refs/heads/media/")[1] for l in sh("git", "ls-remote", "origin", "refs/heads/media/gta-*").stdout.split("\n") if l}
pkgs = [l.split("refs/heads/")[1] for l in sh("git", "ls-remote", "origin", "refs/heads/pkg/gta-*").stdout.split("\n") if l]
cand = {m: [] for m in MOODS}
for b in pkgs:
    if b.startswith("pkg/gta-rank"): continue
    if sh("git", "fetch", "-q", "origin", "refs/heads/" + b).returncode: continue
    name = b.split("pkg/gta-")[1]
    try: p = json.loads(sh("git", "show", "FETCH_HEAD:Published-Assets/gta6/pkg/%s.json" % name).stdout)
    except Exception: continue
    if p.get("game") != "GTA 6" or p.get("streamer") in ("Various", "KreekCraft", "Foltyn"): continue
    for c in p.get("clips", []):
        if c["file"] in media and c["file"] not in st["used"] and c.get("score", 0) >= 8:
            cand[mood_of(c["title"])].append((c.get("score", 0), c["file"], c["title"], p.get("streamer"), c.get("thumb", "")))
order = sorted(MOODS, key=lambda m: (st["part"].get(m, 0), -len(cand[m])))  # least-used mood with enough clips first
mood = next((m for m in order if len(cand[m]) >= 5), None)
if not mood: print("not enough unused clips"); sys.exit(0)
pick = sorted(cand[mood], reverse=True)[:5]; pick.reverse()  # strongest shown last (#1)
part = st["part"].get(mood, 0) + 1
pid = "rank-%s%d" % (mood, part); fn = "gta-%s-c01.mp4" % pid
d = tempfile.mkdtemp(); items = []
for _, f, t, s, th in pick:
    sh("git", "fetch", "-q", "origin", "refs/heads/media/" + f)
    sh("bash", "-c", "git archive FETCH_HEAD | tar -x -C %s && cat %s/%s.part* > %s/%s && rm -f %s/%s.part*" % (d, d, f, d, f, d, f))
    items.append({"clip": os.path.join(d, f), "label": (th.title() if th and len(th) <= 30 else label_of(t)), "len": 8})
h1, h2, title, thumb = MOODS[mood]
spec = {"file": fn, "head1": h1, "head2": "%s (PART %d)" % (h2, part), "items": items}
json.dump(spec, open(os.path.join(d, "spec.json"), "w"))
r = sh(sys.executable, "gta6/rank/rank2.py", os.path.join(d, "spec.json"), os.path.join(d, "out")); print(r.stdout[-300:], r.stderr[-500:])
out = os.path.join(d, "out", fn)
if not os.path.exists(out): sys.exit("render failed")
streamers = sorted({x[3] for x in pick})
# reference-style cover (Omkar 14 Dec): big shout + red arrow + GTA VI logo + streamer reaction faces
sys.path.insert(0, os.path.join(R, "gta6/rank")); import cover as CV
SHOUT = {"funny": "#1 IS CRAZY!", "heist": "BIGGEST HEIST!", "fails": "WORST FAIL!"}
cov = os.path.join(d, pid + ".jpg"); faces, seen = [], set()
for it, x in zip(reversed(items), reversed(pick)):
    if x[3] in seen or len(faces) >= 3: continue
    seen.add(x[3]); faces.append(CV.face_from_split(it["clip"], CV.loud_peaks(it["clip"])[0], os.path.join(d, "face%d.jpg" % len(faces))))
hero = CV.sharpest_game(items[-1]["clip"], CV.loud_peaks(items[-1]["clip"])[0], os.path.join(d, "hero.jpg"))
CV.make(hero, faces, SHOUT[mood], cov, (1080, 1920), (0.55, 0.5))
plan = {"id": pid, "url": "https://www.youtube.com/@TheSixMoments", "streamer": "Various", "channel": "", "game": "GTA 6", "tpl": 2, "lang": "hi",
        "credits": "Clips from GTA 6 streams by %s - full streams on their YouTube channels" % ", ".join(streamers),
        "clips": [{"file": fn, "start": 0, "len": 40, "score": 10, "title": title % part, "pri": 6, "hook": "", "thumb": thumb, "caps": False, "cover": "Published-Assets/gta6/covers/%s.jpg" % pid}]}
def push_tree(files, branch):
    env = dict(os.environ, GIT_INDEX_FILE=os.path.join(d, "idx"))
    for path, rel in files:
        b = sh("git", "hash-object", "-w", path).stdout.strip()
        subprocess.run(["git", "update-index", "--add", "--cacheinfo", "100644,%s,%s" % (b, rel)], env=env, check=True)
    t = subprocess.run(["git", "write-tree"], env=env, capture_output=True, text=True).stdout.strip()
    c = sh("git", "commit-tree", t, "-m", branch).stdout.strip()
    ok = sh("git", "push", "-q", "-f", "origin", "%s:refs/heads/%s" % (c, branch)).returncode == 0
    os.remove(os.path.join(d, "idx")); print(("pushed " if ok else "FAILED ") + branch); return ok
sp = os.path.join(d, "split"); os.makedirs(sp)
subprocess.run("split -b 45m -d -a 2 '%s' %s/%s.part" % (out, sp, fn), shell=True, check=True)
if push_tree([(os.path.join(sp, f), f) for f in sorted(os.listdir(sp))], "media/" + fn):
    pj = os.path.join(d, pid + ".json"); json.dump(plan, open(pj, "w"), ensure_ascii=False, indent=1)
    if push_tree([(pj, "Published-Assets/gta6/pkg/%s.json" % pid), (cov, "Published-Assets/gta6/covers/%s.jpg" % pid)], "pkg/gta-" + pid):
        st["used"] += [x[1] for x in pick]; st["part"][mood] = part
        json.dump(st, open(ST, "w"), indent=1)
        print("made", pid, [i["label"] for i in items])
