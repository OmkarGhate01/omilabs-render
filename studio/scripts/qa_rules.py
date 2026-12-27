"""Omilabs upload rules (YouTube audit, 11 Nov 2026). make_short.py refuses to render a spec that breaks them.
Shorts: problem on frame 0, no outro/subscribe beat (loop), tight pacing, <=40 s.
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
    return errs
