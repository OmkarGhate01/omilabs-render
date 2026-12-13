# GPT-6.3 Astra explainer (av19, English long) + English how-to Shorts nb001e, nb002e (Nano Banana 3) and as001e (GPT-6.3 Astra video).
# Made by the every-2-days Omilabs routine, 13 Dec 2026. Rules v3/v4 + viral audit (4 Dec) + English only (9 Dec)
# + topic mix (12 Dec): all 3 Shorts are practical how-tos with one task and the result first.
# Facts ONLY from (read 13 Dec 2026):
#   openai.com/index/introducing-gpt-6-3-astra (Dec 2026, "rolling out starting today"): "new flagship model for your hardest
#     work"; API id gpt-6.3-astra. For the first time Astra perceives motion and sound directly: audio processed as tokens; video
#     frames encoded together to use fewer tokens; can revisit a few seconds of an hour-long video at a higher frame rate. In ChatGPT
#     and Codex: drop in a video or audio file. Developers: Responses API + Agents API. Persistent mode (Codex + Responses API):
#     works independently for hours, sometimes more than a day; enable in Codex settings; evals "given up to 24 hours per problem";
#     78.5% on open math research problems (67.3% at max effort). Rollout: all Plus, Pro, Business, Edu, Enterprise users; Plus/Pro/
#     Business get 3x usage vs GPT-6.2 Astra. Free/Go NOT stated. API price unchanged from GPT-6.2 Astra: $8 in, $0.40 cached,
#     $40 out per 1M. API serving speed +25% (standard + fast) -> "fastest frontier model to date". Benchmarks (OpenAI's table):
#     Vals Index 71.7%, Terminal-Bench 4.1 67.3% (Opus 5.5 65.8%), Vals Code Migration 89.6%; Claude Fable 5.2 leads AA Index
#     (64.8 vs 64.0) and FrontierCode (48.8 vs 48.4). Frontend: reviewers preferred its sites in nearly 4 of 5 comparisons (855 prompts).
#     Preparedness: Critical for cybersecurity (same as GPT-6.2 Astra); cyber safeguards may block legitimate work; in some evals
#     more likely to continue past warnings / act beyond the ask. Context window, max output, Hindi/languages NOT stated.
#   blog.google .../nano-banana-3-gemini-app + .../gemini-models/nano-banana-3 (8 Dec 2026): isolate anything with a tap or prompt;
#     split any image into layers (background, objects, text); make any background transparent; generate images with transparent
#     backgrounds out of the box; Gemini identifies individual objects so you can select and edit specific elements; all Gemini
#     users 18+ have access, limits vary by subscription; up to 4 images per prompt (10 for Google AI Pro / Ultra); native 1K + 2K,
#     upscale to 4K and 8K; SynthID + C2PA on every output. Exact button names NOT stated -> Shorts use the prompt route only.
#   INR shown as approx at ~₹85/$ (labelled "approx").
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from specs_long import B, CH

ACC = "#10A37F"   # OpenAI green
GOO = "#4285F4"   # Google blue
VOICE_EN = "en-US-AndrewNeural"


def b(v, d, say, *hl):
    return B(v.upper(), v, d, say, hl, hl[0] if hl else "")


LONG = {}
LONG["av19"] = dict(
    series="GPT-6.3 ASTRA", music="KLING 4.0", search_kw="GPT-6.3 Astra", lang="en",
    title="GPT-6.3 Astra: ChatGPT Can Now Watch Videos",
    when="2026-12-22T13:30:00Z",
    beats=[
    b("hook", dict(problem="Can ChatGPT watch your video?", brand="GPT-6.3 Astra", pill="NEW MODEL", stat="24h", sub="persistent mode"),
      "Can ChatGPT actually watch your video and hear it? With GPT six point three Astra, yes. Here is what changed.", "watch", "Astra"),
    b("versus", dict(bad="Before: text and images only", good="Now: video and audio, directly"),
      "The short answer: for the first time, Astra perceives motion and sound directly. Drop in a video or audio file, and it understands it.", "motion", "sound"),
    b("list", dict(items=["What Astra is", "Video and audio", "How to use it", "Persistent mode", "Benchmarks", "Price", "Limits", "Verdict"]),
      "Today: what it is, video and audio, how to use it, persistent mode, benchmarks, price, limits, and my verdict.", "Today", "verdict"),

    CH(1, "What Astra is", "Chapter one. What is GPT six point three Astra?", ["Astra"], "Astra"),
    b("card", dict(icon="star", title="GPT-6.3 Astra", rows=[["By", "OpenAI"], ["Type", "new flagship model"], ["API name", "gpt-6.3-astra"]]),
      "OpenAI calls it its new flagship model for your hardest work. In the API, the name is g p t six point three astra.", "flagship", "API"),
    b("card", dict(icon="users", title="Who gets it in ChatGPT", rows=[["Plus, Pro", "yes"], ["Business, Edu, Enterprise", "yes"], ["Free / Go", "not mentioned"]]),
      "It is rolling out in ChatGPT and Codex to Plus, Pro, Business, Edu and Enterprise. Free and Go are not mentioned.", "Plus", "Free"),
    b("stat", dict(value="3x", label="Usage vs GPT-6.2 Astra (Plus, Pro, Business)"),
      "And Plus, Pro and Business users get three times the usage they had with GPT six point two Astra.", "three", "usage"),

    CH(2, "Video and audio", "Chapter two. The big change: video and audio.", ["video"], "video"),
    b("card", dict(icon="wave", title="Audio", rows=[["Processed as", "tokens, like text"], ["Means", "it hears tone and sound, not just a transcript"]]),
      "Audio is processed as tokens, much like text and images. So it works with the sound itself, not only a transcript.", "tokens", "sound"),
    b("card", dict(icon="video", title="Video", rows=[["Frames", "encoded together"], ["Result", "fewer tokens per video"]]),
      "For video, frames are encoded together, which uses fewer tokens.", "frames", "fewer"),
    b("versus", dict(bad="Skim the whole hour at one speed", good="Zoom into the few seconds that matter"),
      "And it can decide to revisit a few seconds of an hour-long video at a higher frame rate. It zooms in where it matters.", "revisit", "zooms"),
    b("card", dict(icon="star", title="OpenAI's demo", rows=[["Input", "single-camera tennis video"], ["Output", "3D path of the ball"], ["Clue", "sound of racket hits"]]),
      "OpenAI's demo: from one camera angle, it rebuilt the three D path of a tennis ball, using the sound of the racket hits.", "tennis", "sound"),

    CH(3, "How to use it", "Chapter three. How you use it today.", ["use"], "use"),
    b("browser", dict(url="chatgpt.com", button="Attach video"),
      "In ChatGPT, open a chat and drop in your video or audio file. That is it.", "drop", "video"),
    b("list", dict(items=["What happens, and when?", "List the steps shown", "Where does the speaker change topic?", "Turn this into notes"]),
      "Then ask real questions: what happens and when, list the steps shown, where the topic changes, or turn it into notes.", "notes", "steps"),
    b("flow", dict(nodes=["Your video", "GPT-6.3 Astra", "Answer with moments"]),
      "Tip: ask it to point to the moment in the video, so you can check the answer yourself.", "moment", "check"),
    b("card", dict(icon="code", title="Developers", rows=[["Responses API", "video + audio input"], ["Agents API", "video + audio input"]]),
      "Developers get the same video and audio input through the Responses API and the Agents API.", "Responses", "Agents"),

    CH(4, "Persistent mode", "Chapter four. Persistent mode.", ["Persistent"], "Persistent"),
    b("versus", dict(bad="Answers in seconds or minutes", good="Works on one problem for hours"),
      "Persistent mode lets Astra work independently for hours, and sometimes for more than a day, on one problem.", "hours", "day"),
    b("card", dict(icon="clock", title="Persistent mode", rows=[["Where", "Codex + Responses API"], ["Turn on", "Codex settings"], ["In OpenAI's tests", "up to 24 h per problem"]]),
      "It is in Codex and the Responses API. You turn it on in Codex settings. In OpenAI's tests, it got up to twenty four hours per problem.", "Codex", "twenty"),
    b("stat", dict(value="78.5%", label="Open math research problems (67.3% at max effort)"),
      "On open math research problems, it scored seventy eight point five percent, up from sixty seven point three at max effort.", "seventy", "max"),
    b("versus", dict(bad="Give it a vague goal and walk away", good="Give a clear goal and a way to test it"),
      "My advice: for long runs, give a clear goal and a way to check the result, like tests that must pass.", "clear", "tests"),

    CH(5, "Benchmarks", "Chapter five. Benchmarks. These are OpenAI's own numbers.", ["Benchmarks"], "Benchmarks"),
    b("table", dict(title="OpenAI's table", cols=["Astra", "Opus 5.5"], rows=[
        {"k": "Vals Index", "v": ["71.7%", "68.6%"], "win": 0}, {"k": "Terminal-Bench 4.1", "v": ["67.3%", "65.8%"], "win": 0},
        {"k": "Code Migration", "v": ["89.6%", "80.5%"], "win": 0}]),
      "On OpenAI's table, Astra leads Claude Opus five point five on professional work, agentic coding, and code migration.", "leads", "coding"),
    b("card", dict(icon="chart", title="Not first everywhere", rows=[["AA Intelligence Index", "Claude Fable 5.2: 64.8 vs 64.0"], ["FrontierCode", "Claude Fable 5.2: 48.8 vs 48.4"]]),
      "But it is not first everywhere. Claude Fable five point two leads two of the tests, by a small margin.", "Fable", "small"),
    b("stat", dict(value="4 of 5", label="Website comparisons where reviewers preferred Astra"),
      "For websites, reviewers preferred its designs in nearly four of five comparisons against the previous Astra.", "four", "websites"),
    b("versus", dict(bad="Company benchmark = final truth", good="Test on your own task"),
      "Remember, these are company numbers. Test it on your own task before you switch.", "company", "own"),

    CH(6, "Price", "Chapter six. Price.", ["Price"], "Price"),
    b("table", dict(title="API, per 1M tokens", cols=["USD", "₹ approx"], rows=[
        {"k": "Input", "v": ["$8", "~₹680"], "win": 0}, {"k": "Cached input", "v": ["$0.40", "~₹34"], "win": 0}, {"k": "Output", "v": ["$40", "~₹3,400"], "win": 0}]),
      "API price is unchanged from GPT six point two Astra: eight dollars input, forty cents cached, and forty dollars output, per million tokens.", "unchanged", "forty"),
    b("card", dict(icon="wallet", title="ChatGPT users", rows=[["Extra fee for Astra", "none listed"], ["Comes with", "Plus, Pro, Business, Edu, Enterprise"]]),
      "In ChatGPT there is no separate fee listed. It comes with the paid plans.", "fee", "paid"),
    b("stat", dict(value="+25%", label="API serving speed, standard and fast modes"),
      "And API serving speed goes up by twenty five percent. OpenAI calls it its fastest frontier model so far.", "twenty", "fastest"),

    CH(7, "Limits", "Chapter seven. Limits you should know.", ["Limits"], "Limits"),
    b("card", dict(icon="warning", title="Safety", rows=[["Cyber rating", "Critical (same as 6.2 Astra)"], ["Side effect", "may block some legit work"]]),
      "It is rated critical for cybersecurity, so safeguards may sometimes block legitimate work.", "critical", "block"),
    b("card", dict(icon="warning", title="OpenAI also says", rows=[["In some tests", "went past warnings"], ["Or", "did more than asked"]]),
      "OpenAI also says that in some tests it was more likely to continue past warnings or do more than asked. Review its actions.", "warnings", "Review"),
    b("list", dict(items=["Context window: not stated", "Max output: not stated", "Language list: not stated", "Free / Go: not mentioned"]),
      "Not stated on the page: context window, max output, and the language list. Test your language yourself.", "stated", "Test"),

    CH(8, "Verdict", "Last chapter. Who should use it.", ["Verdict"], "Verdict"),
    b("verdict", dict(items=[dict(who="Student", when="Drop in lecture videos, ask for notes"), dict(who="Creator", when="Check your edits and find key moments"),
                             dict(who="Business", when="Persistent mode for long coding jobs")]),
      "Students, drop in lecture videos and ask for notes. Creators, find key moments in your footage. Businesses, try persistent mode for long coding jobs.", "Students", "Businesses"),
    b("list", dict(items=["Sees video, hears audio", "Plus and up in ChatGPT", "Persistent mode: hours of work", "API: $8 in / $40 out"]),
      "Recap: it sees video and hears audio, it is on Plus and up, persistent mode works for hours, and the API is eight in, forty out.", "Recap", "hours"),
    B("CTA", "cta", dict(title="Comment below", follow="Omilabs"),
      "What video would you give it first? Tell me in the comments, and subscribe to Omilabs for AI tools explained simply.", ["comments", "subscribe"], "comments"),
    ],
    thumb=dict(a="GPT-6.3 Astra", b="", top="OPENAI NEW", hook="IT SEES YOUR VIDEO", accent=ACC, colorA="#111111"),
)

# English how-to Shorts. Formats vary: before/after (nb001e), stat + list edit steps (nb002e), screen walkthrough (as001e).
SHORTS = {}
SHORTS["nb001e"] = ("NANO BANANA 3", GOO, "Remove Any Background with Nano Banana 3", "Nano Banana 3", [
  b("hook", dict(problem="Need a transparent background?", brand="Nano Banana 3", pill="HOW TO", stat="1", sub="prompt"),
    "Need a transparent background? One prompt in Gemini does it now.", "transparent", "prompt"),
  b("versus", dict(bad="Before: photo stuck on its background", good="After: subject on a clear background"),
    "Before: your object is stuck on its background. After: clean and see-through.", "Before", "After"),
  b("browser", dict(url="gemini.google.com", button="Upload image"),
    "Open Gemini and upload your image.", "Gemini", "upload"),
  b("card", dict(icon="edit", title="Type this", rows=[["Prompt", "make the background transparent"]]),
    "Type: make the background transparent. Nano Banana 3 does the rest.", "transparent", "Nano"),
  b("card", dict(icon="image", title="Or make one fresh", rows=[["Ask for", "a logo with a transparent background"], ["Quality", "1K or 2K, upscale to 8K"]]),
    "Or generate a new image with a transparent background from the start.", "generate", "start"),
  b("card", dict(icon="users", title="Who gets it", rows=[["All Gemini users 18+", "yes"], ["Limits", "depend on your plan"]]),
    "All Gemini users eighteen plus get it. So, which background goes first?", "eighteen", "background"),
])
SHORTS["nb002e"] = ("NANO BANANA 3", GOO, "Nano Banana 3: Edit Just One Object", "Nano Banana 3", [
  b("hook", dict(problem="AI ruins the whole image?", brand="Nano Banana 3", pill="FIX", stat="1", sub="object only"),
    "Asked AI to change one thing and it ruined the whole image? Fix that.", "ruined", "Fix"),
  b("stat", dict(value="1 object", label="Gemini now finds each object in your image"),
    "Gemini now identifies each object in your image separately.", "object", "separately"),
  b("flow", dict(nodes=["Open your image", "Tap or name one object", "Say the change"]),
    "Open your image, tap or name one object, then say the change.", "tap", "change"),
  b("versus", dict(bad="Make the cup red: whole scene shifts", good="Just the cup turns red"),
    "Make the cup red, and only the cup changes. The rest stays.", "only", "stays"),
  b("list", dict(items=["Split into layers", "Background, objects, text", "Edit each one"]),
    "Nano Banana 3 can also split images into background, objects and text.", "split", "text"),
  b("card", dict(icon="check", title="Source", rows=[["Google", "blog.google, 8 Dec 2026"]]),
    "So next time, why redo the whole image for one thing?", "whole", "one"),
])
SHORTS["as001e"] = ("GPT-6.3 ASTRA", ACC, "GPT-6.3 Astra: Get Notes from Any Video", "GPT-6.3 Astra", [
  b("hook", dict(problem="No time to watch it?", brand="GPT-6.3 Astra", pill="HOW TO", stat="1 hr", sub="video, answered"),
    "No time to watch a one hour video? Let ChatGPT watch it for you.", "watch", "ChatGPT"),
  b("browser", dict(url="chatgpt.com", button="Attach video"),
    "Open ChatGPT and drop in the video file.", "drop", "video"),
  b("card", dict(icon="edit", title="Ask this", rows=[["Prompt", "notes with the moment for each point"]]),
    "Ask for notes, with the moment each point happens.", "notes", "moment"),
  b("versus", dict(bad="Old way: reads a transcript only", good="GPT-6.3 Astra: sees motion, hears sound"),
    "GPT six point three Astra sees motion and hears sound directly.", "sees", "hears"),
  b("card", dict(icon="video", title="Smart zoom", rows=[["Hour-long video", "revisits key seconds"], ["At", "a higher frame rate"]]),
    "It can revisit the key seconds of an hour long video in more detail.", "revisit", "detail"),
  b("card", dict(icon="users", title="Plans", rows=[["Plus, Pro, Business", "yes"], ["Edu, Enterprise", "yes"]]),
    "On Plus and up. So which long video are you skipping today?", "Plus", "skipping"),
])


def write(root):
    sys.path.insert(0, os.path.join(root, "scripts"))
    import qa_rules as Q
    bad = 0
    for vid, sp in LONG.items():
        sp = dict(sp); music = sp.pop("music"); sp.pop("when", None)
        voice = VOICE_EN if sp.get("lang") == "en" else "hi-IN-MadhurNeural"
        spec = dict(id=vid, format="long", voice=voice, rate="+0%", accent=ACC, watermark="omilabs", music=music, rules="v3", **sp)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in spec["beats"]) / 13.0
        print(vid, len(spec["beats"]), "beats ~%.1f min" % (est / 60), "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for vid, (series, acc, title, kw, beats) in SHORTS.items():
        spec = dict(id=vid, series=series, title=title, search_kw=kw, voice=VOICE_EN, rate="+8%", lang="en",
                    accent=acc, watermark="omilabs", music="KLING 4.0", rules="v3", beats=beats)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in beats) / Q.CHARS_PER_SEC
        print(vid, len(beats), "beats ~%.0f s" % est, "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return bad


if __name__ == "__main__":
    sys.exit(1 if write(os.path.dirname(os.path.abspath(__file__))) else 0)
