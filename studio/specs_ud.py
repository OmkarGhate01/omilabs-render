# Update batch (15 Dec 2026, every-2-days Omilabs routine): one Short per usable AI update of 1-15 Dec 2026 + long av20 (new Gemini agent).
# Rules v3/v4 + viral audit (4 Dec) + English only (9 Dec) + topic mix (12 Dec) + research->video rule (15 Dec).
# Facts ONLY from these official pages (read 15 Dec 2026):
#   Gemini agent (14 Dec): blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent, support.google.com/gemini/answer/19051148,
#     gemini.google/overview/agent. US, CA, AU, KR first, "more countries early next year"; India not listed; free; 18+; personal account;
#     Android, iOS, web, Mac, Windows; "Agent" in the left menu; History + tasks on; Gmail/Calendar/Drive; up to 15 concurrent tasks;
#     5 tracked commitments; asks before sending/editing/booking/paying; Google Pay checkout US only; calling US, CA, AU (NZ in the blog).
#   Gemini Live agent (14 Dec): .../gemini-app/new-gemini-live-agent. Android + iOS globally except UK/EEA, 70+ languages, 18+;
#     camera -> Google Sheet; keeps working after you hang up; activity manager at the top.
#   Chrome skills (10 Dec): blog.google/products-and-platforms/products/chrome/gemini-chrome-skills-update. Connected apps (10 Dec):
#     .../gemini-app/connected-apps. Gemini Transcribe 1 (10 Dec): .../gemini-models/gemini-transcribe-1.
#   Skydive (14 Dec): openai.com/index/meet-skydive. Dotmail: learn.chatgpt.com/docs/dots/channels.
#   Claude Duet (10 Dec): claude.com/resources/articles/claude-duet-waitlist-lifted + changelog. Explore (9 Dec): .../explore-artifacts.
#   ElevenAI (9 Dec): elevenlabs.io/docs/eleven-ai/{quickstart,dictation,meeting-notes,plans-and-fair-use}.
#   Dubbing v2.5 (15 Dec): elevenlabs.io/blog/eleven-dubbing-v2-5. Canva Cora: canva.com/newsroom/news/cora-ai-creative-partner.
#   Midjourney V9 (default 9 Dec): docs.midjourney.com ... /32199405667853-Version. Fish Audio S3 Pro (2 Dec): fish.audio/blog/fish-audio-s3-pro.
#   Copilot Fusion GA (7 Dec): blog.github.com/ai-and-ml/copilot-fusion-1-... + docs. Muse Ember 1.1 (8 Dec): research.meta.ai +
#     dev.meta.ai/docs/pricing-rate-limits. DeepSeek V4.1-Flash-1214: api-docs.deepseek.com/news/news261214 + guides/computer_use.
#   Qwen4-35B-A3B local (4 Dec): huggingface.co/blog/litert-community/qwen4-in-litertlm. Cohere Transcribe 2 (7 Dec): cohere.com/blog/transcribe-2.
#   FLUX 3.1 Video (9 Dec): bfl.ai/blog/flux-3-1-video.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from specs_long import B, CH

EL, OAI, GOO, CLA = "#7C5CFF", "#10A37F", "#4285F4", "#D97757"
VOICE_EN = "en-US-AndrewNeural"


def b(v, d, say, *hl):
    return B(v.upper(), v, d, say, hl, hl[0] if hl else "")


def hook(problem, brand, pill, stat, sub, say, *hl):
    return b("hook", dict(problem=problem, brand=brand, pill=pill, stat=stat, sub=sub), say, *hl)


def rh(beat):   # TRAP R: this beat re-hooks (new open loop / stakes); one every 15-20 s
    beat["d"]["rehook"] = True; return beat


def pay(beat):  # TRAP A: the answer / payoff, placed late
    beat["d"]["payoff"] = True; return beat


def push(beat):  # TRAP P: right after the payoff, send the viewer to the next video
    beat["d"]["push"] = True; return beat


def vs(bad, good, say, *hl): return b("versus", dict(bad=bad, good=good), say, *hl)
def card(icon, title, rows, say, *hl): return b("card", dict(icon=icon, title=title, rows=rows), say, *hl)
def flow(nodes, say, *hl): return b("flow", dict(nodes=nodes), say, *hl)
def lst(items, say, *hl): return b("list", dict(items=items), say, *hl)
def web(url, button, say, *hl): return b("browser", dict(url=url, button=button), say, *hl)
def stat(value, label, say, *hl): return b("stat", dict(value=value, label=label), say, *hl)


SHORTS = {}
SHORTS["gv001f"] = ("GEMINI AGENT", GOO, "Turn a Messy Shelf into a Google Sheet", "Google Sheet", [
  hook("Typing lists by hand?", "Gemini Live", "HOW TO", "0", "typing", "Still typing lists by hand? Point your camera and get a Google Sheet.", "camera", "Sheet"),
  vs("Before: a messy shelf of stuff", "After: a sorted Google Sheet", "Before: a messy shelf. After: every item in a sheet.", "Before", "After"),
  flow(["Open Gemini app", "Tap Live", "Turn on camera"], "Open the Gemini app, tap Live, and turn on the camera.", "Live", "camera"),
  card("chat", "Say this", [["Ask", "list these items in a Google Sheet"]], "Say: list everything here in a Google Sheet.", "list", "everything"),
  lst(["Keeps talking with you", "Works in the background", "Notifies you when ready"], "You can hang up. It keeps working and notifies you when it's ready.", "hang", "notifies"),
  card("globe", "Where it works", [["Android and iOS", "global, except UK and EEA"], ["Age", "18+"]], "Rolling out on Android and iOS, except the UK and the E E A.", "Android", "iOS"),
  vs("Trust it blindly", "Open the sheet and check", "Check the sheet once. So which shelf goes first?", "Check", "shelf"),
])
SHORTS["db001f"] = ("ELEVENLABS DUBBING", EL, "Dub a Song and Keep the Singing", "Dub a Song", [
  hook("Dubbed songs sound spoken?", "Dubbing v2.5", "NEW", "90+", "languages", "Want your song in another language, still sung? AI can do it now.", "song", "sung"),
  vs("Before: one language", "After: same voice singing in another", "Same voice, same melody, new language.", "Same", "language"),
  web("elevenlabs.io", "Dubbing", "Open ElevenLabs, go to Dubbing, and upload the full song.", "Dubbing", "upload"),
  vs("Split vocals from music first", "Upload the full mix as it is", "No need to split vocals from music. It takes the full mix.", "split", "full"),
  stat("90+", "Languages in Eleven Dubbing v2.5", "Dubbing two point five covers more than ninety languages.", "ninety", "languages"),
  card("wave", "What stays the same", [["Instrumental", "untouched"], ["Output", "full mix, new vocals"]], "The instruments stay untouched. Only the vocals change.", "instruments", "vocals"),
  card("warning", "Before you post", [["Check", "you own the song rights"]], "Only dub songs you have rights to. So which song goes first?", "rights", "song"),
])
SHORTS["fa001f"] = ("FISH AUDIO S3", "#2563EB", "Make an AI Voice Whisper on Command", "AI Voice", [
  hook("AI voice sounds flat?", "Fish Audio S3 Pro", "HOW TO", "1", "tag", "Your AI voice sounds flat? Add one tag and it whispers.", "flat", "whispers"),
  card("edit", "Type this", [["Tag", "<whisper>hello</whisper>"], ["Or", "directions in square brackets"]], "Wrap the words in a whisper tag, or write a direction in brackets.", "whisper", "brackets"),
  web("fish.audio", "Text to Speech", "Open Fish Audio, choose Text to Speech, and pick S three Pro.", "Text", "Pro"),
  vs("One flat tone", "Whisper, emotion, two speakers", "It also does emotions and conversations between two speakers.", "emotions", "speakers"),
  stat("68", "Languages supported by S3 Pro", "It supports sixty eight languages.", "sixty", "languages"),
  card("wallet", "Price", [["s3-pro-free (API)", "free until 31 Dec 2026"], ["s3-pro", "$15 per 1M bytes"]], "For developers, the free A P I version runs until December thirty first.", "free", "December"),
  lst(["Story narration", "Game characters", "Podcast intros"], "Great for stories and game characters. So, still using a flat voice?", "stories", "flat"),
])
SHORTS["ei001f"] = ("ELEVENAI", EL, "Stop Typing: Dictate in Any Mac App", "Dictate", [
  hook("Still typing every email?", "ElevenAI", "HOW TO", "1", "key to hold", "Still typing every email? Hold one key and just talk.", "typing", "talk"),
  vs("You say: um, so, like, send it Friday", "It writes: Please send it Friday.", "You ramble. It pastes clean text right at your cursor.", "ramble", "clean"),
  flow(["Click a text field", "Hold the shortcut key", "Speak, then release"], "Click any text field, hold the shortcut key, speak, and release.", "hold", "release"),
  card("book", "Names spelled wrong?", [["Fix", "add them to the Dictionary"]], "Add names and product terms to the dictionary so it spells them right.", "names", "dictionary"),
  stat("90+", "Languages, detected automatically", "It detects more than ninety languages automatically.", "ninety", "automatically"),
  card("warning", "If nothing appears", [["Turn on", "Accessibility permission"]], "Nothing appears? Turn on the Accessibility permission on your Mac.", "Nothing", "Accessibility"),
  card("key", "Get it", [["Needs", "Apple Silicon Mac"], ["Price", "free in early access"], ["Request", "elevenlabs.io/elevenai"]], "Request early access, it's free for now. So why are you still typing?", "free", "typing"),
])
SHORTS["sk001f"] = ("CHATGPT SKYDIVE", OAI, "ChatGPT Can Now Use Your Mac for You", "ChatGPT", [
  hook("Too many clicks?", "ChatGPT Skydive", "NEW", "17x", "faster response", "Tired of clicking through apps? ChatGPT now does it on your Mac.", "clicking", "Mac"),
  vs("You: open, click, copy, paste", "You say it, Skydive does it", "You say the task. It sees the screen, clicks and types.", "sees", "types"),
  flow(["ChatGPT Mac app", "Skydive icon, bottom left", "Speak or type"], "In the ChatGPT Mac app, click the new icon at the bottom left.", "icon", "left"),
  card("x", "Stop it anytime", [["Press", "Escape twice"], ["Or", "click the stop button"]], "Want to stop? Press Escape twice.", "stop", "Escape"),
  card("lock", "It asks first", [["Before", "sending a message"], ["Before", "deleting files for good"]], "It asks for review before sending messages or deleting files for good.", "asks", "deleting"),
  stat("2 min", "Per task in OpenAI's OSWorld test (before: 11 min)", "In OpenAI's test, tasks took two minutes instead of eleven.", "two", "eleven"),
  card("users", "Who gets it", [["Pro", "outside EEA, UK, Switzerland"], ["Business Premium", "global"]], "It's for Pro and Business Premium. So which task do you hand over?", "Pro", "task"),
])
SHORTS["gc001f"] = ("GEMINI IN CHROME", GOO, "Teach Chrome a Task Once, Reuse It Forever", "Chrome", [
  hook("Same task every day?", "Gemini in Chrome", "HOW TO", "1", "slash", "Doing the same browser task every day? Teach Chrome once.", "same", "once"),
  vs("Retype the same long prompt", "Type / and run your skill", "Stop retyping the prompt. Type slash and run a saved skill.", "slash", "skill"),
  card("chat", "Just explain it", [["Say", "help me create a skill that turns my tabs into a brief"]], "Open Gemini in Chrome and explain the skill you want.", "explain", "skill"),
  flow(["You explain", "Gemini asks questions", "Skill is saved"], "It asks a few questions, then builds the skill for you.", "questions", "builds"),
  card("book", "New: add files", [["Example", "your style guide"], ["Then", "it checks drafts against it"]], "You can now attach files, like a style guide to check drafts.", "attach", "style"),
  flow(["Three-dot menu", "Extensions and skills", "Manage skills"], "Edit them under Extensions and skills, then Manage skills.", "Extensions", "Manage"),
  card("check", "Where", [["Chrome desktop", "rolling out"], ["Sensitive actions", "asks you first"]], "Rolling out on desktop. So which task are you still repeating?", "desktop", "repeating"),
])
SHORTS["mj001f"] = ("MIDJOURNEY V9", "#E0592A", "Upscale Midjourney Images to 4K", "Midjourney", [
  hook("Midjourney image too small?", "Midjourney V9", "HOW TO", "4K", "new upscaler", "Your Midjourney image is too small to print? Make it four K.", "small", "four"),
  vs("Before: small image, soft details", "After: up to 4096 pixels", "The new upscaler takes images up to four thousand ninety six pixels.", "upscaler", "pixels"),
  flow(["Open your image", "Pick the 4K upscaler", "Wait about 2.5 min"], "Open your image and pick the four K upscaler.", "Open", "upscaler"),
  card("edit", "Better results too", [["Add", "--thinking"], ["Or", "turn on Thinking in the Image menu"]], "For harder prompts, turn on Thinking in the image menu.", "harder", "Thinking"),
  stat("4x", "Longer prompts than V8.2", "Prompts can also be up to four times longer now.", "four", "longer"),
  card("star", "Version", [["V9", "default since 9 Dec 2026"], ["Older version", "add --v and a number"]], "Version nine is already the default since December ninth.", "nine", "default"),
  lst(["Posters", "Wallpapers", "Prints"], "Perfect for posters and wallpapers. So which small image gets fixed?", "posters", "small"),
])
SHORTS["ca001f"] = ("CANVA CORA", "#8B3DFF", "Give Canva One Line, Get a Whole Project", "Canva", [
  hook("Starting from a blank page?", "Canva Cora", "NEW", "1", "line", "Staring at a blank design? Give Canva one line instead.", "blank", "one"),
  vs("Before: blank page", "After: full project you can edit", "Before: a blank page. After: a whole project you can edit.", "Before", "edit"),
  web("canva.com/canva-cora", "Cora", "Open Canva and find Cora, the new A I creative partner.", "Cora", "partner"),
  card("edit", "Try", [["Ask", "a launch kit for my bakery: poster, post, deck"]], "Try: a launch kit for my bakery. Poster, post and deck.", "launch", "bakery"),
  vs("A flat AI picture", "Real Canva layers, text and images", "It isn't a flat picture. Every piece stays editable.", "flat", "editable"),
  card("star", "Make it yours", [["Brand Kit", "from a website, PDF or design"]], "It can even build your brand kit from a website or P D F.", "brand", "website"),
  card("users", "Who gets it", [["Canva Free", "yes"], ["Canva Pro", "yes"], ["Status", "rolling out"]], "It's rolling out on Free and Pro. So what would you type first?", "Free", "type"),
])
SHORTS["du001f"] = ("CLAUDE DUET", CLA, "Let Claude Sort Your Morning Emails", "Claude", [
  hook("Inbox eating your morning?", "Claude Duet", "NEW", "0", "waitlist", "Is your inbox eating your morning? Claude Duet can check it first.", "inbox", "first"),
  vs("You open 40 emails", "You read one morning brief", "Instead of every email, you read one short morning brief.", "one", "brief"),
  web("claude.ai/duet", "Connect apps", "Go to Claude dot A I slash duet and connect email and calendar.", "duet", "connect"),
  lst(["Morning brief", "Picks up tasks", "Works while you're away"], "It picks up tasks and keeps working while you're away.", "tasks", "away"),
  card("lock", "Set a rule", [["Example", "post in this Slack channel without asking"], ["Default", "asks before payments, deletions"]], "It asks before risky actions, and you can set standing rules.", "risky", "rules"),
  card("clock", "Out of preview", [["Since", "10 Dec 2026"], ["Waitlist", "gone"]], "The waitlist is gone since December tenth.", "waitlist", "gone"),
  card("users", "Who gets it", [["Pro, Max, Ultra", "now"], ["Team", "17 Dec"], ["EEA, UK, Switzerland", "not yet"]], "It needs Pro or higher. So who reads your inbox tomorrow?", "Pro", "inbox"),
])
SHORTS["gp001f"] = ("GEMINI APPS", GOO, "Use Your Apps Inside Gemini with One @", "Gemini", [
  hook("Jumping between ten apps?", "Gemini", "HOW TO", "70+", "connected apps", "Jumping between ten apps? Use them inside Gemini with one symbol.", "ten", "symbol"),
  card("chat", "Type this", [["Example", "@Any.do add milk to my list"]], "Type the at sign, the app name, then your request.", "at", "request"),
  flow(["Gemini settings", "Connected apps", "Connect"], "First, open Gemini settings and connect your apps.", "settings", "connect"),
  lst(["Any.do: to-do lists", "GoDaddy: domain names", "Calm: wellness", "ReadAI: meeting recaps"], "New this month: Any do, Go Daddy, Calm and Read A I.", "New", "Calm"),
  card("globe", "Example", [["Ask", "@GoDaddy is mybakery.com free?"]], "Ask Go Daddy if a domain is free, without leaving the chat.", "domain", "chat"),
  stat("70+", "Connected apps launched so far", "Google says it has launched more than seventy connected apps.", "seventy", "apps"),
  vs("Switch apps, lose focus", "One chat, many apps", "One chat instead of ten tabs. So which app do you connect first?", "One", "first"),
])
SHORTS["ga001f"] = ("GEMINI AGENT", GOO, "Gemini Agent: Wake Up to a Planned Day", "Gemini Agent", [
  hook("Forgetting bills and meetings?", "Gemini Agent", "NEW", "$0", "to use", "Forgetting bills and meetings? The new Gemini agent tells you first.", "Forgetting", "first"),
  lst(["Two meetings clash", "A bill is due", "One email needs a reply"], "Each morning: clashing meetings, unpaid bills, and emails that need you.", "morning", "bills"),
  flow(["Open Gemini", "Tap Agent in the left menu", "Connect Gmail, Calendar"], "Open Gemini, tap Agent in the left menu, and connect Gmail.", "Agent", "Gmail"),
  card("clock", "Add a schedule", [["Say", "every Monday at 8, summarize school emails"]], "Say: every Monday at eight, summarize school emails.", "Monday", "summarize"),
  card("lock", "It asks first", [["Sending", "asks"], ["Booking", "asks"], ["Paying", "asks"]], "It asks before sending, booking or paying.", "asks", "paying"),
  card("x", "Too many alerts?", [["Task settings", "Get proactive help: off"]], "Too many alerts? Turn off Get proactive help in Task settings.", "alerts", "off"),
  card("globe", "Where", [["Now", "US, Canada, Australia, South Korea"], ["More countries", "early 2027"]], "It's free in four countries, more early next year. Is yours next?", "free", "next"),
])
SHORTS["dm001f"] = ("CHATGPT DOTS", OAI, "Give Your ChatGPT Dot Its Own Email", "ChatGPT Dot", [
  hook("AI needs your inbox?", "Dotmail", "HOW TO", "1", "new address", "Don't want to give AI your inbox? Give your dot its own email.", "inbox", "own"),
  vs("Connect your whole Gmail", "Forward only what it needs", "No Gmail or Outlook connection. Just email it the task.", "Gmail", "task"),
  flow(["Open your dot's profile", "Select Email", "Choose a handle"], "Open your dot's profile on desktop and select Email.", "profile", "Email"),
  card("warning", "Careful", [["Address", "can't be changed later"]], "Check the address twice. You can't change it later.", "twice", "change"),
  card("mail", "Then", [["Send a task", "from your ChatGPT email address"], ["Others", "can't give it tasks"]], "Then email a task from the address you use for ChatGPT.", "email", "ChatGPT"),
  card("users", "Copying people", [["To or Cc", "the dot may reply to everyone"]], "If you copy others, your dot may reply to everyone without asking.", "copy", "everyone"),
  card("check", "Don't see Email?", [["Look in", "Customize, then Contact info"]], "Don't see it? Check Customize. So what would you forward first?", "Customize", "forward"),
])
SHORTS["gt001f"] = ("GEMINI TRANSCRIBE", GOO, "Transcribe an 8-Hour Recording with Gemini", "Gemini", [
  hook("Recording too long to transcribe?", "Gemini Transcribe 1", "NEW", "8 hrs", "per recording", "Is your recording too long to transcribe? This handles eight hours.", "long", "eight"),
  vs("Before: hours of raw audio", "After: text with a time on every word", "Raw audio in. Text out, with a time for every word.", "Raw", "time"),
  web("aistudio.google.com", "Gemini Transcribe 1", "Developers can open Google A I Studio and pick Gemini Transcribe one.", "Studio", "Transcribe"),
  card("book", "Odd names?", [["Add", "up to 1,000 custom words"]], "Give it up to a thousand names and terms to spell right.", "thousand", "spell"),
  card("users", "Who said what", [["Up to", "8 speakers"], ["For", "recordings under 15 min"]], "Under fifteen minutes, it labels up to eight speakers.", "fifteen", "speakers"),
  stat("93", "Languages in Gemini Transcribe 1", "It covers ninety three languages.", "ninety", "languages"),
  card("mobile", "Not a developer?", [["Also in", "the Gemini app"], ["And", "YouTube captions"]], "It's in the Gemini app too. So which recording is still waiting?", "app", "recording"),
])
SHORTS["xp001f"] = ("CLAUDE EXPLORE", CLA, "Copy a Ready-Made App in Claude", "Claude", [
  hook("Building every tool from zero?", "Claude Explore", "NEW", "1", "click copy", "Why build every tool from zero? Copy a ready one in Claude.", "zero", "Copy"),
  web("claude.ai/explore", "Make your own", "Open Claude dot A I slash explore and pick something you like.", "explore", "pick"),
  card("check", "Click this", [["Button", "Make your own"], ["You get", "a private copy"]], "Click Make your own. You get a private copy.", "Make", "private"),
  card("edit", "Then say", [["Example", "change it to track my gym workouts"]], "Then describe the change, like: make it track my workouts.", "describe", "workouts"),
  vs("Start from a blank chat", "Start from something that works", "You start from something that already works.", "start", "works"),
  card("warning", "Sharing yours?", [["Check", "files and saved data inside"], ["Switch", "Show on Explore"]], "Sharing yours? A copy can include your files, so check first.", "files", "check"),
  card("globe", "Status", [["Beta", "web and desktop"], ["Public page", "not in EU or UK"]], "The public page isn't in the E U or UK yet. So what will you copy first?", "public", "copy"),
])
SHORTS["qw001f"] = ("QWEN 4", "#615CED", "Run Qwen 4 on Your Laptop, No API Bill", "Qwen 4", [
  hook("API bill too high?", "Qwen 4", "HOW TO", "2", "commands", "AI bill too high? Run Qwen four on your own laptop.", "bill", "laptop"),
  card("code", "Command 1", [["Install", "uv tool install litert-lm-nightly"]], "First, install the LiteRT L M tool with one command.", "install", "one"),
  card("code", "Command 2", [["Run", "litert-lm run --from-huggingface-repo=..."], ["Model", "Qwen4-35B-A3B"]], "Second, run the Qwen four model from Hugging Face.", "run", "Hugging"),
  vs("Every request costs money", "Runs on your own machine", "Now it runs on your machine. It reads images and calls tools too.", "machine", "images"),
  card("cpu", "What you need", [["Mac", "Apple Silicon, 36GB+"], ["PC", "GPU 24GB+ and 32GB RAM"]], "You need a Mac with thirty six gigs, or a twenty four gig G P U.", "thirty", "twenty"),
  card("bolt", "Low on memory?", [["Add", "--max-num-tokens=32768"]], "Low on memory? Lower the max tokens setting.", "memory", "tokens"),
  card("book", "License", [["Full commands", "Hugging Face, LiteRT community"]], "Full commands are on Hugging Face. So what will you stop paying for?", "commands", "paying"),
])
SHORTS["ds001f"] = ("DEEPSEEK FLASH", "#4D6BFE", "Let DeepSeek Click Around Your Computer", "DeepSeek", [
  hook("Boring clicks all day?", "DeepSeek V4.1 Flash", "HOW TO", "1", "switch", "Bored of the same clicks all day? Let DeepSeek do them.", "clicks", "DeepSeek"),
  vs("Old chatbot: tells you the steps", "Computer use: does the steps", "It doesn't just tell you the steps. It does them.", "tell", "does"),
  flow(["DeepSeek Harness", "Plugins", "Built-in plugin settings", "Computer use: on"], "In DeepSeek Harness, open Plugins and turn on Computer use.", "Plugins", "Computer"),
  card("star", "Use the new version", [["Model", "V4.1-Flash-1214"], ["Older ones", "not recommended"]], "Use the December fourteenth model. Older ones aren't recommended.", "December", "Older"),
  card("cpu", "Works on", [["Mac", "macOS 14 or later"], ["Windows", "11, x64"]], "It works on mac O S fourteen and Windows eleven.", "mac", "Windows"),
  card("code", "Developers", [["API name", "deepseek-flash (unchanged)"], ["Weights", "open, on Hugging Face"]], "The A P I name stays the same, and the weights are open.", "same", "open"),
  vs("Leave it alone with your files", "Watch it and approve actions", "Watch it and approve each action. So which clicks go first?", "approve", "clicks"),
])
SHORTS["cf001f"] = ("COPILOT FUSION", "#8250DF", "Stop Picking AI Models in Copilot", "Copilot", [
  hook("Which AI model to pick?", "Copilot Fusion", "HOW TO", "1", "setting", "Not sure which AI model to pick for code? Let Copilot choose.", "pick", "Copilot"),
  flow(["Update Copilot", "Open the model picker", "Select Copilot Fusion"], "Update Copilot, open the model picker, select Copilot Fusion.", "picker", "Fusion"),
  lst(["Standard", "High", "Max"], "Then choose an effort level: Standard, High or Max.", "effort", "Max"),
  flow(["Easy step", "Cheaper model", "Hard step", "Stronger model"], "Every turn, it picks the model and how hard it should think.", "picks", "think"),
  card("chart", "GitHub's numbers", [["Fusion Max", "$4.13 per task"], ["Claude Code, Opus 5.5 max", "$12.61 per task"]], "GitHub reports about four dollars a task, versus almost thirteen for Claude Code.", "four", "thirteen"),
  card("wallet", "Billing", [["You pay", "each model's normal rate"], ["Extra fee", "none"]], "You pay each model's normal rate, with no extra Fusion fee.", "normal", "fee"),
  card("users", "Who gets it", [["All Copilot plans", "yes"]], "It's on all Copilot plans. So why are you still picking by hand?", "all", "hand"),
])
SHORTS["ei002f"] = ("ELEVENAI", EL, "Meeting Notes Without a Bot in the Call", "Meeting Notes", [
  hook("Bot joined your meeting again?", "ElevenAI", "HOW TO", "0", "bots", "Tired of a bot joining your meeting? Get notes without one.", "bot", "without"),
  lst(["Summary", "Decisions made", "Action items", "Follow-up draft"], "When the call ends you get a summary, decisions and action items.", "summary", "action"),
  card("video", "Works with", [["Zoom, Meet, Teams", "yes"], ["In person", "uses the Mac mic"]], "It works with Zoom, Meet, Teams, even in person meetings.", "Zoom", "person"),
  card("chat", "Missed something?", [["Ask", "what did we decide on price?"]], "Missed something? Ask it what was decided on the price.", "Ask", "price"),
  flow(["Meeting ends", "Edit the notes", "Export as Markdown"], "Edit the notes, then export them as Markdown.", "Edit", "export"),
  card("warning", "Be fair", [["Always", "tell people you're recording"]], "Always tell people before you record. That part is your job.", "Always", "record"),
  card("key", "Get it", [["Needs", "Apple Silicon Mac"], ["Price", "free in early access"]], "Request early access for Mac, it's free. So who still needs the bot?", "free", "bot"),
])
SHORTS["co001f"] = ("COHERE TRANSCRIBE", "#FF7759", "Free AI That Types What You Say", "Free AI", [
  hook("Paying to transcribe audio?", "Cohere Transcribe 2", "NEW", "$0", "open weights", "Still paying to transcribe audio? This model is free to download.", "paying", "free"),
  vs("Audio: um, so we ship on, uh, Monday", "Clean mode: We ship on Monday.", "Clean mode turns messy speech into neat text.", "Clean", "neat"),
  web("huggingface.co/CohereLabs", "Download", "Get Cohere Transcribe two from Hugging Face.", "Cohere", "Hugging"),
  lst(["Verbatim or clean text", "Time for every word", "Detects the language"], "It adds a time for every word and detects the language itself.", "time", "detects"),
  card("cpu", "Two sizes", [["Transcribe 2", "2B"], ["Nano", "450M, for small devices"]], "There's a tiny Nano version too, at four hundred fifty million parameters.", "Nano", "million"),
  card("book", "License", [["Apache 2.0", "commercial use allowed"], ["Languages", "14"]], "The Apache license allows business use. It covers fourteen languages.", "Apache", "fourteen"),
  card("key", "No setup?", [["Try", "free trial API key, rate limited"]], "No setup? Use the free trial key. So what are you still paying for?", "trial", "paying"),
])
SHORTS["fx001f"] = ("FLUX 3.1 VIDEO", "#E11D74", "Same Character in Every AI Video Shot", "AI Video", [
  hook("Character changes every shot?", "FLUX 3.1 Video", "FIX", "1-3", "references", "Does your AI video character change in every shot? Fix it.", "change", "Fix"),
  vs("Text prompt only: new face each time", "Reference images: guide the look", "Don't only describe the character. Show it with reference images.", "Show", "reference"),
  flow(["1 to 3 references", "One short shot", "Video with sound"], "Give one to three references for each short shot.", "three", "short"),
  lst(["Images", "Video clips", "Audio"], "It can mix images, clips and audio in one request.", "images", "audio"),
  stat("28 s", "For a 5 s 720p video (maker's number)", "The maker says a five second clip takes about twenty eight seconds.", "five", "twenty"),
  card("warning", "Harder for it", [["Avoid", "long videos, many references"], ["Also", "heavy action"]], "Long videos and heavy action are still harder, so keep shots short.", "harder", "short"),
  card("code", "Where", [["Available", "Black Forest Labs API"]], "It's in the Black Forest Labs A P I. So who's your main character?", "Labs", "character"),
])
SHORTS["mb001f"] = ("MUSE EMBER", "#0866FF", "AI Agent Costs Too High? Try a 7-Cent Model", "AI Agent", [
  hook("AI agent costs too much?", "Muse Ember 1.1", "HOW TO", "$0.07", "per 1M input tokens", "Does your AI agent cost too much? Try a seven cent model.", "cost", "seven"),
  stat("$0.07", "Input per 1M tokens ($0.35 output)", "Meta's Muse Ember one point one: seven cents in, thirty five out.", "seven", "thirty"),
  card("code", "Switch in 2 edits", [["1", "change base_url"], ["2", "model: muse-ember-1.1"]], "With the OpenAI S D K, change the base U R L and model name.", "base", "model"),
  flow(["Install Muse Code", "Open your project", "Give it a task"], "Or install Muse Code and work from your terminal.", "Muse", "terminal"),
  vs("Big model for every small step", "Small model for simple steps", "Use it for simple steps, and save big models for hard ones.", "simple", "hard"),
  card("chart", "Meta's chart", [["Intelligence Index", "41 vs Haiku 5.5: 37"], ["FrontierCode", "Haiku 5.5 wins"]], "Meta's chart puts it ahead of Haiku on most tests, not all.", "ahead", "all"),
  card("warning", "Before you switch", [["Test", "on your own task"]], "Test it on your own task first. So what is your agent costing you?", "Test", "costing"),
])

LONG = {}
LONG["av20c"] = dict(
    series="GEMINI AGENT", music="KLING 4.0", search_kw="Gemini Agent", lang="en",
    title="New Gemini Agent: Free AI That Runs Your Day",
    beats=[
    hook("AI that runs your day?", "Gemini Agent", "NEW", "$0", "to use", "What if your day was planned before you woke up? Google's new Gemini agent does that, for free.", "planned", "free"),
    lst(["Two meetings clash at 11", "A bill is due tomorrow", "One email needs a reply"], "This is the kind of morning brief you get: two meetings clash, a bill is due, and one email needs a reply.", "clash", "reply"),
    vs("Before: you check five apps", "Now: one chat tells you", "You didn't ask for any of it. It read your Gmail and Calendar and told you first.", "Gmail", "first"),
    lst(["Who gets it", "Set it up", "Five things to ask", "Stay in control"], "In this video: what it is, who gets it, setup, five things to ask, Gemini Live, staying in control, limits, and my verdict.", "setup", "verdict"),

    CH(1, "What it is", "Chapter one. What is the Gemini agent?", ["agent"], "agent"),
    card("star", "Gemini agent", [["By", "Google"], ["Launched", "14 December 2026"], ["Idea", "one continuous conversation"]], "It launched on December fourteenth, twenty twenty six. Google describes it as one continuous conversation.", "fourteenth", "continuous"),
    vs("Normal chat: you ask, it answers", "Agent: it also acts and alerts you", "A normal chatbot waits for a question. The agent also runs errands in the background and speaks up when something matters.", "waits", "errands"),
    lst(["Late bills", "Double bookings", "Delayed flights", "Urgent emails"], "It can warn you about a late bill, a double booking, a delayed flight, or an urgent email.", "warn", "urgent"),
    card("chat", "Your old chats", [["Normal chats", "still there"], ["Daily Brief", "replaced by the agent over time"]], "Your normal chats stay. The agent lives in its own chat, and over time it replaces Daily Brief.", "stay", "replaces"),

    CH(2, "Who gets it", "Chapter two. Who gets it, and what it costs.", ["costs"], "costs"),
    card("globe", "Countries at launch", [["Now", "US, Canada, Australia, South Korea"], ["India", "not on the launch list"]], "It starts in the US, Canada, Australia and South Korea. Google says more countries come early next year. India is not on the launch list.", "Korea", "India"),
    card("wallet", "Price", [["Gemini agent", "no cost"], ["Paid Google AI plans", "higher limits"]], "The agent costs nothing. Paid Google AI plans give you higher limits.", "nothing", "higher"),
    card("users", "You need", [["Age", "18 or over"], ["Account", "personal Google account"], ["Work, school", "not supported"]], "You must be eighteen or over, with a personal Google account. Work and school accounts don't work.", "eighteen", "personal"),
    card("mobile", "Devices", [["Phone", "Android, iOS"], ["Computer", "web, Mac, Windows"]], "It runs on Android, iPhone, the web, Mac and Windows, and the chat syncs between them.", "Android", "syncs"),

    CH(3, "Set it up", "Chapter three. Set it up in three steps.", ["three"], "three"),
    web("gemini.google.com", "Agent", "Step one. Open Gemini and click Agent in the left menu.", "Open", "Agent"),
    card("key", "Step 2: connect", [["Gmail", "reads what needs you"], ["Calendar", "finds clashes"], ["Drive", "works with your files"]], "Step two. Follow the screen to turn on tasks and connect Gmail, Calendar and Drive.", "connect", "Calendar"),
    card("warning", "If you skip this", [["Conversation", "stays read-only"], ["Also needed", "History turned on"]], "If you skip that, the chat stays read only. You also need History turned on.", "skip", "History"),
    card("edit", "Step 3: say what matters", [["Example", "don't send me package updates"]], "Step three. Tell it in plain words which updates you want, and which ones you don't.", "plain", "updates"),

    CH(4, "Five things to ask", "Chapter four. Five things to ask it.", ["Five"], "Five"),
    card("clock", "1. A weekly summary", [["Say", "every Monday at 8 AM, summarize unread school emails"]], "One. Every Monday at eight, summarize unread emails from my child's school. The result lands in your agent chat.", "Monday", "summarize"),
    flow(["Emails with deadlines", "Gemini agent", "Events in Calendar"], "Two. Pull the deadlines out of my emails and put them in my calendar.", "deadlines", "calendar"),
    card("mail", "3. Reply drafts", [["Say", "draft replies to emails that need me"]], "Three. Draft replies to the emails that need me. You read them before anything is sent.", "Draft", "read"),
    card("book", "4. Research into a doc", [["Say", "compare three laptops and put it in a sheet"]], "Four. Compare three laptops and put the prices in a spreadsheet.", "Compare", "spreadsheet"),
    card("mobile", "5. Call a business", [["Say", "ask the shop if it is in stock"], ["Where", "US, Canada, Australia"]], "Five. Call a shop and ask if something is in stock. It calls, then gives you a summary. That works in a few countries only.", "Call", "summary"),
    stat("15", "Tasks can run at the same time", "And you can have up to fifteen tasks running at the same time.", "fifteen", "same"),

    CH(5, "Gemini Live", "Chapter five. The part you may already be able to use: Gemini Live.", ["Live"], "Live"),
    card("globe", "Gemini Live upgrade", [["Android, iOS", "rolling out globally"], ["Not in", "UK and EEA"], ["Languages", "70+"]], "The Gemini Live upgrade is rolling out globally on phones, except in the UK and the European Economic Area.", "globally", "except"),
    flow(["Tap Live", "Point the camera", "Ask for a Google Sheet"], "Tap Live, point your camera at a shelf, and ask for a list in Google Sheets.", "camera", "Sheets"),
    vs("Voice assistant: one thing at a time", "Live: several tasks while you talk", "It works on several requests while you keep talking. You can interrupt it in the middle of a sentence.", "several", "interrupt"),
    lst(["Find a dinner spot", "Reply to an email", "Add a reminder"], "Google's example: find a dinner spot near my next appointment, reply to an email, and add a reminder. All in one go.", "dinner", "one"),
    card("bolt", "You can hang up", [["It", "keeps working"], ["You", "get a notification when it's ready"]], "You can even hang up. It keeps working and sends a notification when your document is ready.", "hang", "notification"),

    CH(6, "Stay in control", "Chapter six. How to stay in control.", ["control"], "control"),
    card("lock", "It asks first", [["Sending", "asks"], ["Editing your calendar", "asks"], ["Booking or paying", "asks"]], "Google says it always asks before sending messages, editing your calendar, booking, or paying.", "always", "paying"),
    card("check", "Three choices", [["Don't allow", "stop"], ["Allow once", "safest yes"], ["Always allow", "you can undo it in settings"]], "You choose: don't allow, allow once, or always allow. I would start with allow once.", "choose", "once"),
    flow(["Open Activity", "See live steps", "Click Stop"], "To watch it work, open Activity at the top. You see each step, and you can click Stop.", "Activity", "Stop"),
    card("x", "Too many alerts?", [["Settings", "Task settings"], ["Turn off", "Get proactive help"]], "Too many alerts? In Settings, open Task settings, and turn off Get proactive help.", "alerts", "off"),
    card("bookmark", "Delete the history", [["Task settings", "Delete your agent chat history"], ["Files it made", "stay in Drive"]], "You can delete the whole agent history there too. Files it made stay in your Drive.", "delete", "Drive"),

    CH(7, "Limits", "Chapter seven. The limits.", ["limits"], "limits"),
    lst(["Pay with Google Pay: US only", "Tracks 5 commitments at a time", "No choice of model", "No public share link"], "Paying with Google Pay is US only. It tracks five commitments at a time, you can't choose the model, and you can't share the chat with a link.", "US", "five"),
    card("warning", "Still an AI", [["Google says", "supervise closely"], ["So", "check names, dates, prices"]], "Google itself says: supervise closely. So check names, dates and prices before you approve.", "supervise", "check"),

    CH(8, "Verdict", "Last chapter. Who should use it?", ["who"], "who"),
    b("verdict", dict(items=[dict(who="Student", when="Deadlines from email to calendar"), dict(who="Creator", when="Research turned into docs and sheets"),
                             dict(who="Busy parent", when="School emails in one weekly summary")]),
      "Students: deadlines from email into your calendar. Creators: research into documents. Busy parents: school emails in one weekly summary.", "Students", "parents"),
    vs("Not in your country: wait for it", "Meanwhile: try Gemini Live on your phone", "If the agent isn't in your country yet, try the new Gemini Live on your phone. It can build sheets and drafts already.", "country", "phone"),
    lst(["Free, 18+, personal account", "Four countries now", "Asks before it acts", "Live upgrade: almost everywhere"], "Recap: free for personal accounts, four countries now, it asks before it acts, and the Live upgrade is almost everywhere.", "free", "four"),
    B("CTA", "cta", dict(title="Comment below", follow="Omilabs"), "What is the first errand you would hand over? Tell me in the comments, and subscribe to Omilabs for AI tools explained simply.", ["comments", "subscribe"], "comments"),
    ],
    thumb=dict(a="Gemini Agent", b="", top="GOOGLE NEW", hook="IT DOES YOUR ERRANDS", accent=GOO, colorA="#111111"),
)


RULES = "v3"   # batch files from 2 Jan 2027 set U.RULES = "v5" (TRAP formula)
EXTRA = {}   # per-Short spec extras, set by a batch file before write()


def write(root):
    sys.path.insert(0, os.path.join(root, "scripts"))
    import qa_rules as Q
    bad = 0
    for vid, sp in LONG.items():
        sp = dict(sp); music = sp.pop("music")
        spec = dict(id=vid, format="long", voice=VOICE_EN, rate="+0%", accent=GOO, watermark="omilabs", music=music, rules=RULES, **sp)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in spec["beats"]) / 13.0
        print(vid, len(spec["beats"]), "beats ~%.1f min" % (est / 60), "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for vid, (series, acc, title, kw, beats) in SHORTS.items():
        spec = dict(id=vid, series=series, title=title, search_kw=kw, voice=VOICE_EN, rate="+8%", lang="en",
                    accent=acc, watermark="omilabs", music="KLING 4.0", rules=RULES, beats=beats)
        spec.update(EXTRA.get(vid, {}))   # e.g. style="news" (OmiNews composition)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in beats) / Q.CHARS_PER_SEC
        if est < 23: errs.append("too short")
        print(vid, len(title), len(beats), "beats ~%.1f s" % est, "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return bad


if __name__ == "__main__":
    sys.exit(1 if write(os.path.dirname(os.path.abspath(__file__))) else 0)
