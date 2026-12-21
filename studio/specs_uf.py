# Update batch (21 Dec 2026, every-2-days Omilabs routine): one Short per usable AI update of 14-20 Dec 2026 not covered yet + long av22b (ElevenCreative Apps).
# Rules v3/v4 + viral audit (4 Dec) + English only (9 Dec) + topic mix (12 Dec) + research->video rule (15 Dec).
# Facts ONLY from these official pages (read 21 Dec 2026):
#   ElevenCreative Apps (17 Dec): elevenlabs.io/blog/elevencreative-apps + elevenlabs.io/creative/apps + elevenlabs.io/pricing.
#   Voice Changer v2, voice guardrails (14 Dec): elevenlabs.io/docs/changelog/2026/12/14 + docs/eleven-creative/playground/voice-changer;
#     synthetic voice detection: elevenlabs.io/blog/synthetic-voice-detection-and-personal-agent-protocol.
#   Architect (14 Dec): elevenlabs.io/blog/new-in-elevenagents-architect + docs/eleven-agents/operate/architect/goals-and-self-improving.
#   Lovable native apps (17 Dec): lovable.dev/blog/native-mobile-apps-in-lovable. Grok Build Mac VMs (17 Dec): grok.com/news/grok-build-adds-mac-vms.
#   Muse Interests (18 Dec): muse.ai/blog/muse-interests-connector. Muse Glimmer 1.5 (18 Dec): research.meta.ai/blog/muse-glimmer-1-5.
#   Muse Realtime Voice (17 Dec): dev.meta.ai/resources/blog/introducing-muse-realtime-voice.
#   Inworld STT-1.5 (17 Dec): inworld.ai/blog/introducing-realtime-stt-1-5. Deepgram Flux 1.5 (17 Dec): developers.deepgram.com/changelog/2026/12/17.
#   Claude: files with connectors (18 Dec) support.claude.com/en/articles/18534325; saved logins (18 Dec) claude.com/changelog/saved-logins-for-browser-tasks;
#     Sheets + Whiteboards GA (17 Dec) claude.com/changelog + support articles 18324300, 18324319; languages (17 Dec) claude.com/changelog/more-voice-and-dictation-languages.
#   Gemini Notebook comics (8 Dec, Workspace 18 Dec): blog.google/.../gemini-notebook/comic + support.google.com/gemininotebook/answer/19048732.
#   Google Vids doc to video (17 Dec): workspaceupdates.googleblog.com + support.google.com/docs/answer/17302692.
#   Suno Spin (17 Dec): suno.com/release-notes/spin + blog. ChatGPT for Marketing (18 Dec): openai.com/index/market-beyond-your-means.
#   dot on Apple Watch (Dec): help.openai.com/en/articles/20001746. Perplexity install as app (16 Dec): perplexity.ai changelog.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import specs_ud as U
from specs_ud import b, hook, vs, card, flow, lst, web, stat, EL, OAI, GOO, CLA
from specs_long import B, CH

META_C, PPX = "#0866FF", "#20B8CD"
SHORTS = {}
SHORTS["ea001j"] = ("ELEVENCREATIVE APPS", EL, "One Product Photo, a Full AI Photoshoot", "AI Photoshoot", [
  hook("Only one product photo?", "ElevenCreative Apps", "HOW TO", "1", "photo needed", "Only have one product photo? Turn it into a full photoshoot.", "one", "photoshoot"),
  vs("Before: one plain bag photo", "After: the bag in a styled studio", "Before: a plain bag. After: the same bag in a styled studio.", "Before", "After"),
  web("elevenlabs.io/creative", "Apps", "Open ElevenCreative and click Apps. Pick a ready made one.", "Apps", "ready"),
  card("chat", "Describe the mood", [["ElevenLabs' example", "warm minimalist studio, soft natural light"]], "Add your photo and describe the mood, like: warm studio, soft natural light.", "photo", "mood"),
  flow(["Add photo", "Type the mood", "Run"], "Then run it. The app picks the models and settings for you.", "run", "settings"),
  lst(["Relight: eight lighting looks", "Outfit swap", "Recast: new person in a video"], "Other apps change the lighting, swap outfits, or replace a person in a video.", "lighting", "outfits"),
  vs("New product, start again", "New product, same app", "Next product? Same app, new photo. So which one goes first?", "Same", "first"),
])
SHORTS["vx001j"] = ("VOICE CHANGER V2", EL, "Change Your Accent, Keep Your Acting", "Accent", [
  hook("Love your acting, not your accent?", "Voice Changer v2", "HOW TO", "8", "accents", "Like how you said it, but want another accent? Change only that.", "accent", "only"),
  card("wave", "Before and after", [["You record", "in your own voice"], ["You get", "same delivery, new accent"]], "You act the line. The AI keeps the delivery and moves the accent.", "act", "accent"),
  flow(["Voice Changer tab", "Upload or record", "Pick a voice"], "In ElevenCreative, open Voice Changer, record a line, and pick a voice.", "record", "voice"),
  lst(["American, British, Australian", "Canadian, Indian, Nigerian", "Scottish, South African"], "Choose from eight accents, including British, Indian and Scottish.", "eight", "Indian"),
  card("bolt", "Accent strength", [["0%", "barely there"], ["100%", "strongest"]], "Then set the accent strength, from zero to one hundred percent.", "strength", "hundred"),
  card("wallet", "Cost", [["Recording", "free"], ["You pay", "only on Generate"]], "Recording is free. You're charged only when you press Generate.", "free", "Generate"),
  card("warning", "Limits", [["Length", "up to 5 minutes"], ["File", "under 50 MB"]], "Clips can be five minutes long. So which accent would you try?", "five", "accent"),
])
SHORTS["vx002j"] = ("VOICE CHANGER V2", EL, "Sing It Badly, Hear It in Another Voice", "Voice", [
  hook("Song idea, wrong voice?", "Voice Changer v2", "NEW", "24", "semitones up or down", "Got a song idea, but not the voice for it? Hum it anyway.", "song", "voice"),
  card("wave", "Before and after", [["You", "sing into your phone"], ["Out comes", "another voice, same melody"]], "You sing. Another voice performs the same melody.", "sing", "melody"),
  card("bolt", "The one switch", [["Turn on", "Expressive"], ["Made for", "singing, characters"]], "The secret is one switch, called Expressive. It's made for singing.", "switch", "Expressive"),
  flow(["Voice Changer tab", "Upload your take", "Expressive on", "Generate"], "Upload your take, turn Expressive on, and press Generate.", "Upload", "Generate"),
  stat("±24", "Semitones of pitch shift", "Too low for you? Shift the pitch up to twenty four semitones.", "pitch", "four"),
  card("star", "Also great for", [["Game characters", "yes"], ["Sports commentary", "yes"]], "It also works for game characters and sports commentary.", "characters", "sports"),
  card("wave", "Better result", [["Record", "clean, no clipping"], ["Noise?", "Remove Background Noise"]], "Record it clean, or switch on noise removal. So, what will you sing?", "clean", "sing"),
])
SHORTS["ar001j"] = ("ELEVENAGENTS ARCHITECT", EL, "Let Your Voice Agent Fix Itself Overnight", "Voice Agent", [
  hook("Agent keeps making mistakes?", "Architect", "NEW", "1 AM", "it starts working", "Your voice agent keeps making the same mistake? Let it suggest the fix.", "mistake", "fix"),
  flow(["It finds the top issue", "Drafts a change", "You approve it"], "Every night it takes the top issue, drafts a change, and waits for you.", "night", "waits"),
  flow(["Architect tab", "Tasks", "Self-improving", "Set up"], "Open your agent's Architect tab, then Tasks, then Self improving.", "Architect", "Self"),
  card("bolt", "Start small", [["Slider", "Fewer to More"], ["Example", "up to 3 proposals a night"]], "Move the slider to Fewer first. Three proposals a night is plenty.", "Fewer", "Three"),
  card("edit", "Or set a goal", [["Template", "resolve more without a hand-off"], ["Limit", "3 active goals per agent"]], "You can also give it a goal, like: solve more calls without a transfer.", "goal", "transfer"),
  vs("Goes live by itself", "You read it, test it, merge it", "Nothing goes live alone. You read it, test it, then merge.", "Nothing", "test"),
  card("wallet", "Cost", [["Billed", "as Architect usage"], ["Stop", "Turn off, anytime"]], "It's billed by usage. So which mistake should it fix first?", "usage", "mistake"),
])
SHORTS["sv001j"] = ("ELEVENAGENTS GUARDRAILS", EL, "Is an AI Bot Calling Your Voice Agent?", "Voice Agent", [
  hook("Is the caller even human?", "ElevenAgents", "NEW", "$0.02", "per check", "Is the caller human, or another AI? Your voice agent can now check.", "human", "check"),
  stat("$0.02", "For each voice check", "Each check costs two cents.", "two", "cents"),
  flow(["Caller speaks", "Voice is checked", "Your rule decides"], "It listens to how the caller sounds, then your rule decides what happens.", "sounds", "rule"),
  card("warning", "Why it matters", [["Fake voice asks", "change the bank account"], ["Or", "reset the password"]], "Think of a cloned voice asking to change a bank account.", "cloned", "bank"),
  card("code", "Turn it on", [["Setting", "guardrails.synthetic_voice"], ["Set", "is_enabled: true"]], "In the agent settings by API, enable the synthetic voice guardrail. It's off by default.", "enable", "off"),
  card("wave", "The opposite exists too", [["Setting", "guardrails.human_voice"]], "There's also a human voice guardrail, for the opposite case.", "human", "opposite"),
  vs("Assume every caller is a person", "Check first on sensitive calls", "Use it where a fake voice could hurt. So who called you today?", "fake", "today"),
])
SHORTS["lb001j"] = ("LOVABLE MOBILE", "#FF5C8A", "Build an iPhone and Android App by Chatting", "Android App", [
  hook("App idea, but can't code?", "Lovable", "HOW TO", "2", "phones, one chat", "Have an app idea but can't code? Build it by chatting.", "idea", "chatting"),
  vs("Two apps, two codebases", "One chat, iPhone and Android", "One chat makes one app, for both iPhone and Android.", "One", "both"),
  web("lovable.dev", "Mobile app", "Open Lovable, ask for a mobile app, and describe what it should do.", "mobile", "describe"),
  card("mobile", "Test on your phone", [["Android", "scan a QR code"], ["iPhone", "TestFlight"]], "Test it for real: a QR code on Android, TestFlight on iPhone.", "QR", "TestFlight"),
  lst(["User accounts", "Database", "File storage"], "Logins, a database and file storage are included.", "Logins", "database"),
  card("warning", "Google Play catch", [["New personal account", "12 testers for 14 days"]], "One catch: new Google Play accounts need twelve testers for fourteen days.", "catch", "twelve"),
  card("wallet", "Cost", [["Plans", "all of them"], ["Uses", "your normal credits"]], "It's in every plan and uses normal credits. So what's your app idea?", "every", "idea"),
])
SHORTS["gb001j"] = ("GROK BUILD", "#9CA3AF", "Build iPhone Apps Without Owning a Mac", "iPhone Apps", [
  hook("No Mac, no iPhone app?", "Grok Build", "NEW", "0", "Macs needed", "No Mac, so no iPhone app? Use one inside your AI agent.", "Mac", "inside"),
  card("globe", "What you get", [["A cloud Mac", "with Xcode"], ["Plus", "the iOS Simulator"]], "The agent gets its own cloud Mac, with Xcode and the iPhone simulator.", "cloud", "simulator"),
  flow(["Open the agent window", "Choose macOS", "Give it the task"], "Open the agent window, choose macOS, and give it the task.", "macOS", "task"),
  vs("Apple account and signing first", "Simulator runs need neither", "Simulator runs need no Apple account and no signing.", "no", "signing"),
  card("mobile", "Android too", [["Runs", "the full Android emulator"], ["Turn on", "nested virtualization"]], "Android? It can run the full emulator on Linux as well.", "Android", "emulator"),
  lst(["iPhone", "iPad", "Apple Watch"], "It also covers iPad and Apple Watch apps.", "iPad", "Watch"),
  card("star", "Status", [["Beta", "open to all users"], ["Since", "17 Dec 2026"]], "It's a beta, open to all users. So what will you build first?", "beta", "build"),
])
SHORTS["mi001j"] = ("MUSE INTERESTS", META_C, "Stop Muse Chats Shaping Your Instagram Ads", "Instagram Ads", [
  hook("AI chats becoming ads?", "Muse Interests", "FIX", "1", "setting", "Do you want your AI chats to shape your Instagram ads? Check this.", "chats", "ads"),
  card("chat", "What it shares", [["Shared", "a summary of your interests"], ["Not shared", "the whole chat"]], "Muse can share a summary of your interests with Instagram and Facebook.", "summary", "Instagram"),
  flow(["Open Muse", "Settings", "Interests connector"], "Open Muse, go to Settings, and find the Interests connector.", "Settings", "Interests"),
  vs("Connected: summary is shared", "Disconnected: sharing stops", "Tap disconnect, and the sharing stops.", "disconnect", "stops"),
  card("edit", "Or keep it, but clean it", [["Say to Muse", "remove this interest"]], "Or keep it, and just tell Muse to remove one interest.", "keep", "remove"),
  card("warning", "On by default for", [["New Muse users", "with other Meta profiles"]], "For new users with other Meta profiles, it's on by default.", "new", "default"),
  card("clock", "When ads start", [["Meta says", "not before 31 March"]], "Meta says ads won't use it before March thirty first. So, is yours on?", "March", "on"),
])
SHORTS["mg001j"] = ("MUSE GLIMMER 1.5", META_C, "Run Meta's AI on Your Laptop, Offline", "Laptop", [
  hook("AI without internet?", "Muse Glimmer 1.5", "HOW TO", "$0", "open weights", "Want a private AI that works without internet? Run it on your laptop.", "private", "laptop"),
  card("star", "What it can read", [["Text", "yes"], ["Images", "yes"], ["Video", "yes"]], "It understands text, images and video, right on your computer.", "images", "video"),
  card("bolt", "What you need", [["Mac", "32 GB memory"], ["PC", "24 GB graphics card"]], "You need a Mac with thirty two gigs, or a twenty four gig graphics card.", "Mac", "card"),
  card("code", "Install", [["1", "uv pip install muse-inference"]], "First, install the free tool, called muse inference.", "install", "free"),
  card("code", "Then two commands", [["Download", "muse-inference pull glimmer_1_5"], ["Start", "muse-inference serve"]], "Then pull the model, and start it with serve.", "pull", "serve"),
  card("lock", "Test it", [["Try", "turn Wi-Fi off"], ["Meta's demo", "did exactly that"]], "Now turn the Wi-Fi off. It still answers.", "off", "answers"),
  card("check", "License", [["Apache 2.0", "commercial use is fine"]], "It's Apache licensed, so you can use it at work. Ready to go offline?", "Apache", "offline"),
])
SHORTS["mv001j"] = ("MUSE REALTIME VOICE", META_C, "Give Your AI Agent a Voice for 2 Cents", "AI Agent", [
  hook("Your agent can only type?", "Muse Realtime Voice", "NEW", "$0.02", "per minute", "Your AI agent can only type? Give it a voice for two cents a minute.", "type", "voice"),
  stat("$1.20", "For 60 minutes of talking", "That's two cents a minute, so one hour is a dollar twenty.", "minute", "hour"),
  vs("Rebuild the whole agent", "Keep it, add a voice on top", "You don't rebuild anything. Your agent thinks, this model talks.", "thinks", "talks"),
  card("globe", "Languages", [["Total", "11"], ["Includes", "English, Hindi, Spanish"]], "It speaks eleven languages, including Hindi and Spanish.", "eleven", "Hindi"),
  stat("200+", "Voices to choose from", "And there are over two hundred voices.", "two", "voices"),
  card("lock", "Do this first", [["API key", "on your server"], ["Never", "inside the app"]], "Keep your API key on the server, never inside the app.", "server", "never"),
  card("warning", "Watch the bill", [["Session", "60 minutes max"], ["Extra", "reasoning tokens"]], "Reasoning tokens cost extra. So what should your agent say first?", "extra", "say"),
])
SHORTS["in001j"] = ("INWORLD STT 1.5", "#7C5CFF", "Transcribe an Hour of Calls for 10 Cents", "Transcribe", [
  hook("Transcription bills too high?", "Realtime STT-1.5", "NEW", "$0.10", "per audio hour", "Paying too much for transcripts? One hour now costs ten cents.", "hour", "ten"),
  card("wallet", "Do the math", [["100 hours", "$10"], ["1,000 hours", "$100"]], "One hundred hours of calls would cost ten dollars.", "hundred", "ten"),
  web("platform.inworld.ai", "STT playground", "Try it first. Open the Inworld playground and speak.", "Try", "speak"),
  vs("Old: 3.85% word errors", "New: 2.53% word errors", "Inworld says word errors in English dropped by a third.", "errors", "third"),
  card("users", "Who said what?", [["Add-on", "speaker labels"], ["Also", "word timestamps"]], "It can also label speakers, but that's a paid add on.", "speakers", "paid"),
  card("code", "Already a customer?", [["Change modelId to", "inworld/inworld-stt-1.5"]], "Already use it? Change one line, the model name.", "one", "name"),
  lst(["30 languages", "Files up to 6 hours", "100 key terms"], "It covers thirty languages. So which calls would you transcribe?", "thirty", "transcribe"),
])
SHORTS["df001j"] = ("DEEPGRAM FLUX 1.5", "#13EF95", "Voice Agent Mishears Names? Change One Line", "Voice Agent", [
  hook("Agent mishears names?", "Deepgram Flux 1.5", "FIX", "1", "line of code", "Does your voice agent mishear names and account numbers? Change one line.", "names", "one"),
  vs("Hears each reply alone", "Remembers the earlier turns", "The new model remembers earlier turns, so short replies make sense.", "remembers", "short"),
  lst(["A quick yes", "Customer names", "Account numbers"], "It's better at a quick yes, at names, and at account numbers.", "yes", "numbers"),
  card("code", "English agents", [["model=", "flux-general-en-v1.5"]], "For English, set the model name to the version one point five one.", "English", "version"),
  card("globe", "Many languages", [["model=", "flux-general-multi-v1.5"], ["Languages", "55, up from 10"]], "The multilingual one now covers fifty five languages, up from ten.", "fifty", "ten"),
  card("warning", "Easy to miss", [["No version in the name", "you still get v1.0"]], "Careful: without the version in the name, you still get the old one.", "without", "old"),
  card("clock", "Not everywhere yet", [["EU, India, Australia", "coming weeks"]], "EU and India endpoints come later. So what does your agent mishear?", "later", "mishear"),
])
SHORTS["ct001j"] = ("CLAUDE FILES", CLA, "Let Claude File Your Documents for You", "Claude", [
  hook("Downloads folder a mess?", "Claude connectors", "HOW TO", "1", "sentence", "Is your downloads folder a mess? Let Claude put files where they belong.", "mess", "files"),
  card("chat", "Say this", [["Attach", "a receipt"], ["Type", "Put this in my Receipts folder"]], "Attach a receipt and say: put this in my Receipts folder.", "receipt", "folder"),
  flow(["Connect your storage app", "Attach the file", "Say where it goes"], "Connect your storage app once, attach the file, and say where it goes.", "Connect", "where"),
  card("book", "It works both ways", [["Type", "Get the Q3 report from my Finance folder"]], "It works backwards too: get the Q three report from my Finance folder.", "backwards", "report"),
  card("lock", "It asks first", [["Before", "the first file, for each app"]], "Claude asks before the first file goes to each app.", "asks", "first"),
  card("warning", "Good to know", [["Can send", "files"], ["Can't send", "whole folders"]], "It sends files, not whole folders.", "files", "folders"),
  card("users", "Who gets it", [["Pro, Max, Ultra", "on now"], ["Free", "rolling out, up to 30 MB"]], "It's on for paid plans, and rolling out on Free. So what gets filed first?", "Free", "filed"),
])
SHORTS["sl001j"] = ("CLAUDE BROWSER", CLA, "Let Claude Sign In Without Your Password", "Claude", [
  hook("AI stuck at the login page?", "Saved logins", "FIX", "1", "sign-in", "Does Claude keep stopping at the login page? Sign in once.", "stopping", "once"),
  flow(["Start a browser task", "Sign in yourself", "Save for next time"], "During a browser task, sign in yourself, then choose Save for next time.", "yourself", "Save"),
  vs("Claude reads your password", "The browser types it, hidden from Claude", "Claude never sees it. The browser types the password.", "never", "browser"),
  card("key", "You still approve", [["Default", "locked with your passkey"], ["Each sign-in", "you say yes"]], "By default it's locked with your passkey, and you approve every sign in.", "passkey", "approve"),
  card("warning", "Think before Always allow", [["Then", "Anthropic holds the key"]], "Careful with Always allow. Then Anthropic holds the key to that password.", "Careful", "key"),
  lst(["Many banks: can't be saved", "Company single sign-on: no"], "Many banks and company logins can't be saved.", "banks", "company"),
  card("users", "Who gets it", [["Plans", "Pro, Max, Ultra"], ["Country", "US only for now"]], "It's a beta in the US, on paid plans. So which login stops you?", "US", "stops"),
])
SHORTS["cs001j"] = ("CLAUDE SHEETS", CLA, "Get a Budget Sheet with Formulas from One Line", "Budget Sheet", [
  hook("Hate writing formulas?", "Claude Sheets", "HOW TO", "350+", "functions", "Hate writing spreadsheet formulas? Type one line and get the whole sheet.", "formulas", "whole"),
  card("chat", "Type this", [["Example", "Make a hiring budget by team and quarter"]], "Type: make a hiring budget by team and quarter.", "budget", "quarter"),
  vs("Empty grid, blinking cursor", "Tabs, formulas, totals", "You get tabs, formulas and totals, ready to edit.", "tabs", "edit"),
  card("edit", "Need one formula?", [["Type", "= and describe it"], ["Then", "Write this formula"]], "Need one formula? Type equals, then describe it in plain words.", "equals", "plain"),
  card("x", "Error in a cell?", [["Click", "Fix with Claude"]], "See an error? Click Fix with Claude.", "error", "Fix"),
  card("book", "Take it with you", [["Export", "Excel or CSV"], ["Not yet", "macros, PDF export"]], "Export it to Excel. Macros don't work yet.", "Excel", "Macros"),
  card("gift", "Free plan too", [["Status", "rolling out to every plan"], ["Works on", "web, desktop, phone"]], "It's rolling out to every plan, even Free. So what's your first sheet?", "Free", "first"),
])
SHORTS["cw001j"] = ("CLAUDE WHITEBOARDS", CLA, "Turn Messy Ideas into a Plan with Claude", "Claude", [
  hook("Ideas all over the place?", "Claude Whiteboards", "HOW TO", "$0", "on the free plan", "Ideas all over the place? Put them on one board and let Claude sort them.", "Ideas", "sort"),
  vs("30 random sticky notes", "Groups by theme, with next steps", "Before: random notes. After: groups by theme.", "random", "theme"),
  card("chat", "Start with this", [["Type", "Start a whiteboard to plan our product launch"]], "Say: start a whiteboard to plan our product launch.", "whiteboard", "launch"),
  card("wave", "Or just talk", [["Tap", "the microphone"], ["Then", "the check mark"]], "Or tap the microphone and think out loud.", "microphone", "loud"),
  card("bolt", "The best part", [["Type", "Turn this board into a project plan"]], "Then the best part: turn this board into a project plan.", "best", "plan"),
  lst(["Export as PNG", "Send to Miro or Lucid", "Make it a doc or deck"], "Export a picture, or send it to Miro or Lucid.", "picture", "Miro"),
  card("users", "Free plan", [["Boards", "yes"], ["Sharing", "paid plans only"]], "Free boards stay private. Sharing needs a paid plan. So what's on your mind?", "private", "mind"),
])
SHORTS["cl001j"] = ("CLAUDE VOICE", CLA, "Make Claude Understand Your Language", "Claude", [
  hook("Claude mishears you?", "Voice settings", "FIX", "1", "setting", "Does Claude mishear you when you speak? It may be set to the wrong language.", "mishear", "wrong"),
  card("mobile", "On your phone", [["Open", "Settings"], ["Tap", "Voice and dictation"], ["Pick", "Language"]], "On your phone: Settings, Voice and dictation, then Language.", "phone", "Language"),
  card("globe", "On a computer", [["Open", "Settings, Capabilities"], ["Then", "Voice, Spoken language"]], "On a computer: Settings, Capabilities, Voice, then Spoken language.", "computer", "Spoken"),
  vs("Voice mode set, dictation forgotten", "Set both, they're separate", "On the phone, voice mode and dictation are separate. Set both.", "separate", "both"),
  card("star", "What's new", [["More languages", "since 17 Dec 2026"], ["Status", "beta"]], "Claude added more languages this December, so check the list again.", "more", "again"),
  card("users", "Who gets it", [["Plans", "all, including Free"], ["Dictation", "phones only"]], "It's on every plan, even Free. Dictation is for phones only.", "Free", "phones"),
  card("chat", "Test it", [["Say", "one hard sentence"], ["Check", "the text"]], "Now say one hard sentence. Did Claude get it this time?", "hard", "time"),
])
SHORTS["nc001j"] = ("GEMINI COMICS", GOO, "Turn Boring Notes into a Comic Book", "Comic", [
  hook("Notes too boring to read?", "Gemini Notebook", "HOW TO", "1", "click", "Notes too boring to read? Turn them into a comic.", "boring", "comic"),
  vs("Before: ten pages of text", "After: a comic that explains it", "Before: pages of text. After: a comic that explains it.", "Before", "After"),
  flow(["Open your notebook", "Studio panel", "Comic"], "Open your notebook, go to the Studio panel, and pick Comic.", "Studio", "Comic"),
  lst(["Visual style", "Language", "Format", "Length"], "Choose the style, the language, the format and the length.", "style", "language"),
  card("edit", "Don't like a page?", [["Open the comic", "Revise"], ["Type", "what to change"]], "Don't like one page? Click Revise and type what to change.", "Revise", "change"),
  card("mobile", "On your phone", [["Google's tip", "use portrait mode"]], "On your phone, portrait mode scrolls page by page.", "phone", "portrait"),
  card("warning", "Before an exam", [["Google says", "comics may contain mistakes"]], "It can get facts wrong, so check it. Which chapter becomes a comic?", "wrong", "chapter"),
])
SHORTS["pv001j"] = ("GOOGLE VIDS", GOO, "Turn a PDF into a Video in Google Vids", "PDF", [
  hook("Nobody reads your PDF?", "Google Vids", "HOW TO", "30 s", "to 3 min video", "Nobody reads your PDF? Turn it into a short video.", "Nobody", "video"),
  flow(["Open the PDF in Vids", "Transform, top right", "Turn into video"], "Open it in Google Vids, click Transform, then Turn into video.", "Transform", "Turn"),
  card("video", "Pick the type", [["1", "Summary"], ["2", "Pitch"], ["3", "Step by step guide"]], "Pick a type: a summary, a pitch, or a step by step guide.", "summary", "pitch"),
  card("clock", "Pick the length", [["Short", "30 seconds"], ["Medium", "1 minute"], ["Long", "2 to 3 minutes"]], "Pick a length, from thirty seconds to three minutes.", "thirty", "three"),
  vs("Random stock pictures", "Images from your own PDF", "It uses the images from your own file automatically.", "images", "own"),
  card("wave", "Before you click Create", [["Check", "script and voice"], ["Delete", "scenes you don't need"]], "Check the script, choose the voice, and click Create.", "script", "Create"),
  card("users", "Who gets it", [["Google AI", "Plus, Pro, Ultra"], ["Workspace", "most business plans"]], "You need a Google AI or Workspace plan. So which PDF goes first?", "plan", "PDF"),
])
SHORTS["su001j"] = ("SUNO SPIN", "#F97316", "Make an AI Song Without Writing a Prompt", "AI Song", [
  hook("Can't describe the song?", "Suno Spin", "NEW", "0", "prompts", "Can't describe the song in your head? You don't need a prompt anymore.", "describe", "prompt"),
  flow(["Tap a preset", "Listen", "Change it as it plays"], "Tap a preset, listen, and change it as you go.", "preset", "change"),
  card("wave", "What you can change", [["Genre", "mix several"], ["Vocals", "male, female, duet, choir"], ["Vibe", "calm to hype"]], "Mix genres, switch the singer, or move from calm to hype.", "genres", "hype"),
  flow(["Suno app", "Library", "New Spin"], "In the Suno app, open Library and tap New Spin.", "Library", "Spin"),
  card("warning", "Don't lose it", [["Love a song?", "tap Like"], ["Not saved", "gone when the Spin ends"]], "Love one? Tap Like. Unsaved songs disappear when the Spin ends.", "Like", "disappear"),
  card("gift", "On every plan", [["You get", "a monthly Spin allowance"], ["Song credits", "separate"]], "Every plan has a monthly allowance, separate from your credits.", "Every", "separate"),
  card("mobile", "Where", [["iPhone and Android", "version 1.101 or newer"]], "It's in the phone app. So which song is stuck in your head?", "phone", "head"),
])
SHORTS["mk001j"] = ("CHATGPT MARKETING", OAI, "Ask ChatGPT Why Customers Don't Buy", "ChatGPT", [
  hook("Visitors, but no sales?", "Marketing plugin", "HOW TO", "1", "question", "Lots of visitors but no sales? Ask ChatGPT this one question.", "sales", "question"),
  card("chat", "Copy this prompt", [["Ask", "What's stopping [audience] from trying [product]?"]], "What's stopping my audience from trying my product?", "stopping", "product"),
  card("book", "Add this line", [["Then", "compare our interviews with recent public reviews"]], "Then: compare our customer interviews with recent public reviews.", "interviews", "reviews"),
  card("check", "Make it prove it", [["End with", "link each finding to its source"]], "And finish with: link each finding to its source.", "link", "source"),
  flow(["Install Marketing plugin", "Connect your tools", "Add your brand"], "It works best with the new Marketing plugin, connected to your tools.", "Marketing", "tools"),
  lst(["Canva", "Figma", "Notion", "HubSpot"], "It connects to Canva, Figma, Notion and HubSpot.", "Canva", "HubSpot"),
  card("warning", "Availability", [["Depends on", "plan, region, workspace"]], "Availability depends on your plan and region. So what is stopping them?", "plan", "stopping"),
])
SHORTS["aw001j"] = ("CHATGPT WATCH", OAI, "Message Your ChatGPT Dot from Apple Watch", "Apple Watch", [
  hook("Phone in the other room?", "ChatGPT dots", "HOW TO", "3", "steps", "Phone in the other room? Talk to your ChatGPT dot from your watch.", "other", "watch"),
  flow(["iPhone Watch app", "Install ChatGPT", "Sign in with iPhone"], "On your iPhone, open the Watch app, install ChatGPT, and sign in.", "install", "sign"),
  lst(["Read its messages", "Dictate a reply", "Start a voice call"], "Read messages, dictate a reply, or start a voice call.", "dictate", "call"),
  vs("Every ChatGPT chat", "Only your dot", "One catch: normal chats aren't there. Only your dot is.", "catch", "dot"),
  card("bolt", "One-tap access", [["Hold", "the watch face"], ["Tap", "Edit, add ChatGPT"]], "Hold the watch face, tap Edit, and add it for one tap access.", "Hold", "Edit"),
  card("check", "You need", [["Watch", "watchOS 26 or later"], ["Phone", "paired iPhone, online"]], "You need watchOS twenty six and an iPhone that's online.", "need", "online"),
  card("users", "Who gets it", [["Plans", "Plus, Pro, Business"], ["Age", "18+"]], "It's for Plus, Pro and Business. So, where did you leave your phone?", "Plus", "phone"),
])
SHORTS["pi001j"] = ("PERPLEXITY APPS", PPX, "Turn an AI-Made Tool into a Desktop App", "Desktop App", [
  hook("Lost that AI tool again?", "Perplexity Computer", "HOW TO", "1", "click", "Built a tool with AI and lost it in your chats? Install it.", "lost", "Install"),
  card("chat", "First, make one", [["Type", "Build a habit tracker with a weekly streak view"]], "First, make one: build a habit tracker with a weekly streak.", "make", "habit"),
  flow(["Open the app's menu", "Install as app", "Opens in its own window"], "Then open its menu, and choose Install as app.", "menu", "Install"),
  vs("Buried in an old chat", "Its own window on your desktop", "Now it opens in its own window, like a normal program.", "own", "normal"),
  lst(["Budget dashboard", "Kanban board", "Habit tracker"], "Good ones to try: a budget dashboard, or a board for your team.", "budget", "board"),
  card("globe", "Where it works", [["Browser", "desktop Chrome or Edge"], ["Since", "16 Dec 2026"]], "It works in Chrome and Edge, on a computer.", "Chrome", "Edge"),
  card("star", "One idea", [["Pick", "a task you do daily"]], "Pick something you do every day. So which tool do you build first?", "every", "build"),
])

LONG = {}
LONG["av22b"] = dict(
    series="ELEVENLABS APPS", music="KLING 4.0", search_kw="ElevenLabs Apps", lang="en",
    title="ElevenLabs Apps: Build Your Own AI Tool",
    beats=[
    hook("Redoing the same AI work?", "ElevenLabs Apps", "NEW", "1", "sentence to build one", "Do you rebuild the same prompts every week? ElevenLabs now turns that work into your own app.", "same", "app"),
    card("image", "The finished result", [["In", "one photo of a bag"], ["Out", "a styled photoshoot"]], "Here is the finished result. One photo of a bag goes in. A styled studio photoshoot comes out. No prompt writing in between.", "photo", "photoshoot"),
    lst(["Pick a ready-made app", "Or describe your own", "Add inputs, press run"], "There are two ways to do it. Pick an app somebody already made, or describe your own in one sentence. Then add your inputs and press run.", "two", "run"),
    lst(["What an app is", "Run one in four steps", "Eight apps worth trying", "Build your own", "Cost and catches"], "In this video: what an app is, how to run one, eight worth trying, how to build your own, and what it costs.", "eight", "costs"),

    CH(1, "What an App is", "Chapter one. What is an app here?", ["app"], "app"),
    card("star", "ElevenCreative Apps", [["By", "ElevenLabs"], ["Launched", "17 December 2026"], ["Library", "hundreds of apps"]], "ElevenLabs launched this on December seventeenth. The library already has hundreds of ready made apps.", "seventeenth", "hundreds"),
    vs("Model, prompt, settings again", "One small tool, only the inputs", "Normally you choose a model, write a prompt, and change the settings, every single time. An app hides all of that. You only see the inputs.", "every", "inputs"),
    card("bolt", "Same steps, every run", [["Each app", "does one job"], ["New product", "just new inputs"]], "Each app does one job, and runs the same steps every time. So a new product only means a new photo, not a new setup.", "one", "new"),
    card("wave", "Sound is built in", [["Voices", "yes"], ["Music", "yes"], ["Sound effects", "yes"]], "And because this is ElevenLabs, voices, music and sound effects can be part of the app too.", "voices", "music"),

    CH(2, "Run your first app", "Chapter two. Run your first app.", ["first"], "first"),
    web("elevenlabs.io/creative", "Apps", "Step one. Open ElevenCreative on the ElevenLabs website, and click Apps.", "one", "Apps"),
    lst(["Explore apps", "Open one", "Read what it needs"], "Step two. Explore the library and open an app. It shows you which inputs it needs, like a photo or a script.", "two", "inputs"),
    card("edit", "ElevenLabs' example", [["Photo", "bag.jpg"], ["Mood", "warm minimalist studio, soft light"]], "Step three. Fill them in. In the ElevenLabs example, that's a bag photo, plus a mood: warm minimalist studio, soft natural light.", "three", "mood"),
    flow(["Press run", "Check the result", "Change one input", "Run again"], "Step four. Press run, and look at the result. Not right? Change one input, and run it again.", "four", "one"),
    card("image", "Better inputs, better output", [["Photo", "sharp, one product, plain background"], ["Mood", "place + light + colors"]], "A quick tip. Use a sharp photo with only one product in it. And for the mood, always name three things: the place, the light, and the colors.", "sharp", "three"),

    CH(3, "Eight apps to try", "Chapter three. Eight apps worth trying.", ["eight"], "eight"),
    card("image", "For photos", [["Relight", "eight lighting looks"], ["Outfit swap", "new clothes, same person"]], "For photos: Relight gives you eight lighting looks from one picture. Outfit swap changes the clothes.", "Relight", "Outfit"),
    card("star", "For color", [["Huedini", "recolor with a palette"], ["Good for", "matching your brand"]], "Huedini recolors an image with a palette you choose. That's handy when everything has to match your brand.", "recolors", "brand"),
    card("video", "For video", [["Recast", "swap the main character"], ["Orbit", "a new camera angle"]], "For video: Recast swaps the main character, but keeps the motion, the scene and the camera. Orbit shows the same shot from a new angle.", "Recast", "Orbit"),
    card("globe", "For other languages", [["Dub & Sync", "new language + matching lips"]], "Dub and Sync translates a video and matches the lips, in one step. Before, that was two separate jobs.", "Dub", "lips"),
    card("wave", "For voice and music", [["Compare voices", "one script, many voices"], ["Song from lyrics", "words in, song out"]], "And for sound: Compare voices reads one script in several voices, so you can choose. Song from lyrics does exactly what it says.", "Compare", "lyrics"),
    vs("Use someone's face without asking", "Use your own, or get permission", "One rule here. With face, voice and outfit apps, use your own photos, or ask the person first.", "rule", "ask"),

    CH(4, "Build your own", "Chapter four. Build your own app.", ["own"], "own"),
    card("chat", "Meet Producer", [["What", "the ElevenCreative agent"], ["You", "describe the tool"], ["It", "builds the app"]], "You build it by talking to Producer. That's the agent inside ElevenCreative. You describe the tool, and it builds the app.", "Producer", "describe"),
    lst(["The job", "The inputs", "The output"], "My advice: say three things. The job, the inputs, and the output.", "three", "output"),
    card("edit", "Example 1: online shop", [["Say", "a photoshoot tool for my bag line"], ["Inputs", "photo and mood"]], "Example one. An online shop. A photoshoot tool for my bag line. Inputs: one photo, and a mood.", "shop", "mood"),
    card("edit", "Example 2: ad maker", [["Say", "cut one ad into five formats"], ["Inputs", "one video"]], "Example two. An ad maker. A tool that cuts one ad into five formats. Input: one video.", "ad", "five"),
    card("edit", "Example 3: YouTuber", [["Say", "dub my video for a new market"], ["Inputs", "video and language"]], "Example three. A YouTuber. A tool that localizes my video for a new market. Inputs: the video, and the language.", "YouTuber", "language"),
    lst(["Build an app for product photos", "Inputs: one photo, one mood", "Output: a styled studio photo"], "Here is a full request you can copy. Build an app for product photos. Inputs: one photo, and one mood. Output: a styled studio photo that uses my brand colors.", "copy", "brand"),
    flow(["Run it with an easy example", "Run it with a hard one", "Tell Producer what to fix"], "Then test it twice. Once with an easy example, and once with a difficult one. If something looks wrong, tell Producer exactly what to fix.", "twice", "fix"),
    card("check", "Keep it on brand", [["Producer uses", "your brand kit"], ["So", "every output matches"]], "Producer can use your brand kit. So the results keep your look, even when someone else on the team runs the app.", "brand", "team"),
    vs("One giant app for everything", "Small apps, one job each", "Don't ask for one giant app that does everything. Make small apps, with one job each. They're easier to check, and easier to fix.", "small", "check"),

    CH(5, "Cost and catches", "Chapter five. What does it cost?", ["cost"], "cost"),
    card("wallet", "Price per month", [["Free", "$0, 10k credits"], ["Starter", "$6, 30k credits"], ["Creator", "$22, 121k credits"]], "ElevenLabs plans start at zero dollars with ten thousand credits. Starter is six dollars, and Creator is twenty two.", "zero", "Creator"),
    card("wallet", "In rupees, roughly", [["Starter", "about ₹510"], ["Creator", "about ₹1,870"]], "In rupees, that's roughly five hundred ten for Starter, and one thousand eight hundred seventy for Creator, before tax.", "rupees", "tax"),
    card("warning", "What we don't know", [["Credits per app run", "not on the launch page"], ["So", "test with one run"]], "The catch: the launch page doesn't say how many credits one run costs. So run it once, check your credits, and then decide.", "catch", "once"),
    card("gift", "Free to try", [["Some image apps", "no account needed"], ["Example", "Photo to Sketch"]], "Some simple image apps are free to try without an account. Photo to Sketch is one of them.", "free", "Sketch"),
    card("warning", "Check the output", [["Look at", "hands, text, logos"], ["Listen to", "names, numbers"]], "And always check the output yourself. Look at hands, text and logos. Listen for names and numbers.", "check", "logos"),

    CH(6, "Verdict", "Last chapter. Who should use it?", ["who"], "who"),
    b("verdict", dict(items=[dict(who="Small shop", when="Product photos in new settings"), dict(who="Creator", when="Dubbing and video remixes"),
                             dict(who="Marketing team", when="One ad in many versions")]),
      "Small shops: product photos in new settings. Creators: dubbing and remixes. Marketing teams: one ad in many versions.", "shops", "teams"),
    vs("A one-time picture", "Work you repeat every week", "If you need one picture, once, you don't need an app. If you repeat the same work every week, build one.", "once", "repeat"),
    lst(["Open Apps in ElevenCreative", "Run a ready-made one first", "Then build your own", "Check credits after one run"], "Recap: open Apps, run a ready made one first, then build your own, and check your credits after one run.", "first", "credits"),
    B("CTA", "cta", dict(title="Comment below", follow="Omilabs"), "Which job would you turn into an app? Tell me in the comments, and subscribe to Omilabs for AI tools explained simply.", ["comments", "subscribe"], "comments"),
    ],
    thumb=dict(a="ElevenLabs", b="", top="NEW", hook="STOP REDOING THIS", accent=EL, colorA="#111111"),
)

if __name__ == "__main__":
    U.SHORTS, U.LONG = SHORTS, LONG
    sys.exit(1 if U.write(os.path.dirname(os.path.abspath(__file__))) else 0)
