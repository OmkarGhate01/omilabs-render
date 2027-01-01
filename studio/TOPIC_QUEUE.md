# Topic queue from Google Search Console (12 Nov 2026, last 3 months)

Google web search shows our videos for these queries. Some have no dedicated video, and some have one that ranks badly. They are listed in priority order. Every title needs the English keyword, and the facts must come from official docs.

| # | Video (long + 2 Shorts) | Queries seen (impressions, avg position) |
|---|---|---|
| 1 | IVR vs AI Voice Agent: How to Replace Your IVR | ivr vs voicebot (8, 86), ivr vs ai phone agent (7, 61), ai voice agent vs ivr, how to replace ivr with ai, voicebot alternative to ivr, ai ivr, iva vs ivr, ivr bot... about 25 related queries, all ranking 50–99 |
| 2 | Exotel vs Bolna AI (+ Twilio, Plivo) | exotel vs bolna ai (6, 7.5), exotel vs twilio, exotel vs plivo, twilio vs exotel |
| 3 | Bolna AI Pricing Explained (+ alternatives) | bolna pricing (23, 21), bolna ai alternatives (4, 22) |
| 4 | How to Get and Use Claude Motion | how to use / get claude motion, claude motion not showing (about 10 queries, ranking ~10–11) |
| 5 | ElevenAPI Explained: Start in 5 Steps | elevenapi (79, 7), 11 api |
| 6 | Eleven Creative vs Eleven Agents | eleven creative vs eleven agents (5, **1.4**): already ranks, so make a long video |
| 7 | Voice AI Latency: Why Your Agent Is Slow | voice ai latency (5, 48), voice agent latency, time-to-first-token, latency budget |
| 8 | Multilingual / Hindi Voice Agent Test | test hindi voice agents (3, 5), multilingual voice bot, dialect ai calling agent |
| 9 | ElevenLabs Subtitles / Video to Text | elevenlabs srt, subtitles elevenlabs, elevenlabs video to text |
| 10 | DLT Compliance for AI Calling in India | dlt compliance ai voice calling (2, 47) |

## From Google Search Console (web search, 3 months to 29 Nov 2026) — priority for the next Omilabs videos
Impressions grew from ~29/day (late Oct) to ~307/day (late Nov); 6,761 impressions, 32 clicks (CTR 0.47%), average position ~15.
People search for these, but Omilabs ranks low or has no dedicated video:
1. "ai voice calling agent india" (114 imp, pos 93) + "best ai calling agent india" (83, pos 83) → long: "Best AI Calling Agent in India 2026: Bolna vs Exotel vs others" (price ₹/$, quality test, Hindi support, best-for, alternatives, scorecard).
2. "bolna pricing" (36, pos 20) + "bolna ai pricing" → Short + long refresh: real per-minute cost in ₹ from official pricing page.
3. "voice ai latency" (42, pos 23) + "voice agent latency" (14, pos 22) → troubleshooting Short "AI call mein 2 sec delay? Fix".
4. "exotel vs bolna ai" (17, pos 12) → comparison Short/long.
5. "how voice ai integrates with crm systems" (pos 1.9) / "how to connect ai voice bots to crm" (pos 19) → long "AI voice agent ko CRM se kaise jodein".
6. "ai booking agent" (34, pos 67) + "automated phone booking system" (19, pos 63) → Short "AI se appointment booking calls".
Packaging: put the exact search phrase at the start of the title; e001 ranks #4.8 for "elevenapi"/"eleven api" but gets ~0 clicks → titles must lead with the searched words.

## From The Batch newsletter (Omkar, 4 Dec 2026) — fact-check each from the official source before writing
1. **Long + 2 Shorts: "What Is an Agent Harness? Build One (Simple Explainer)"**. Best fit for the channel (AI agents). Cover: LLM + tools + guardrails + memory, the file-organizer example, how a voice agent is also a harness (Bolna/ElevenAgents). Source: deeplearning.ai/courses/agent-harness-engineering (free course by Andrew Ng) + its OpenWorker Harness SDK repo. Credit the course; no copied material.
2. **Long + Short: "GPT-6.2 Astra vs GPT-6.2 Sol: Price, Speed, Which to Use"**. Trending model news. Price per 1M tokens in $ and ₹, the >272K-token surcharge, Ultrafast mode cost, 5 reasoning levels, best-for verdict. Source: OpenAI's announcement + API pricing page, Artificial Analysis for benchmarks (cite).
3. **Short: "AI Just Helped Prove a 167-Year-Old Math Problem?"** (Riemann Hypothesis, Claude + Lean). Must say "claimed, Lean-verified, human review ongoing" — no overclaiming. Source: Anthropic/Alpöge announcement + Lean/Mathlib check.
Skipped (off-niche): Java4Shell security bug, VeriPhy video-physics paper.

## AI updates covered / skipped (15 Dec 2026 routine, window 1-15 Dec)
Covered in `specs_ud.py` (21 Shorts, ids ending in f, + long av20c): Gemini agent, Gemini Live agent, Gemini in Chrome skills, Gemini connected apps, Gemini Transcribe 1, ChatGPT Skydive, dotmail for dots, Claude Duet, Claude Explore, ElevenAI (dictation + meeting notes), ElevenLabs Dubbing v2.5, Canva Cora, Midjourney V9, Fish Audio S3 Pro, Copilot Fusion, Muse Ember 1.1, DeepSeek V4.1-Flash-1214, Qwen4-35B local, Cohere Transcribe 2, FLUX 3.1 Video.
Not made, no official page read yet (check again next run): ElevenLabs Orbit (only an X post), ElevenLabs speech-to-text speaker names, Codex Capture plugin, Hermes Agent 1.0, HappyWan video, MiniMax M4, Ideogram 4.6 Dev, Google AI Ultra in coding agents, Claude Auto model picker, ChatGPT Privacy Center.
Skipped as research / enterprise / niche: GPT-6.2 Cyber, CellGemma, MedGemma 2, AlphaFold Kinome, Mistral Crash Dynamics, Chronos-3, SPECTER3, Inkling 2 base, robot and embodied models, small regional models.
Engine lessons: cards are limited to 2-3 short rows in long videos (taller ones cover the caption); hook accents must be bright (dark ones vanish on the black hook card). pkg/* branches can't be deleted from a cloud session: rename the item to re-render.

## AI updates covered / skipped (19 Dec 2026 routine, window 14-18 Dec)
Covered in `specs_ue.py` (21 Shorts, ids ending in h, + long av21): Gemini computer use on Mac (free, India), Gemini file creation, Gemini for Windows mini chat, Gemini Helium, Gemini Live Duplex 1 / Live 1, Lyria 4, Immersive Audio Overviews, GPT-Live-1.2, Claude quick write, Claude live translation, Claude widgets, Claude Design in chat, Eleven Lipsync, Voice Design v4 + remix, Muse Video 2, Muse on Instagram, Kling 4.5 Preview, Lightroom generative AI switch, Perplexity for Engineering, Mistral 5, Copilot in Xcode.
Not made, official page not readable or not open to viewers yet: HappyWan 4K/HDR, Hy Image 3.5, MiniMax M4, Runway ACE Music, Stable Audio Signature Models, ElevenLabs Orbit, ChatGPT dots on Apple Watch, Sign in with Claude, Claude multiple Google accounts, GitHub Noodles (waitlist), Inkling Interaction (US-only demo).
Skipped as research / enterprise / niche: Gemini Titanium, Gemini Decision 2, Nemotron 3.5, Perplexity Hydra/Guardian, Claude Data GA, Claude Conjectures, pi-1 robotics, Cloudflare and AWS tooling.
Writing tip: write AI, PDF, API normally in `say` (not "A I"): the caption shows the exact words.

## AI updates covered / skipped (21 Dec 2026 routine, window 14-20 Dec, items not covered on 15 or 19 Dec)
Covered in `specs_uf.py` (23 Shorts, ids ending in j, + long av22b): ElevenCreative Apps, Voice Changer v2 (accent, singing), ElevenAgents Architect self-improving, voice guardrails, Lovable native apps, Grok Build cloud Mac, Muse Interests, Muse Glimmer 1.5, Muse Realtime Voice, Inworld STT-1.5, Deepgram Flux 1.5, Claude file transfer, saved logins, Sheets, Whiteboards, voice languages, Gemini Notebook comics, Google Vids doc-to-video, Suno Spin, ChatGPT for Marketing, ChatGPT dot on Apple Watch, Perplexity install as app.
Not made, official page not read: Suno v6.1 model, Claude personal finance privacy mode (US only), ChatGPT release-notes extras (new voices, iPhone Reminders).
Skipped as research / enterprise / niche: INTELLECT-4, Matilda Quokka 1, Noetra, Apple FLiTo, Comfy Tatami, SpannerCG, Model Specializer, TinkerBench, OpenAI Agents SDK 0.28, Perplexity Teammates (Max only) and Time Machine API, Claude Code admin features, Microsoft 365 Copilot admin items.
Checking layouts without the runner: render stills locally with fake word timings; fonts.gstatic.com is blocked in the cloud session, so load Poppins from the npm package @fontsource/poppins in a scratch copy of reels.

## AI updates covered / skipped (23 Dec 2026 routine, window 20-23 Dec)
Covered in `specs_ug.py` (7 Shorts, ids ending in k, + long av23): Claude Opus 5.6, Claude Sonnet 5.6 (free default), Claude 3D Builds, Google Antigravity mobile app, Mistral Voxtral 3.1, ElevenLabs designed voices in songs, ElevenLabs early end-of-turn STT events.
Already covered earlier (not repeated): Eleven Lipsync (API now GA), Dubbing v2.5 sung vocals, Voice Design v4.
Not made, no official page readable: Kimi K3.2 Flash (only secondhand reports), Meta Muse Network (about.fb.com not readable from the cloud session).
Skipped as enterprise / vetted / niche: GPT-6.2 Cyber, OpenAI Voyager (GPT-Ada, partners only), OpenAI models on Google Cloud (announcement), Pi Roam, darktable-mcp.

## AI updates covered / skipped (25 Dec 2026 routine, window 22-25 Dec)
Covered in `specs_uh.py` (ids ending in m, + long av24): ChatGPT/Codex sound generation (sn), Kimi K3.2 Flash (kf + long av24), Claude projects messaging each other (cp). Evergreen fill: ElevenAgents pronunciation dictionary (pd), ElevenAgents speech speed (sp).
Not made, no official page readable: Devin iPhone/iPad app (only press; the App Store "devin" hit was an unrelated app), GLM-5.4 open weights (zai-org GitHub copy did not list it yet), ChatGPT meeting follow-along on macOS (help.openai.com not readable; Business/Enterprise only), Tencent Hy4.1 flash (model card not readable).
Skipped as enterprise / research / niche: ChatGPT for Financial Services, DeepMind agent security oversight (research), OnStar AI assistant (car-only), Harvey/S&P, Cognizant services, TokCAN, Codex CLI 0.180 (minor), MopMonk security LLM, TRELLIS.2 Turbo, MOBIUS-1, Caspian OCR Mini, Pangram 4.2, robotics policies. Grok 4.8 only teased.
Fetch tip: in the cloud session WebFetch only opens URLs that appeared in a WebSearch result: search for the official page first.

## AI updates covered / skipped (27 Dec 2026 routine, window 25-27 Dec)
Covered in `specs_uj.py` (ids ending in p, + long av25): Vercel AI Gateway Auto Routing (ag001p + long av25b, extended after av25 rendered at 3:29; first render vr001p had a near-white accent, invisible on the light cards, not published), DeepSeek Search API image search (di). Evergreen fill: ElevenAgents success evaluation (ev), ElevenAgents agent testing (at).
News not made, no company page: Claude spotting a likely 1968 Chinese nuclear test in an Apollo 8 photo (only an Anthropic researcher's X post + press), AI-driven cyberattacks on Chinese payment firms (press only), Claude Opus removing protein data (X post).
Already covered: Claude saved logins (specs_uf).
Skipped as niche / research / no user value: Ling 3.3 Flash, Tencent Hy4.1 flash (model cards only), Drex Max v2.5, llm-jp-4.2, Antigravity v2.43.1 (bug fix), SK hynix HBM4E, policy items.

## AI updates covered / skipped (29 Dec 2026 routine, window 27-29 Dec)
Covered in `specs_uk.py` (ids ending in q, + long av26): ElevenLabs default voices expire 31 Dec 2026 (dv001q + long av26, swap table from the help page), news: Google DeepMind cryptanalysis safeguards for Gemini Carbon/Neon (cg001q, 27 Dec). Evergreen fill: ElevenAgents transfer to a human (tr), voicemail detection (vm).
Note: ElevenLabs' access help page says not-re-routed default voices "can stop working at any time in 2027"; the default-voices page says 31 Dec 2026. Scripts quote the 31 Dec page only.
Not made, no company page: Mistral Vibe workspace intrusion (press only; Mistral's status/advisory pages show no such notice), OpenAI Birch–Swinnerton-Dyer proof claim (no openai.com page found), Claude Desktop "Umber Finch" scanner removal (X post + press), Codex prototype iPhone apps (9to5Mac only). Codex in ChatGPT mobile is from May 2026 (old).
Skipped as research / niche / no user value: DM1-Flash, C-RADIOv5-B, Duo 1.2, Unsloth/vLLM releases, Rabbit R1 pricing, regional product launches, policy and funding items.

## AI updates covered / skipped (31 Dec 2026 routine, window 29-31 Dec)
Covered in `specs_ul.py` (ids ending in r, + long av27): Qwen-Image 3.5 transparent PNG (qi001r + long av27 tutorial, Alibaba Model Studio guide updated 30 Dec), news: Google Gemini 4 Hydrogen/Carbon code copied from a test environment (ge001r, blog.google 29 Dec), news: Anthropic removes the Claude Desktop fraud prevention test (fp001r, support.claude.com). Fill: Google Labs Pillowfort sketch-to-game (pf001r, launched 3 Dec, not covered before).
Not made, no official page readable: Qwen-Audio-4 (aggregators only), Codex Cloud iPhone/iPad app previews (developers.openai.com redirects to learn.chatgpt.com, not readable), Mistral Vibe code-exposure warning, NYT report on SpaceX/Claude.
Skipped as research / enterprise / niche: MiniCPM-o 5.5, LLaDA3.0-Air, Xing4.1-Flash, MAGI-2 weights, AWS Bedrock Managed Agents preview, Google Flow agent (Ultra early access), Databricks/Modal tools, GPUs and hardware, policy items (China AI law draft, US House hearing).
Note: the Gemini breach page says "copies of code"; it never mentions weights, so no script says weights were stolen. Qwen-Image 3.5 pricing is not on the guide page: no price stated.

## AI updates covered / skipped (1 Jan 2027 routine, window 30 Dec-1 Jan)
Covered in `specs_ut.py` (ids ending in t, + long av28): Alibaba Qwen-Audio-4 (30 Dec, Model Studio release notes + voice cloning guide): voice cloning with qwen-audio-4-tts (qa), full-duplex qwen-audio-4-live (ql), speaker labels with qwen-audio-4-asr (qs), long av28 explainer. Fill: ElevenAgents multi-voice support (mv).
Note: the cloning guide's language list has no Hindi; scripts say so. No prices on the release page: none stated. Leaderboard claims (aggregators only) not used.
News not made, no company page readable: Grok 5 beta (SpaceXSI X post, blocked for fetch; spacexsi.com not in search results), ChatGPT Desktop uploading code diffs (researcher blog + X post, no openai.com page), Boswell v. Anthropic lawsuit over the Claude Desktop device check (court filing / press), Claude Sift beacon (researcher GitHub), European bank AI-enabled attacks (press), OpenAI tensor-geometry math (press; openai.com math page is from 6 Oct).
Skipped as research / niche / no user value: River-1-Base (2.66T open base model), Agnes 3.1, Xing4.1-Flash, LLaDA 3.0 Air/Live, Tencent Cube Sandbox preview, Xiaomi robotics model, funding and policy items (Manifold AI, FAA/ASI, state AI laws).

