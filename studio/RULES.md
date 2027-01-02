# Omilabs production rules: v3 (from the YouTube audit, 11 Nov 2026)

`scripts/qa_rules.py` checks these automatically. `make_short.py` refuses to render a spec that fails, unless the spec has `rules: "v2"` (videos made before these rules).

## Channel
- **Language:** Hinglish only for all new videos (Omkar, 11 Nov). The old English Bolna and ElevenLabs videos stay up as they are.
- **Promise:** "AI tools ki problem → fix, Hinglish mein". Every script serves this promise.
- **Cadence:** the current schedule stays as it is (Omkar, 11 Nov). New videos are made for quality, not volume.

## vidIQ / YouTube Analytics facts (14 Oct–11 Nov 2026)
- Of 7,406 Shorts views, only 1,745 were engaged views (24%). About 3 in 4 viewers swipe away at the start, so frame 0 matters most.
- Search brings the most views (4,252, 56%), ahead of the Shorts feed (3,200). Titles need the English search keyword even when the video is in Hinglish.
- Views by country: India 2,616, US 1,210, Pakistan 173.
- Playlist viewers watch 55% of a video for an average of 172 s, the best of any source. Every description links to its playlist.
- In 28 days: 8 subscribers gained, 0 shares. Long videos gained 0 subscribers with an average view duration of 24.5%.

## Shorts (≤40 s)
1. **Frame 0:** a big `d.problem` headline of 2–6 words is visible from the very first frame, with no fade-in. The problem is also both on screen and in the first spoken words. The first beat is a `hook` beat of at most 16 words, and it has a problem or curiosity cue ("?", kyon, galat, fix, kaun, sach).
2. **Broad framing:** the hook is a problem any builder relates to ("AI call bina bataye fail ho rahi hai?"), not jargon ("Disconnected ≠ Completed"). The jargon goes in the explanation.
3. **Template:** 0–2 s problem / 2–10 s why / 10–30 s fix / last line loops back to the hook.
4. **No outro:** no "save / like / subscribe" beat. The last line hands off to the first frame so the Short replays.
5. **Pacing:** each beat is ≤6.5 s, with a new visual every 2–4 s. Pauses between beats are 0.10 s, the tail is 0.35 s, and TTS silence is trimmed from both ends of every line.
6. **Series:** keep the header series label consistent, e.g. "AI FIX #12". Viewers who recognise a series subscribe.

## Long videos (target 6–8 min)
1. Open on the hook (≤22 words) that names the stakes. No intro, no greeting, no logo sting.
2. Use chapter beats every 60–90 s. The description gets timestamps automatically.
3. The CTA comes at the end only, with one line and the channel promise.

## Packaging (all videos)
- **Title and thumbnail text:** English only (Omkar, 12 Nov; international audience). Title ≤50 characters. Write it and put the English search keyword in it (`search_kw`). Lead with the result or the curiosity, avoid internal jargon, and keep the keyword early.
- **Thumbnail hook:** ≤4 words, high contrast, and complementary to the title. It must not repeat the title's words.
- **Facts:** only from official docs. No fake urgency.

## Manual steps (Omkar, in YouTube Studio; the API can't do these)
- **Related video:** on every top Short, set the "Related video" to its long video.
- **Pinned comment:** pin one question as a comment on each new video, and reply to comments in the first hour.

## v4 additions (Omkar, 16 Nov 2026)
- Niche: AI voice agents only (Bolna, ElevenLabs Agents, calling agents). Kling / Muse / Claude Motion / ChatGPT-vs comparisons are held.
- Cadence: 1 long a day (19:00 IST) + up to 4 Shorts (09:00, 13:00, 17:30, 21:00 IST).
- Thumbnails: hook-first, 2-4 huge words naming the problem ("AGENT CUTS OFF?", "STOP THIS MISTAKE"), one face/object, high contrast. Honest: the video must deliver what the thumbnail says.
- Long videos: 6-8 min, retention-first. Open with the problem in 5 s, a new hook or payoff every 20-30 s, show the fix live, no padding.
- Shorts: problem on frame 0, Hinglish narration, English title with the search keyword.

## Viral audit (4 Dec 2026) — applies to every new Short and long video
- Studio data: Omilabs Shorts get 85.6% of views from search and only 11.3% from the Shorts feed; average viewed 33.7%, stayed-to-watch 48.3%. The feed is not picking them up.
- Short: the problem as on-screen text on frame 0, the answer starts by second 3, total 20–30 s, ends looping back to frame 0 (no outro). Target stayed-to-watch ≥60%.
- Vary the visual format from Short to Short (screen walkthrough, big-number card, before/after audio, myth vs fact), never the same template twice in a row.
- Long: give the answer in the first 30 s, 4–6 min, chapters in the description. Long CTR is 3.8% and average view duration 1:13: the title leads with the searched words, and the thumbnail has ≤4 words.

## Language update (Omkar, 8 Dec 2026)
- **Shorts: English only** — English narration (Edge TTS `en-US-AndrewNeural`, `lang: "en"`) with English word-timed subtitles burned in (the Shorts engine's live caption line). Card text in English too. See `specs_en.py`.
- Long videos stay Hinglish until Omkar says otherwise.

## English only (Omkar, 9 Dec 2026) — overrides the Hinglish rules above
- **Every new video is English only: Shorts AND long videos.** English narration (Edge TTS `en-US-AndrewNeural`, `lang: "en"`), English on-screen text, English titles, descriptions and thumbnails.
- **No Hindi text anywhere:** no Devanagari script and no Hinglish/Roman-Hindi lines in narration, cards, chapters or captions.
- Example: `specs_dt.py` (av18e long + dt001e–dt003e Shorts).

## Topic mix from retention data (12 Dec 2026 audit) — applies to every new Short
Studio, last 7 days: practical "do X with a tool" Shorts keep viewers, news/price Shorts lose them.
- Kept ≥70% stayed-to-watch: "ElevenLabs SRT: Subtitles from Any Video" (80%), "Find Any ElevenLabs Voice from an Audio Clip" (89%), "Scribe v3: Better Speech to Text" (86%), "ElevenLabs Dubbing: Dub Any Video" (71%).
- Lost viewers (4–25%): "AI Agent Touched the Wrong File? Add Guardrails" (4%), "Why Your AI Agent Talks But Never Acts" (13%), "Gemini Live Translate" (15%), "Gemini 4 Live 0.39s" (17%), "GPT-6.2 Astra vs Sol price" (25%), "Claude Managed Agents on AWS" (25%).
- Rule: at least 3 of every 4 new Shorts are a practical how-to: one concrete task, a tool most viewers can open, the result shown in the first 2 s ("Turn any video into subtitles in 20 seconds"). Model/price news goes into the long video, not a Short, unless the Short shows the model doing something.
- Show the result on screen (before/after audio, the generated file, the finished subtitles), not cards about it.
- Long videos: open on the finished result, then the steps; chapters; 4–6 min.

## Comparison / ranking thumbnails (Omkar 14 Dec 2026, reference: "The CRAZIEST GTA 6 Streamer Clips")
- One big, sharp hero visual full-bleed (the tools' real output side by side, or the winning result), a 1–3 word SHOUT in huge white heavy font with thick black outline top-left ("4X CHEAPER?", "CLEAR WINNER!"), a red curved arrow from the text to the key detail, tool logos top-right, and a row of expressive faces / Omi poses along the bottom. Same generator idea as omilabs-render gta6/rank/cover.py.

## Research → video rule (Omkar, 15 Dec 2026)
- Every new AI update the every-2-days "Omilabs – New AI model" task finds in research becomes at least one Short (how-to or "the model does X" framing, official facts only), made, rendered and scheduled in the same run. Research is never only reported.
- Update Shorts take the earliest free Short slots (front of `_order` in the publisher's hinglish_v2.py); evergreen how-to Shorts fill the rest so at least 6 days of Shorts stay queued (2 a day). The biggest update of the run also gets the long video.

## News rule + news style (Omkar, 27 Dec 2026)
- Big AI news (not only launches: safety reports, incidents, viral AI stories) becomes a strictly factual Short without asking; facts only from the company's own page. News dated today goes live today (publisher CLAUDE.md §24).
- Style: `style: "news"` in the Short spec (set via `U.EXTRA` in the batch file, see `specs_ui.py`) renders the `OmiNews` composition: animated robot story scenes (hook/pair/crowd/solo with props chip, poem, laptop, baby, globe, heart), our own source headline cards (`headline`), `counter`, `terminal`, red `pause` stamp, `alert` ("PLOT TWIST"), yellow/black story title, pop badges (`d.badge`), white captions with a black stroke where the spoken word turns yellow. Reference: the "AI Agents Wedding" Short Omkar shared (youtube.com/shorts/eqvcKNvxegg). English only, ~45-60 s (qa cap 60 s for news), loop question at the end, no outro.
- Never copy screenshots of other outlets; the headline card cites the official source by name and date.
- All news Shorts go into the "AI News & Reports" playlist (publisher hinglish_v2.py NEWS_SERIES).

## TRAP formula (Omkar, 2 Jan 2027) — Omilabs only, every new Short and long video (NOT GTA 6 Moments)
Source: the "Trap Your Viewers, Double Watch Time" reference Short Omkar sent. Overrides older lines that say "answer by second 3" or "the last line loops back to the hook".
- **T — Tease and payoff: promise it first.** Line 1 shows the problem on frame 0 AND promises the payoff ("one setting fixes this, I'll show you at the end"). The promise is specific and honest; the video must deliver exactly that.
- **R — Re-hook every 15–20 s.** A new open loop or raised stakes ("but most people change the wrong one", "the real trick is next") with a new visual. Shorts: one re-hook in the middle (about 10–15 s). Long: every 15–20 s, at least one per chapter.
- **A — Answer it late, not in the middle.** Show the result/stakes early, hold the key answer (the setting, the step, the verdict) until the end: Shorts ≥60% in, long ≥70% in. Context, why and setup fill the middle.
- **P — Push to the next video right after the payoff.** The beat right after the answer sends the viewer to the next video: Shorts → "full setup in the related video" (Omkar sets Studio's Related video to the matching long guide); long → the end-screen video / next part. Turn one view into two. No "like/subscribe" outro in Shorts.
- Spec helpers (`specs_ud.py`): wrap beats with `rh(...)` (re-hook), `pay(...)` (answer) and `push(...)` (next video). Batch files set `U.RULES = "v5"`; `qa_rules.py` then checks T/R/A/P and `make_short.py` refuses a spec that fails.
- Still apply: English only, facts only from official pages, title ≤50 chars with the search keyword, 20–30 s Shorts, beats ≤6.5 s, varied visual formats.
