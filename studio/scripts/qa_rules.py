"""Omilabs upload rules (YouTube audit, 11 Nov 2026). make_short.py refuses to render a spec that breaks them.
Shorts: problem on frame 0, no outro/subscribe beat (loop), tight pacing, <=40 s.
v5 (2 Jan 2027, Omilabs only): TRAP formula checks, see trap().
All: title <=50 chars, thumbnail hook <=4 words that does not repeat the title."""
import re

PROBLEM = re.compile(r"(\?|क्यों|गलत|problem|fix|मत|नहीं|ruk|band|fail|error|slow|wrong|trap|sach|सच|फर्क|vs|kaun|कौन|kya|क्या)", re.I)
CHARS_PER_SEC = 15.0   # Madhur at +8%, Devanagari + English mix


def words(s): return [w for w in re.split(r"\s+", re.sub(r"[^\w\u0900-\u097F ]", " ", s.lower())) if w]


def check(spec):
    errs = []
    long = spec.get("format") == "long"
    beats = spec.get("beats", [])
    title = spec.get("title", "")
    if title and len(title) > 50:
        errs.append("title %d chars > 50: %s" % (len(title), title))
    HIN = re.compile(r"[\u0900-\u097F]|\b(kya|kaise|kaun|kaunsa|hai|ke|ki|ko|se|mein|liye|karein|karo|banao|lein|sach|farak|badla|apni|aur|nahi|kab|tarike|andar|hota|insaan|pehla)\b", re.I)
    if title and HIN.search(title):
        errs.append("title must be English (international audience, Omkar 12 Nov): " + title)
    th = spec.get("thumb")
    if th and HIN.search(th.get("hook", "") + " " + th.get("a", "") + " " + th.get("top", "")):
        errs.append("thumbnail text must be English")
    if th:
        hw = words(th.get("hook", ""))
        if len(hw) > 4:
            errs.append("thumbnail hook has %d words > 4" % len(hw))
        if title and hw and set(hw) <= set(words(title)):
            errs.append("thumbnail hook repeats the title")
    if not beats:
        return errs + ["no beats"]
    first = beats[0]
    if first.get("v") != "hook":
        errs.append("first beat must be a hook (problem on frame 0)")
    t_kw = spec.get("search_kw", "")
    if title and t_kw and t_kw.lower() not in title.lower():
        errs.append("title must contain the English search keyword '%s' (search = 56%% of views)" % t_kw)
    if len(words(first.get("say", ""))) > (22 if long else 16):
        errs.append("first line too long (%d words): get to the problem faster" % len(words(first["say"])))
    if not PROBLEM.search(first.get("say", "") + " " + str(first.get("d", {}))):
        errs.append("first line has no problem/curiosity cue")
    if not long:
        prob = (first.get("d") or {}).get("problem", "")
        if not prob:
            errs.append("Shorts hook needs d.problem: 2-6 word problem shown on frame 0 (76% of Shorts views swiped away, vidIQ 11 Nov)")
        elif not 2 <= len(words(prob)) <= 6:
            errs.append("d.problem should be 2-6 words")
        if any(b.get("v") == "cta" for b in beats):
            errs.append("Shorts end without a CTA beat (loop into replay)")
        est = sum(len(b.get("say", "")) for b in beats) / CHARS_PER_SEC + 0.12 * len(beats)
        cap = 60 if spec.get("style") == "news" else 40   # news story Shorts (Omkar 27 Dec 2026) may run to ~60 s
        if est > cap:
            errs.append("estimated %.0f s > %d s" % (est, cap))
        for b in beats:
            if len(b.get("say", "")) / CHARS_PER_SEC > 6.5:
                errs.append("beat %s too long for one visual (>6.5 s): split it" % b.get("tag"))
    if spec.get("rules") == "v5":
        errs += trap(spec, beats, long)
    return errs


TEASE = re.compile(r"\b(end|last|stay|till|until|reveal|show you|i'll show|here's how|by the end|wait|watch)\b", re.I)
PUSH = re.compile(r"\b(next|related|linked|part 2|full guide|full video|watch this)\b", re.I)


def trap(spec, beats, long):
    """TRAP formula (Omkar 2 Jan 2027, Omilabs only): Tease+payoff, Re-hook every 15-20 s, Answer late, Push to next.
    Beats flag themselves with d.rehook / d.payoff / d.push (see specs_ud.rh/pay/push)."""
    errs, t, marks = [], 0.0, []
    for i, b in enumerate(beats):
        d = b.get("d") or {}
        marks.append((t, i, d))
        t += len(b.get("say", "")) / CHARS_PER_SEC + 0.12
    total = t or 1
    if not TEASE.search(beats[0].get("say", "")):
        errs.append("TRAP T: line 1 must tease the payoff (promise it: 'stay till the end', 'I'll show you', ...)")
    pts = [0.0] + [x for x, i, d in marks if d.get("rehook")]
    pay = [(x, i) for x, i, d in marks if d.get("payoff")]
    if not pay:
        errs.append("TRAP A: mark the answer beat with payoff (answer it late, not in the middle)")
    else:
        x, i = pay[0]
        if x / total < (0.6 if not long else 0.7):
            errs.append("TRAP A: payoff starts at %.0f%% of the video; answer late (>= %d%%)" % (100 * x / total, 60 if not long else 70))
        pts.append(x)
        if not any(d.get("push") for _, j, d in marks if j > i):
            errs.append("TRAP P: a push beat must follow right after the payoff")
        elif not any(d.get("push") for _, j, d in marks if j in (i + 1, i + 2)):
            errs.append("TRAP P: push to the next video right after the payoff (within 2 beats)")
    for _, _, d in marks:
        if d.get("push") and not PUSH.search(str(d.get("say_hint", "")) + " " + " ".join(b.get("say", "") for b in beats if (b.get("d") or {}).get("push"))):
            errs.append("TRAP P: the push line must point to the next/related video"); break
    pts.append(total)
    gap = max(b - a for a, b in zip(pts, pts[1:]))
    if total > 22 and gap > 20:
        errs.append("TRAP R: %.0f s without a re-hook; add rehook beats every 15-20 s" % gap)
    return errs
