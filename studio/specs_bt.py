# Batch of 10 English how-to Shorts (Omkar, 15 Dec 2026: "create, render and schedule" so the Shorts queue never runs empty).
# Rules v3/v4 + viral audit (4 Dec) + English only (9 Dec) + topic mix (12 Dec): every Short = one practical task, result first,
# loop ending, no outro. Visual formats rotate: before/after, screen walkthrough, step flow, big stat, list.
# Facts ONLY from (read 15 Dec 2026):
#   elevenlabs.io/docs/eleven-creative/audio-tools/voice-isolator: app elevenlabs.io/app/voice-isolator (Audio Tools); upload, drag
#     and drop or record; click "Isolate voice"; download or play back; files up to 500MB or 1 hour. Cost / free plan not stated.
#   elevenlabs.io/docs/eleven-creative/playground/sound-effects: elevenlabs.io/app/sound-effects (Playground); describe the sound;
#     duration up to 30 s or auto; Looping = seamless loop; prompt influence default 30%; 4 results per generation; History tab;
#     download MP3 (44.1kHz) or WAV (48kHz); prompt max 450 characters.
#   elevenlabs.io/docs/eleven-creative/playground/voice-changer: converts one voice into another, keeps tone and delivery; upload or
#     Record Audio; file < 50MB, max 5 minutes; cost 1000 characters per minute; whispers, sighs, laughs, cries; accent retention.
#   elevenlabs.io/blog/whats-new-in-flows (7 Dec 2026): Voice Design node creates a new voice from a text prompt or an image of a
#     character, used across every script so a character sounds the same in every scene; Studio node = multi-track timeline on the
#     canvas, export without leaving the Flow; "Describe the video you want, and the Flows Agent can build and edit the timeline in
#     one pass." elevenlabs.io/docs/eleven-creative/products/flows: "+ New Flow" from the dashboard; Flows is in Alpha;
#     "Flows Agent is available on all plans"; nodes cost credits (hover Run to see), failed node not charged.
#   blog.google Nano Banana 3 (8 Dec 2026): split any image into layers (background, objects, text); all Gemini users 18+,
#     limits vary by plan.
#   openai.com/index/introducing-gpt-6-3-astra (Dec 2026): drop a video or audio file into ChatGPT; audio processed as tokens;
#     revisits a few seconds of an hour-long video at a higher frame rate; Persistent mode in Codex + Responses API, enable in
#     Codex settings, works for hours, sometimes more than a day; Plus, Pro, Business, Edu, Enterprise.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from specs_long import B

EL = "#7C5CFF"
OAI = "#10A37F"
GOO = "#4285F4"
VOICE_EN = "en-US-AndrewNeural"


def b(v, d, say, *hl):
    return B(v.upper(), v, d, say, hl, hl[0] if hl else "")


SHORTS = {}
SHORTS["vi001e"] = ("ELEVENLABS TOOLS", EL, "Remove Background Noise from Any Audio", "Background Noise", [
  b("hook", dict(problem="Noisy audio ruining it?", brand="Voice Isolator", pill="HOW TO", stat="1", sub="click"),
    "Traffic and fan noise ruining your recording? Clean it in one click.", "noise", "click"),
  b("versus", dict(bad="Before: voice buried in noise", good="After: just the voice"),
    "Before: your voice is buried. After: only the voice is left.", "Before", "After"),
  b("browser", dict(url="elevenlabs.io/app/voice-isolator", button="Isolate voice"),
    "Open ElevenLabs Voice Isolator, upload your file, hit Isolate voice.", "upload", "Isolate"),
  b("stat", dict(value="1 hour", label="Max length per file (up to 500MB)"),
    "Files up to one hour or five hundred megabytes.", "hour", "megabytes"),
  b("card", dict(icon="check", title="Then", rows=[["Play it", "right in the app"], ["Download", "the clean file"]]),
    "Play it back or download the clean audio.", "download", "clean"),
  b("flow", dict(nodes=["Upload or record", "Isolate voice", "Download"]),
    "No file yet? Record straight from your microphone in the app.", "Record", "microphone"),
  b("card", dict(icon="wave", title="Works for", rows=[["Podcasts", "yes"], ["Interviews", "yes"], ["Film audio", "yes"]]),
    "So why is your recording still full of noise?", "noise", "still"),
])
SHORTS["nb003e"] = ("NANO BANANA 3", GOO, "Split Any Image into Layers with Nano Banana 3", "Nano Banana 3", [
  b("hook", dict(problem="Can't edit a flat image?", brand="Nano Banana 3", pill="HOW TO", stat="3", sub="layers"),
    "Can't move one thing in a flat image? Split it into layers.", "flat", "layers"),
  b("list", dict(items=["Background", "Objects", "Text"]),
    "Nano Banana 3 splits any image into background, objects and text.", "background", "text"),
  b("flow", dict(nodes=["Open Gemini", "Upload image", "Ask: split into layers"]),
    "Open Gemini, upload your image, ask it to split into layers.", "Gemini", "split"),
  b("versus", dict(bad="Flat poster: redo everything", good="Layers: move or change one part"),
    "Now move the text or swap the background without redoing it.", "move", "swap"),
  b("card", dict(icon="image", title="Great for", rows=[["Posters", "change the headline"], ["Thumbnails", "swap the background"]]),
    "Perfect for posters and thumbnails: change the headline, swap the background.", "posters", "thumbnails"),
  b("card", dict(icon="users", title="Who gets it", rows=[["Gemini users 18+", "yes"], ["Limits", "depend on your plan"]]),
    "It's for Gemini users eighteen plus. Which flat image will you split?", "eighteen", "split"),
])
SHORTS["fl001e"] = ("ELEVENLABS FLOWS", EL, "Describe a Video, ElevenLabs Flows Builds It", "ElevenLabs Flows", [
  b("hook", dict(problem="Editing takes hours?", brand="ElevenLabs Flows", pill="HOW TO", stat="1", sub="pass"),
    "Video editing takes you hours? Just describe the video you want.", "hours", "describe"),
  b("browser", dict(url="elevenlabs.io/app/flows", button="+ New Flow"),
    "Open ElevenLabs Flows and click New Flow.", "Flows", "New"),
  b("card", dict(icon="chat", title="Tell the Flows Agent", rows=[["Example", "30 s product video, upbeat voiceover"]]),
    "Tell the Flows Agent what you want in plain words.", "Agent", "plain"),
  b("flow", dict(nodes=["Your words", "Flows Agent", "Timeline built"]),
    "It builds and edits the timeline in one pass.", "builds", "one"),
  b("card", dict(icon="video", title="Studio node", rows=[["Timeline", "multi-track, on the canvas"], ["Export", "without leaving the Flow"]]),
    "Trim on the multi-track timeline and export right there.", "Trim", "export"),
  b("versus", dict(bad="Drag every clip by hand", good="Agent places clips, voice and text"),
    "No dragging every clip by hand. The agent lays it all out.", "dragging", "agent"),
  b("card", dict(icon="wallet", title="Plans", rows=[["Flows Agent", "all plans"], ["Each node", "uses credits"]]),
    "It's on all plans. So what video are you still editing by hand?", "all", "hand"),
])
SHORTS["as002e"] = ("GPT-6.3 ASTRA", OAI, "Turn a Voice Memo into a To-Do List", "Voice Memo", [
  b("hook", dict(problem="Voice memos never get done?", brand="GPT-6.3 Astra", pill="HOW TO", stat="1", sub="file"),
    "Your voice memos pile up and never get done? Fix it with ChatGPT.", "memos", "ChatGPT"),
  b("versus", dict(bad="Before: 10 rambling voice notes", good="After: one clean to-do list"),
    "Before: ten rambling voice notes. After: one clean list.", "Before", "list"),
  b("browser", dict(url="chatgpt.com", button="Attach audio"),
    "Drop the audio file into ChatGPT.", "Drop", "audio"),
  b("card", dict(icon="edit", title="Ask this", rows=[["Prompt", "make a to-do list with deadlines"]]),
    "Ask: make a to-do list with deadlines.", "to-do", "deadlines"),
  b("list", dict(items=["Tasks", "Deadlines", "Who to call"]),
    "You get tasks, deadlines, and who you need to call.", "tasks", "deadlines"),
  b("versus", dict(bad="Copy-paste a transcript", good="Just drop the audio file"),
    "No transcript needed. Just drop the audio file itself.", "transcript", "audio"),
  b("card", dict(icon="wave", title="Why it works", rows=[["GPT-6.3 Astra", "hears the audio directly"], ["Plans", "Plus and up"]]),
    "GPT six point three Astra hears audio directly. So which memo goes first?", "hears", "memo"),
])
SHORTS["sx001e"] = ("ELEVENLABS TOOLS", EL, "Make Any Sound Effect from Text", "Sound Effect", [
  b("hook", dict(problem="Can't find the right sound?", brand="ElevenLabs", pill="HOW TO", stat="4", sub="sounds per prompt"),
    "Can't find the right sound effect? Type it and make it.", "sound", "Type"),
  b("browser", dict(url="elevenlabs.io/app/sound-effects", button="Generate"),
    "Open ElevenLabs Sound Effects in the Playground.", "Sound", "Playground"),
  b("card", dict(icon="edit", title="Describe it", rows=[["Example", "person walking on grass"]]),
    "Describe it, like a person walking on grass.", "Describe", "grass"),
  b("stat", dict(value="4", label="Sound effects per generation"),
    "Hit generate and you get four versions every time.", "four", "versions"),
  b("card", dict(icon="check", title="Download", rows=[["MP3", "44.1 kHz"], ["WAV", "48 kHz"]]),
    "Download as MP3 or WAV from History.", "MP3", "WAV"),
  b("card", dict(icon="star", title="Use it for", rows=[["Videos", "footsteps, doors, whooshes"], ["Games", "UI clicks, hits"]]),
    "Use them for video edits, games, or podcast intros.", "video", "games"),
  b("card", dict(icon="clock", title="Length", rows=[["Max", "30 seconds"], ["Or", "auto"]]),
    "Up to thirty seconds. So what sound are you still searching for?", "thirty", "searching"),
])
SHORTS["as003e"] = ("GPT-6.3 ASTRA", OAI, "Find Any Moment in a Long Video with GPT-6.3", "GPT-6.3", [
  b("hook", dict(problem="Scrubbing through long videos?", brand="GPT-6.3 Astra", pill="HOW TO", stat="1 hr", sub="video"),
    "Still scrubbing an hour long video to find one moment? Stop.", "scrubbing", "Stop"),
  b("flow", dict(nodes=["Drop video in ChatGPT", "Ask: when does X happen?", "Get the moment"]),
    "Drop the video in ChatGPT and ask when something happens.", "Drop", "when"),
  b("card", dict(icon="video", title="Example question", rows=[["Ask", "when is the price shown on screen?"]]),
    "For example: when is the price shown on screen?", "price", "screen"),
  b("card", dict(icon="cpu", title="How it finds it", rows=[["Hour-long video", "revisits key seconds"], ["At", "a higher frame rate"]]),
    "GPT six point three Astra revisits the key seconds in more detail.", "revisits", "detail"),
  b("list", dict(items=["Lectures", "Meetings", "Tutorials"]),
    "Works for lectures, meeting recordings and long tutorials.", "lectures", "tutorials"),
  b("card", dict(icon="users", title="Plans", rows=[["ChatGPT", "Plus, Pro, Business, Edu, Enterprise"]]),
    "You need Plus or a higher plan for GPT six point three Astra.", "Plus", "Astra"),
  b("versus", dict(bad="Trust the answer blindly", good="Jump to the moment and check"),
    "Jump to that moment and check it. So, still scrubbing?", "check", "scrubbing"),
])
SHORTS["vc001e"] = ("ELEVENLABS TOOLS", EL, "Voice Changer: New Voice, Same Emotion", "Voice Changer", [
  b("hook", dict(problem="Want a different voice?", brand="Voice Changer", pill="HOW TO", stat="5 min", sub="max per clip"),
    "Want your recording in a different voice, same emotion? Here's how.", "different", "emotion"),
  b("versus", dict(bad="Text to speech: flat delivery", good="Voice changer: your timing and emotion"),
    "Voice changer keeps your tone and delivery, just changes the voice.", "tone", "voice"),
  b("flow", dict(nodes=["Voice changer", "Upload or record", "Pick a voice", "Generate"]),
    "Open Voice changer, upload or record, pick a voice, generate.", "record", "generate"),
  b("list", dict(items=["Whispers", "Sighs and laughs", "Your accent"]),
    "It keeps whispers, sighs, laughs and your accent.", "whispers", "accent"),
  b("card", dict(icon="chat", title="Best use", rows=[["Fix", "one wrong word"], ["Make", "character voices"]]),
    "Use it to fix one bad line or make character voices from your own acting.", "fix", "character"),
  b("card", dict(icon="warning", title="Limits", rows=[["Length", "max 5 minutes"], ["File", "under 50MB"], ["Cost", "1,000 characters / min"]]),
    "Max five minutes. So whose voice will you try first?", "five", "voice"),
])
SHORTS["fl002e"] = ("ELEVENLABS FLOWS", EL, "Make a Voice from a Character Image", "Character Image", [
  b("hook", dict(problem="What does your character sound like?", brand="ElevenLabs Flows", pill="HOW TO", stat="1", sub="image"),
    "What would your character sound like? Make the voice from its picture.", "character", "picture"),
  b("browser", dict(url="elevenlabs.io/app/flows", button="+ New Flow"),
    "Open ElevenLabs Flows and click New Flow.", "Flows", "New"),
  b("flow", dict(nodes=["Character image", "Voice Design node", "New voice"]),
    "In ElevenLabs Flows, add a Voice Design node and give it the image.", "Voice", "image"),
  b("card", dict(icon="edit", title="No image?", rows=[["Use", "a text prompt instead"]]),
    "No image? Describe the voice in a text prompt.", "text", "prompt"),
  b("versus", dict(bad="Different voice in every scene", good="Same voice across every script"),
    "Use that voice across every script, so the character sounds the same.", "same", "every"),
  b("list", dict(items=["Cartoon mascot", "Game hero", "Story narrator"]),
    "Great for a cartoon mascot, a game hero, or a story narrator.", "mascot", "narrator"),
  b("card", dict(icon="check", title="Source", rows=[["ElevenLabs", "What's New in Flows, 7 Dec 2026"]]),
    "So which character gets a voice first?", "character", "first"),
])
SHORTS["sx002e"] = ("ELEVENLABS TOOLS", EL, "Make a Seamless Loop Sound for Your Video", "Loop Sound", [
  b("hook", dict(problem="Background sound cuts off?", brand="ElevenLabs", pill="FIX", stat="0", sub="gaps"),
    "Your background sound cuts off with a jump? Make it loop.", "cuts", "loop"),
  b("versus", dict(bad="Hard cut when it repeats", good="Ending blends into the start"),
    "With Looping on, the end blends into the start. No gap.", "Looping", "gap"),
  b("browser", dict(url="elevenlabs.io/app/sound-effects", button="Looping"),
    "In ElevenLabs Sound Effects, describe the sound and switch on Looping.", "describe", "Looping"),
  b("card", dict(icon="edit", title="Try", rows=[["Prompt", "gentle rain on a window"], ["Length", "up to 30 s"]]),
    "Try: gentle rain on a window.", "rain", "window"),
  b("list", dict(items=["Rain", "Cafe chatter", "Engine hum"]),
    "Loops work best for rain, cafe chatter or an engine hum.", "rain", "hum"),
  b("card", dict(icon="check", title="Download", rows=[["MP3", "44.1 kHz"], ["WAV", "48 kHz"]]),
    "Pick from four results and download as MP3 or WAV.", "four", "WAV"),
  b("card", dict(icon="star", title="Prompt influence", rows=[["Default", "30%"], ["Higher", "follows your words more"]]),
    "Raise prompt influence to follow your words closer. So, still cutting off?", "influence", "cutting"),
])
SHORTS["as004e"] = ("GPT-6.3 ASTRA", OAI, "Turn On Persistent Mode in Codex", "Persistent Mode", [
  b("hook", dict(problem="AI coding agent stops too early?", brand="Codex", pill="HOW TO", stat="24h", sub="per problem"),
    "Your AI coding agent gives up too early? Turn on persistent mode.", "early", "persistent"),
  b("flow", dict(nodes=["Codex", "Settings", "Persistent mode: on"]),
    "Open Codex settings and enable persistent mode.", "settings", "enable"),
  b("versus", dict(bad="Stops after minutes", good="Works for hours, even a day"),
    "GPT six point three Astra then works for hours, sometimes over a day.", "hours", "day"),
  b("card", dict(icon="code", title="Give it", rows=[["A clear goal", "one problem"], ["A check", "tests that must pass"]]),
    "Give it one clear goal and tests that must pass.", "goal", "tests"),
  b("card", dict(icon="chart", title="OpenAI's test", rows=[["Open math problems", "78.5% persistent"], ["Max effort", "67.3%"]]),
    "In OpenAI's test, persistent mode scored higher than max effort.", "persistent", "higher"),
  b("versus", dict(bad="Walk away with a vague task", good="Review what it changed"),
    "Then review what it changed before you ship it.", "review", "ship"),
  b("card", dict(icon="users", title="Who gets it", rows=[["Codex", "Plus, Pro, Business, Edu, Enterprise"], ["API", "Responses API"]]),
    "It's in Codex and the API. So which hard bug gets the long run?", "Codex", "bug"),
])


def write(root):
    sys.path.insert(0, os.path.join(root, "scripts"))
    import qa_rules as Q
    bad = 0
    for vid, (series, acc, title, kw, beats) in SHORTS.items():
        spec = dict(id=vid, series=series, title=title, search_kw=kw, voice=VOICE_EN, rate="+8%", lang="en",
                    accent=acc, watermark="omilabs", music="KLING 4.0", rules="v3", beats=beats)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in beats) / Q.CHARS_PER_SEC
        print(vid, len(title), len(beats), "beats ~%.0f s" % est, "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return bad


if __name__ == "__main__":
    sys.exit(1 if write(os.path.dirname(os.path.abspath(__file__))) else 0)
