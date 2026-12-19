# Update batch (19 Dec 2026, every-2-days Omilabs routine): one Short per usable AI update of 14-18 Dec 2026 + long av21 (Gemini Helium).
# Rules v3/v4 + viral audit (4 Dec) + English only (9 Dec) + topic mix (12 Dec) + research->video rule (15 Dec).
# Facts ONLY from these official pages (read 19 Dec 2026):
#   Gemini on Mac (15 Dec): gemini.google/release-notes + support.google.com/gemini/answer/18956635 (free; US, India, Japan, Korea; English; 18+; personal).
#   Gemini files on Mac, Windows mini chat (15 Dec): gemini.google/release-notes.
#   Gemini Helium (18 Dec): blog.google/.../gemini-models/introducing-gemini-helium. Live 1 / Live Duplex 1 (16 Dec): .../gemini-live-duplex-1.
#   Lyria 4 (15 Dec): blog.google/.../google-labs/introducing-lyria-4 + deepmind.google/models/model-cards/lyria-4.
#   Immersive Audio Overviews (16 Dec): blog.google/.../gemini-notebook/immersive-audio-overviews-gemini-notebook.
#   GPT-Live-1.2 (18 Dec): openai.com/index/introducing-gpt-live-1-2.
#   Claude quick write + live translation (17 Dec): claude.com/resources/articles/talk-instead-of-type, support.claude.com/en/articles/18981055,
#     claude.com/changelog/claude-translates-face-to-face-conversations. Widgets (14 Dec): claude.com/resources/articles/make-widgets + support pages.
#     Claude Design inside Claude (14 Dec): claude.com/changelog/claude-design-built-into-claude.
#   Eleven Lipsync (17 Dec): elevenlabs.io/blog/eleven-lipsync + docs/overview/capabilities/lipsync. Voice Design v4: elevenlabs.io/docs/eleven-creative/voices/voice-design
#     + docs/overview/capabilities/voice-remixing.
#   Muse Video 2 / Image 2 (16 Dec): about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features + dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2.
#   Kling 4.5 Preview (14 Dec): Kling AI press release (ACCESS Newswire). Lightroom switch (16 Dec): helpx.adobe.com/lightroom/desktop/edit-photos/turn-generative-ai-features-off-or-on.
#   Perplexity for Engineering (17 Dec): perplexity.ai/hub/blog/introducing-perplexity-for-engineering. Mistral 5 (17 Dec): mistral.ai/news/mistral-5.
#   Copilot in Xcode GA (16 Dec): blog.github.com/changelog/2026-12-16-github-copilot-in-xcode-now-in-stable-ga.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import specs_ud as U
from specs_ud import b, hook, vs, card, flow, lst, web, stat, EL, OAI, GOO, CLA
from specs_long import B, CH

META_C, PPX = "#0866FF", "#20B8CD"
SHORTS = {}
SHORTS["mc001h"] = ("GEMINI ON MAC", GOO, "Let Gemini Do Boring Mac Work for Free", "Gemini", [
  hook("Filling forms by hand?", "Gemini for Mac", "FREE NOW", "$0", "India included", "Still filling forms by hand? Gemini can do it on your Mac, free.", "forms", "free"),
  vs("You copy from the PDF, field by field", "Gemini reads the PDF and fills the form", "It reads the PDF and fills in the web form for you.", "reads", "fills"),
  flow(["Gemini, then Settings", "Computer use", "Allow Gemini to work with your Mac"], "Open settings, choose Computer use, and allow Gemini to work with your Mac.", "settings", "allow"),
  card("chat", "Then ask", [["Click", "Task, below the chat box"], ["Type", "@Computer use + your job"]], "Click Task, type at Computer use, and describe the job.", "Task", "describe"),
  vs("It takes over your screen", "It works on its own virtual display", "It works on a separate virtual display, so you keep your cursor.", "separate", "cursor"),
  card("globe", "Who gets it free", [["Countries", "India, US, Japan, Korea"], ["Account", "personal, 18+, English"]], "It's free in India, the US, Japan and Korea.", "India", "Korea"),
  card("lock", "Stay in control", [["Choose", "which apps it can use"], ["Stop", "one click"]], "You choose the apps, and can stop it anytime. So which form goes first?", "choose", "form"),
])
SHORTS["ls001h"] = ("ELEVEN LIPSYNC", EL, "Dubbed Video? Make the Lips Match", "Dubbed Video", [
  hook("Lips don't match the voice?", "Eleven Lipsync", "FIX", "1", "switch", "Dubbed your video, but the lips don't match? Here's the fix.", "lips", "fix"),
  vs("Before: new language, old lips", "After: lips follow the new words", "Before: new words, old lips. After: the mouth follows every word.", "Before", "After"),
  flow(["ElevenLabs Dubbing", "New video project", "Turn on Lipsync"], "In ElevenLabs Dubbing, create a video project and turn on Lipsync.", "Dubbing", "Lipsync"),
  vs("Everyone's face changes", "Only the person speaking changes", "Only the speaker changes. People listening stay as you filmed them.", "Only", "listening"),
  card("video", "Limits", [["Up to 1080p", "60 minutes"], ["Up to 4K", "15 minutes"]], "Videos can be sixty minutes in 1080p, or fifteen in 4K.", "sixty", "fifteen"),
  card("clock", "Be patient", [["Processing", "several times the video length"], ["Failed jobs", "not charged"]], "It takes several times the video's length. Failed jobs aren't charged.", "several", "Failed"),
  card("warning", "Be fair", [["Only use", "videos you have rights to"]], "Use it only on videos you have rights to. So, do your lips match?", "rights", "match"),
])
SHORTS["qt001h"] = ("CLAUDE QUICK WRITE", CLA, "Talk Instead of Typing in Any App", "Typing", [
  hook("Typing the same replies daily?", "Claude quick write", "HOW TO", "1", "key to hold", "Why are you still typing? Hold one key and talk in any app.", "typing", "talk"),
  flow(["Settings, then Desktop app", "Quick write", "Turn on Dictate anywhere"], "In Claude Desktop, open settings and turn on Dictate anywhere.", "settings", "Dictate"),
  card("key", "Hold and talk", [["Mac", "Right Command"], ["Windows, Linux", "Right Ctrl"]], "Hold right Command on Mac, or right Control on Windows.", "Command", "Control"),
  vs("You dictate every word", "You say: decline politely", "Or don't dictate at all. Just say: decline politely. Claude writes it.", "decline", "writes"),
  card("bolt", "Write-for-me keys", [["Mac", "Right Command + Right Option"], ["Windows", "Right Ctrl + Right Shift"]], "Add right Option on Mac, or right Shift on Windows, for that.", "Option", "Shift"),
  lst(["Free plan included", "Esc cancels", "Never types in password managers"], "It's in beta, even on the free plan. Escape cancels.", "free", "Escape"),
  card("lock", "Privacy", [["Screenshots", "none taken"], ["Audio", "not stored"]], "It takes no screenshots and stores no audio. So why are you still typing?", "no", "typing"),
])
SHORTS["ov001h"] = ("GPT-LIVE 1.2", OAI, "Show ChatGPT the Problem, Don't Type It", "ChatGPT", [
  hook("Can't explain the problem?", "GPT-Live-1.2", "NEW", "Live", "video + voice", "Can't explain what's broken? Just show ChatGPT on live video.", "broken", "show"),
  vs("Old way: type, wait, type again", "Now: it sees, listens and talks together", "It now sees, listens and talks, all at the same time.", "sees", "same"),
  flow(["Start a voice chat", "Tap the video icon, top right", "Point your camera"], "Start a voice chat, tap the video icon at the top right.", "voice", "video"),
  card("mobile", "Stuck in an app?", [["Open", "the + menu in voice"], ["Tap", "Share screen"]], "Stuck inside an app? Tap plus, then Share screen.", "plus", "Share"),
  card("users", "Who gets live video", [["Plans", "Plus, Pro, Business, Enterprise"], ["Phones", "iOS and Android"]], "Live video is for paid plans, on iPhone and Android.", "paid", "Android"),
  card("gift", "On the free plan", [["You get", "GPT-Live-1.2 Quip for voice"]], "Free users get a smaller version for voice.", "Free", "voice"),
  card("warning", "It can miss things", [["Weak at", "quick moves, tiny text"]], "It can miss quick moves and tiny text. So what's broken at your place?", "miss", "broken"),
])
SHORTS["vt001h"] = ("MUSE VIDEO 2", META_C, "Fix One Moment in an AI Video", "AI Video", [
  hook("One bad second in your video?", "Muse Video 2", "FIX", "1", "frame to pick", "One bad second in your AI video? Don't make it all again.", "bad", "again"),
  vs("Generate the whole clip again", "Pick the frame, say the change", "Pick the exact frame and say what to change.", "frame", "change"),
  card("chat", "Meta's own example", [["Say", "make the lighting warmer here, then switch to a wide shot"]], "Like: make the lighting warmer here, then switch to a wide shot.", "warmer", "wide"),
  flow(["Open the Muse app", "Describe your video", "Review, pick, change"], "Open the Muse app, describe your video, then review and change it.", "Muse", "review"),
  stat("30 s", "Longest clip, with matching sound", "Clips can be thirty seconds, with sound that matches.", "thirty", "sound"),
  lst(["Extend a clip", "Keep the same character", "Build several scenes"], "You can extend a clip and keep the same character across scenes.", "extend", "character"),
  card("warning", "Good to know", [["Quality", "720p"], ["Hidden mark", "labels it as AI"]], "Output is 720p, with a hidden AI mark. So which second is bad?", "hidden", "second"),
])
SHORTS["vr001h"] = ("VOICE DESIGN V4", EL, "Describe a Voice and ElevenLabs Makes It", "ElevenLabs", [
  hook("Can't find the right voice?", "Voice Design v4", "HOW TO", "3", "voices per click", "Can't find the right voice? Describe it, and get three in one click.", "right", "three"),
  flow(["Voices, then My Voices", "Add a new voice", "Voice Design"], "Open Voices, then My Voices, add a new voice, and pick Voice Design.", "Voices", "Design"),
  card("edit", "Write it like this", [["Line 1", "Native English. Female, 30s."], ["Line 2", "Persona: calm teacher"], ["Line 3", "Emotion: warm, patient"]], "Write the language, gender and age. Then the persona, then the emotion.", "persona", "emotion"),
  vs("Add echo, sounds like a phone", "Describe the person, not effects", "Skip words like reverb or phone. Describe the person.", "Skip", "person"),
  card("wave", "Almost right?", [["Use", "Remix"], ["Change", "accent or age"], ["Limit", "remix as often as you like"]], "Almost right? Remix it, and change only the accent or the age.", "Remix", "accent"),
  card("wallet", "Cost", [["Charged", "per click, on preview text length"], ["Not", "per voice option"]], "You pay once per click, not for each of the three voices.", "once", "three"),
  vs("Copy a real person's voice", "Invent a new one", "So stop searching. What would your perfect voice sound like?", "stop", "perfect"),
])
SHORTS["lt001h"] = ("CLAUDE TRANSLATE", CLA, "Claude Translates Your Conversation Out Loud", "Claude", [
  hook("Don't speak their language?", "Claude voice mode", "HOW TO", "50", "languages", "Don't speak their language? Put one phone between you.", "language", "one"),
  vs("Type, translate, show the screen", "Speak. Claude says it in their language", "You speak. Claude says it out loud in their language, and back.", "speak", "back"),
  flow(["Update the Claude app", "Start a chat", "Say who you're talking to"], "Update the Claude app and start a chat.", "Update", "chat"),
  card("chat", "Say exactly this", [["Say", "help me talk with someone who speaks French"]], "Say: help me talk with someone who speaks French.", "talk", "French"),
  stat("50", "Voice mode languages (was 15)", "Voice mode now covers fifty languages, up from fifteen.", "fifty", "fifteen"),
  card("users", "Who gets it", [["Plans", "Pro, Max, Ultra"], ["Phones", "iPhone, Android"], ["Status", "beta"]], "It's in beta for Pro, Max and Ultra, on iPhone and Android.", "beta", "Pro"),
  card("warning", "Be careful", [["Tell them", "Claude is translating"], ["Double-check", "anything important"]], "Tell them it's an AI, and check anything important. So who will you talk to?", "Tell", "talk"),
])
SHORTS["kd001h"] = ("KLING 4.5", "#16A34A", "Test AI Videos in Draft Mode First", "AI Videos", [
  hook("Wasting credits on bad clips?", "Kling 4.5 Preview", "HOW TO", "480p", "draft first", "Wasting credits on bad AI clips? Make a cheap draft first.", "Wasting", "draft"),
  vs("Render in 1080p and hope", "Draft in 480p, then render the winner", "Don't render and hope. Draft it small, then render the winner.", "Draft", "winner"),
  flow(["Write your scene", "Draft Mode, 480p", "Pick the best one", "Render in 1080p"], "Write the scene, try it in Draft Mode, and pick the best one.", "Draft", "best"),
  stat("45 s", "In a single generation", "One generation can now be forty five seconds long.", "One", "forty"),
  lst(["Dialogue", "Music", "Sound effects"], "Dialogue, music and sound effects come with the video.", "Dialogue", "sound"),
  card("video", "Shapes", [["Shorts and Reels", "9:16"], ["YouTube", "16:9"], ["Also", "1:1, 21:9, 4:3, 3:4"]], "It does vertical for Shorts and wide for YouTube.", "vertical", "wide"),
  card("users", "Who gets it", [["Now", "Kling subscribers worldwide"], ["Starts from", "text or an image"]], "It's open to Kling subscribers. So why pay full price for a test?", "subscribers", "test"),
])
SHORTS["gh001h"] = ("GEMINI HELIUM", GOO, "Use Google's New Gemini Helium for Free", "Gemini Helium", [
  hook("Where is the new model?", "Gemini Helium", "HOW TO", "$0", "in the Gemini app", "Can't find Google's new Gemini Helium? Free users already have it.", "find", "Free"),
  vs("Search for it in a menu", "Leave the model on Auto", "Free users don't pick it. Leave the model on Auto.", "pick", "Auto"),
  flow(["You ask something", "Auto checks the prompt", "Helium answers if it fits"], "Gemini reads your prompt, and uses Helium when it fits.", "reads", "Helium"),
  stat("40%", "Fewer output tokens than Hydrogen (Google's test)", "Google says it uses forty percent fewer tokens for the same top score.", "forty", "same"),
  web("aistudio.google.com", "Gemini Helium", "Want to choose it yourself? Open Google AI Studio.", "choose", "Studio"),
  card("wallet", "API price", [["Input", "$1.50 per 1M tokens"], ["Output", "$7.50 per 1M tokens"]], "For apps, it's a dollar fifty in, and seven fifty out.", "dollar", "seven"),
  card("star", "Good for", [["Many small jobs", "yes"], ["Coding agents", "yes"], ["Memory", "1M tokens"]], "It's built for lots of everyday tasks. So which one will you try first?", "everyday", "first"),
])
SHORTS["wg001h"] = ("CLAUDE WIDGETS", CLA, "Make Your Own Phone Widget with One Line", "Phone Widget", [
  hook("No widget does what you need?", "Claude widgets", "HOW TO", "1", "sentence", "No widget does what you need? Build your own with one sentence.", "No", "one"),
  card("chat", "Say this", [["Ask", "make me a home screen widget that tracks my water"]], "Tell Claude: make me a home screen widget that tracks my water.", "Claude", "water"),
  vs("Before: hunt the app store", "After: your own widget, on your screen", "A minute ago it was an idea. Now it's on your screen.", "idea", "screen"),
  flow(["Android: tap Add to home screen", "iPhone: Edit, then Add Widget", "Pick Claude"], "On Android, tap Add to home screen. On iPhone, tap Edit, then Add Widget.", "Android", "iPhone"),
  lst(["Next meeting + join button", "Launch countdown", "Game scoreboard"], "Try a next meeting card, a countdown, or a scoreboard.", "meeting", "countdown"),
  card("mobile", "You need", [["iPhone", "iOS 26.4 or later"], ["Android", "12 or later"], ["Plan", "Pro, Max or Ultra"]], "You need Pro or higher, and a recent phone system.", "Pro", "recent"),
  card("warning", "Limits", [["Refresh", "every 15 to 60 min"], ["Alerts", "timers don't notify"]], "It refreshes every fifteen to sixty minutes. So what will yours do?", "fifteen", "yours"),
])
SHORTS["ly001h"] = ("LYRIA 4", GOO, "Change One Part of an AI Song, Keep the Rest", "AI Song", [
  hook("Love the song, hate the chorus?", "Lyria 4", "FIX", "1", "section at a time", "Love your AI song, but hate the chorus? Change only that part.", "chorus", "only"),
  vs("Generate a whole new song", "Rework one section, keep the rest", "Don't start over. Rework one section and keep the rest.", "one", "keep"),
  web("flowmusic.google", "Create", "Open Google Flow Music and describe your song in plain words.", "Flow", "describe"),
  lst(["Swap an instrument", "Rewrite lyrics, same melody", "Change the genre"], "Swap an instrument, or rewrite the lyrics on the same melody.", "Swap", "lyrics"),
  card("wave", "Start from your own idea", [["Upload", "a hum, a riff or a drum loop"]], "Or hum a tune, upload it, and build the song from that.", "hum", "upload"),
  stat("5 min", "Longest track, about", "Tracks can run up to about five minutes.", "Tracks", "five"),
  card("warning", "Good to know", [["Vocal uploads", "vary by region"], ["Every track", "hidden SynthID mark"]], "Every track carries a hidden AI mark. So which part would you change?", "hidden", "change"),
])
SHORTS["gw001h"] = ("GEMINI ON WINDOWS", GOO, "Alt+G: Ask Gemini Without Leaving Your App", "Gemini", [
  hook("Switching tabs to ask AI?", "Gemini for Windows", "SHORTCUT", "Alt+G", "opens mini chat", "Switching tabs just to ask AI something? Press two keys instead.", "tabs", "two"),
  vs("Copy, switch tab, paste, ask", "Press Alt + G, ask right there", "Press Alt and G. A small chat opens right over your work.", "Alt", "small"),
  flow(["Get the Gemini Windows app", "Press Alt + G", "Share the window"], "Share the window you're in, and Gemini can see it.", "Share", "see"),
  card("chat", "Then ask", [["In Excel", "why is this formula wrong?"], ["On a page", "explain this chart simply"]], "Ask: why is this formula wrong? No copying, no screenshots.", "formula", "No"),
  web("gemini.google/desktop", "Download", "Get the app from Gemini dot Google slash desktop.", "app", "desktop"),
  card("users", "Who gets it", [["Mini chat", "all users, rolling out globally"], ["Work accounts", "included"]], "Mini chat is rolling out to everyone, work accounts included.", "everyone", "work"),
  card("lock", "Careful", [["Before sharing", "hide private windows"]], "Hide anything private first. So why are you still switching tabs?", "private", "switching"),
])
SHORTS["na001h"] = ("GEMINI NOTEBOOK", GOO, "Turn Class Notes into an Audio Show", "Class Notes", [
  hook("Too bored to read notes?", "Gemini Notebook", "NEW", "Beta", "immersive audio", "Too bored to read your notes? Turn them into an audio show.", "bored", "audio"),
  vs("Before: 20 pages of class notes", "After: a documentary with music", "Before: pages of notes. After: a documentary with music and voices.", "Before", "documentary"),
  flow(["Open Gemini Notebook", "Add your notes", "Pick an audio format"], "Open Gemini Notebook, add your notes, and pick an audio format.", "Open", "format"),
  lst(["Word list: language lesson", "Long report: short explainer", "Class notes: documentary"], "A word list becomes a lesson. A long report becomes a short explainer.", "lesson", "explainer"),
  card("wave", "You can choose", [["Sound", "music and effects"], ["People", "several speakers, accents"]], "You choose the music, sound effects, speakers and accents.", "music", "accents"),
  card("users", "Who gets it", [["Age", "18+"], ["Where", "web and mobile"], ["When", "coming weeks"]], "It's rolling out over the coming weeks, on web and mobile.", "weeks", "mobile"),
  card("warning", "Before the exam", [["Check", "facts against your notes"]], "Check facts against your notes. So which chapter would you listen to?", "Check", "chapter"),
])
SHORTS["cd001h"] = ("CLAUDE DESIGN", CLA, "Start a Design Inside Any Claude Chat", "Claude", [
  hook("Claude Design page gone?", "Claude Design", "FIX", "14 Dec", "moved into Claude", "Did the Claude Design page disappear? It moved inside your chat.", "disappear", "chat"),
  vs("Open a separate design site", "Ask in any chat", "No separate site now. Just ask for a design in any chat.", "separate", "any"),
  card("chat", "Try this", [["Ask", "design a poster for my bakery's Sunday sale"]], "Try: design a poster for my bakery's Sunday sale.", "poster", "Sunday"),
  flow(["Ask in a chat", "Design opens on a full canvas", "Keep editing"], "The design opens on a full canvas, and you keep editing.", "canvas", "editing"),
  lst(["Any chat", "Claude Code", "The Artifacts page"], "Start from a chat, from Claude Code, or from the Artifacts page.", "Code", "Artifacts"),
  card("warning", "Old projects", [["Chats, comments", "do not move over"], ["Projects", "move or download them"]], "Old chats don't move. Move or download your old projects soon.", "Old", "download"),
  card("gift", "Plans", [["Free", "yes"], ["Pro, Max, Ultra, Team", "yes"]], "It works on the free plan too. So what will you design first?", "free", "design"),
])
SHORTS["ig001h"] = ("MUSE ON INSTAGRAM", "#E1306C", "Turn One Photo into a Video for Your Story", "Photo", [
  hook("Only have one photo?", "Instagram + Muse", "HOW TO", "1", "photo needed", "Only have one photo for your story? Turn it into a video.", "one", "video"),
  vs("Before: a still photo", "After: a short styled video", "Before: a still photo. After: a short, styled video.", "still", "styled"),
  flow(["New Instagram story", "Choose your photo", "Restyle it as video"], "Start a story on Instagram, choose your photo, and restyle it.", "story", "restyle"),
  card("chat", "No story? Use chat", [["Open", "Meta AI in WhatsApp or Messenger"], ["Ask", "for an image edit"]], "In WhatsApp or Messenger, ask Meta AI to edit an image.", "WhatsApp", "edit"),
  lst(["Keep the same character", "Use a photo as reference", "Start from a preset idea"], "In the Muse app, use a photo as reference to keep the same character.", "reference", "same"),
  card("lock", "Hidden AI mark", [["Added to", "every image and video"], ["Shown as", "AI on Meta apps"]], "Meta adds a hidden mark, so apps can label it as AI.", "hidden", "label"),
  card("warning", "Be kind", [["Other people's photos", "ask first"]], "Ask before using someone else's photo. So which photo will move first?", "Ask", "move"),
])
SHORTS["gx001h"] = ("GEMINI FILES", GOO, "Get a Real Excel File from Gemini", "Excel", [
  hook("Copying AI tables into Excel?", "Gemini for Mac", "HOW TO", "6", "file types", "Still copying AI tables into Excel? Ask for the file itself.", "copying", "file"),
  vs("Copy the table, fix the columns", "Download a ready .xlsx", "No more broken columns. You get a ready Excel file.", "broken", "ready"),
  card("chat", "Say this", [["Ask", "make an Excel budget for a 3-day Goa trip"]], "Say: make an Excel budget for a three day Goa trip.", "Excel", "Goa"),
  lst(["Word and PowerPoint", "Excel and CSV", "PDF and Markdown"], "It also makes Word, PowerPoint, CSV, Markdown and PDF files.", "Word", "PowerPoint"),
  flow(["Gemini app for Mac", "Chat on one side", "Live Doc or Sheet on the other"], "Edit Google Docs and Sheets live, right next to the chat.", "Docs", "next"),
  card("globe", "Where", [["Chat files on Mac", "rolling out globally"], ["Saved to", "your Drive"]], "It's rolling out globally in the Mac app.", "globally", "Mac"),
  card("warning", "Check the numbers", [["Always", "test the formulas once"]], "Check the formulas once. So which table are you still copying?", "formulas", "copying"),
])
SHORTS["lr001h"] = ("LIGHTROOM", "#31A8FF", "Turn Off Generative AI in Lightroom", "Generative AI", [
  hook("No AI in your photos?", "Adobe Lightroom", "HOW TO", "1", "checkbox", "Don't want generative AI in your photos? There's now one switch.", "photos", "one"),
  flow(["Lightroom, then Preferences", "General", "Untick Generative AI", "Restart the app"], "Open Preferences, then General, and untick generative AI features.", "Preferences", "untick"),
  lst(["Generative Remove", "Generative Expand", "Open Eyes", "Generate Video"], "That turns off Generative Remove, Expand, Open Eyes and more.", "off", "Remove"),
  vs("Your old AI edits disappear", "Old edits stay and still export", "Your old AI edits stay, and they still export.", "old", "export"),
  card("warning", "Not covered", [["Lightroom mobile, web, iPad", "not changed"], ["Plugins", "not changed"]], "It doesn't change the mobile app, the web, or plugins.", "mobile", "plugins"),
  card("check", "Changed your mind?", [["Tick the box", "AI comes back"], ["Then", "restart the app"]], "Want it back? Tick the box and restart.", "back", "restart"),
  card("star", "Useful for", [["Contests", "that ban AI edits"], ["Client work", "with no-AI rules"]], "Handy for contests that ban AI. So, is yours on or off?", "contests", "off"),
])
SHORTS["pe001h"] = ("PERPLEXITY CODE", PPX, "One AI Writes Your Code, Another Checks It", "Code", [
  hook("Trusting one AI with code?", "Perplexity", "NEW", "2", "models, one task", "Trusting one AI with all your code? Make a second one check it.", "one", "check"),
  vs("One model writes and checks itself", "Model A writes, model B reviews", "One model writes. A different one reviews.", "writes", "reviews"),
  flow(["Perplexity Mac app or CLI", "Connect your computer", "Give it a task"], "Get the Mac app or command line tool, and connect your computer.", "Mac", "connect"),
  vs("New model, start from zero", "Switch model, keep the history", "Switch models in the middle. The history stays.", "Switch", "history"),
  card("clock", "Close the laptop", [["Teammates", "keep working in the cloud"], ["Check on them", "web, Slack, phone"]], "Cloud teammates keep working after you close the laptop.", "teammates", "close"),
  card("users", "Who gets it", [["Plans", "Pro and Max"], ["App", "Mac"], ["CLI", "macOS and Linux"]], "It's for Pro and Max plans, on Mac and Linux.", "Pro", "Linux"),
  card("warning", "Still your code", [["Before you merge", "read the changes"]], "Read the changes before you merge. So who's checking your code today?", "Read", "checking"),
])
SHORTS["lv001h"] = ("GEMINI LIVE DUPLEX", GOO, "This AI Listens While It Talks", "AI", [
  hook("AI talks over you?", "Live Duplex 1", "TRY IT", "2", "way at once", "Does voice AI feel like a walkie talkie? This one listens while talking.", "walkie", "listens"),
  vs("You talk. Wait. It talks. Wait.", "Both at once, like a real call", "No waiting for turns. It says mm hmm, and can even cut in.", "waiting", "cut"),
  web("ai.studio/live-duplex", "Start", "Try it in Google AI Studio, at live duplex.", "Try", "Studio"),
  card("edit", "Fun test", [["You", "draw on camera"], ["It", "guesses while you draw"]], "Fun test: draw on camera. It guesses while you draw.", "draw", "guesses"),
  card("mobile", "In the Gemini app", [["You get", "Gemini Live 1"], ["Languages", "70+"]], "The phone app gets its sister, Live 1, in seventy plus languages.", "phone", "seventy"),
  card("code", "Building an agent?", [["Model ID", "gemini-live-duplex-1"], ["Best in", "English for now"]], "Building a voice agent? Duplex works best in English for now.", "agent", "English"),
  vs("Robot phone menus", "Agents that let you interrupt", "So next time you call an AI, will it let you interrupt?", "call", "interrupt"),
])
SHORTS["ml001h"] = ("MISTRAL 5", "#FA520F", "Run Your Own AI Model on One GPU", "AI Model", [
  hook("Sending private data to AI?", "Mistral 5 Nano", "HOW TO", "1", "GPU", "Worried about sending private data to AI? Run the model yourself.", "private", "yourself"),
  flow(["Hugging Face", "Mistral 5 preview weights", "Your own server"], "Download the open weights from Hugging Face to your own server.", "Download", "own"),
  vs("95 billion parameters every time", "Only 7 billion active per step", "It's a ninety five billion model, but only seven billion work at a time.", "ninety", "seven"),
  card("cpu", "What you need", [["Nano", "one NVIDIA Hopper GPU"], ["Flash", "bigger, 422B"]], "Nano runs on a single Nvidia Hopper GPU. That's a server card, not a laptop.", "single", "server"),
  card("wallet", "No server? API price", [["Nano input", "$0.105 per 1M"], ["Nano output", "$0.30 per 1M"]], "No server? The API is about ten cents in, thirty cents out.", "ten", "thirty"),
  card("book", "Check the license", [["Type", "modified MIT"], ["Big companies", "extra terms"]], "Check the license. Big companies have extra terms.", "license", "extra"),
  card("warning", "It's a preview", [["Test", "on your own task first"]], "It's still a preview, so test it. What data would you keep at home?", "preview", "home"),
])
SHORTS["xc001h"] = ("COPILOT IN XCODE", "#8250DF", "Add GitHub Copilot to Xcode in 2 Steps", "Copilot", [
  hook("Coding iPhone apps without help?", "Copilot in Xcode", "HOW TO", "2", "steps", "Coding iPhone apps without help? Add Copilot to Xcode in two steps.", "without", "two"),
  flow(["Update to Xcode 27.3", "Settings, then Intelligence", "Set up GitHub Copilot"], "Update Xcode, open Settings, then Intelligence, and set up GitHub Copilot.", "Settings", "Intelligence"),
  vs("Beta Xcode needed", "Works in the normal version", "You don't need the beta Xcode anymore. The normal version works.", "beta", "normal"),
  card("users", "Which plan?", [["Copilot plans", "all supported"]], "Every Copilot plan is supported.", "Every", "plan"),
  card("chat", "First thing to ask", [["Try", "explain this SwiftUI view"], ["Then", "write a test for it"]], "First, ask it to explain a file. Then ask for a test.", "explain", "test"),
  card("book", "Already have the extension?", [["Copilot for Xcode", "still available"], ["Use", "either one"]], "The older Copilot extension still works, if you prefer it.", "older", "works"),
  card("warning", "Before you ship", [["Always", "build, run and read it"]], "Always build and read what it wrote. So what will you build first?", "read", "build"),
])

LONG = {}
LONG["av21"] = dict(
    series="GEMINI HELIUM", music="KLING 4.0", search_kw="Gemini Helium", lang="en",
    title="Gemini Helium: Google's New Fast AI, Explained",
    beats=[
    hook("Better AI, fewer tokens?", "Gemini Helium", "NEW", "$0", "in the Gemini app", "Can a new AI score higher and use fewer tokens? Gemini Helium does, and free users get it.", "higher", "free"),
    b("table", dict(title="Scores", cols=["Hydrogen", "Helium"], rows=[
        dict(k="Intelligence Index", v=["50", "55"], win=1), dict(k="Long-context test", v=["58.5%", "86.8%"], win=1), dict(k="Agents' Last Exam", v=["67.3%", "74.3%"], win=1)]),
      "Here is the result first. Against Gemini Hydrogen it scores higher on the Intelligence Index, on very long documents, and on an exam made for AI agents.", "higher", "agents"),
    lst(["Free: leave Gemini on Auto", "Choose it: Google AI Studio", "Build with it: the API"], "Want it right now? In the Gemini app, leave the model on Auto. To choose it yourself, open Google AI Studio.", "Auto", "Studio"),
    lst(["What it is", "How to use it free", "Five real jobs", "Price and limits", "Verdict"], "In this video: what it is, how to use it for free, what it's good at, the price, the catches, and my verdict.", "free", "catches"),

    CH(1, "What Helium is", "Chapter one. What is Gemini Helium?", ["Helium"], "Helium"),
    card("star", "Gemini Helium", [["By", "Google DeepMind"], ["Launched", "18 December 2026"], ["Memory", "1M tokens"]], "Google launched it on December eighteenth, twenty twenty six. It can hold one million tokens at once.", "eighteenth", "million"),
    vs("Built to win one giant question", "Built for lots of everyday work", "It isn't made for one giant question. It's made for high volume work, groups of helper agents, and everyday tasks that are still complex.", "volume", "everyday"),
    card("bolt", "Less talking, same score", [["Output tokens", "over 40% fewer"], ["Compared with", "Hydrogen's top score"]], "Google says it matches Hydrogen's top score with over forty percent fewer output tokens. Fewer tokens means faster and cheaper.", "forty", "cheaper"),

    CH(2, "Use it for free", "Chapter two. How to use it for free.", ["free"], "free"),
    web("gemini.google.com", "Auto", "On the free plan, you don't pick Helium from a list. Leave the model on Auto.", "free", "Auto"),
    flow(["You ask", "Auto reads the prompt", "Helium answers when it fits"], "Gemini looks at your prompt, and uses Helium when it's the right model for the job.", "prompt", "right"),
    web("aistudio.google.com", "Gemini Helium", "To choose it on purpose, open Google AI Studio and select Gemini Helium. It's made for developers, but you can simply type a prompt.", "choose", "type"),
    card("users", "Other places", [["Gemini agent", "now the default model"], ["AI Mode in Search", "AI Pro and Ultra only"]], "It's also the default brain of the new Gemini agent. In Google Search, AI Mode gets it for Pro and Ultra subscribers.", "agent", "Ultra"),

    CH(3, "What it's good at", "Chapter three. What is it good at?", ["good"], "good"),
    card("book", "1. Very long files", [["Long-context test", "86.8%"], ["Hydrogen", "58.5%"]], "One: very long files. On Google's test with up to a million tokens, it scored almost eighty seven percent. Hydrogen got fifty eight.", "long", "eighty"),
    card("chat", "Try this", [["Upload", "a long contract or report"], ["Ask", "list every deadline with its page"]], "So upload a long contract and ask: list every deadline, with the page number.", "contract", "deadline"),
    card("code", "2. Coding", [["Repeat file reads", "54% fewer"], ["Cost, medium thinking", "20 to 30% lower"]], "Two: coding. In Google's internal tests it re-read files fifty four percent less, and cost twenty to thirty percent less.", "coding", "less"),
    flow(["One main agent", "Many Helium helpers", "One combined answer"], "Three: teams of agents. One bigger model plans, and many Helium helpers work at the same time. Google showed twenty five testers running in parallel.", "teams", "parallel"),
    card("image", "4. Sorting at scale", [["Google's demo", "10,000 archive images"], ["Job", "sort and label them"]], "Four: sorting. Google used it to classify an archive of ten thousand images.", "sorting", "thousand"),
    card("edit", "5. Slides and designs", [["Google's demo", "34-slide short film"], ["Made in", "Google Slides"]], "Five: building things. Another demo is a short film made from thirty four Google Slides.", "building", "film"),

    card("star", "Who is already using it", [["Box", "finishes work 33% faster"], ["Artificial Agency", "100% valid tool calls"]], "Two companies that tested it early: Box says it finishes work thirty three percent faster than Hydrogen. Artificial Agency reports that every tool call came out in a valid format.", "faster", "valid"),
    lst(["Explain this contract simply", "Find the three biggest risks", "Draft a polite reply about them"], "Here is a prompt chain you can copy. First: explain this contract simply. Then: find the three biggest risks. Then: draft a polite reply about them.", "copy", "risks"),

    CH(4, "Thinking levels", "Chapter four. The setting that changes your bill.", ["bill"], "bill"),
    vs("Maximum thinking for everything", "Low for easy, high for hard", "You can choose how hard it thinks. More thinking means better answers, but more tokens. So use low for easy jobs and high for hard ones.", "hard", "tokens"),
    lst(["Minimal: sort, tag, route", "Medium: summaries, code fixes", "Highest: hard problems"], "My suggestion: minimal for tagging and routing, medium for summaries and small fixes, and the highest level only for hard problems.", "minimal", "highest"),

    card("clock", "Minimal is back", [["Where", "in the API"], ["Good for", "routing, high volume"]], "Minimal thinking is back in the API. Google brought it back for routing, and for apps that send a huge number of requests.", "Minimal", "routing"),
    card("bolt", "Speed in coding", [["Highest level", "turns up to 2x faster"], ["Tested by", "Google, internally"]], "And at the highest level, Google says coding turns are up to two times faster than with Hydrogen.", "highest", "two"),

    CH(5, "Price", "Chapter five. What does it cost?", ["cost"], "cost"),
    card("wallet", "Price per 1M tokens", [["Input", "$1.50 (about ₹128)"], ["Output", "$7.50 (about ₹638)"]], "In the API, one million input tokens cost one dollar fifty. One million output tokens cost seven dollars fifty.", "input", "output"),
    card("chart", "1,000 summaries", [["Input", "2,000 tokens each: $3.00"], ["Output", "200 tokens each: $1.50"], ["Total", "$4.50 (about ₹383)"]], "An example. One thousand summaries, with two thousand tokens in and two hundred out, cost about four dollars fifty in total.", "thousand", "total"),
    vs("Guess the bill", "Tokens in x $1.50, tokens out x $7.50", "The formula is simple. Millions of tokens in, times one fifty. Plus millions of tokens out, times seven fifty. Output costs five times more, so ask for short answers.", "formula", "short"),
    card("gift", "In the Gemini app", [["You pay", "nothing on the free plan"], ["Catch", "Auto decides"]], "In the Gemini app you pay nothing on the free plan. The catch: Auto decides when you get it.", "nothing", "Auto"),

    CH(6, "Safety and catches", "Chapter six. Safety, and the catches.", ["catches"], "catches"),
    card("lock", "Hidden-text attacks", [["Worked on Helium", "1.3%"], ["Worked on Hydrogen", "3.7%"]], "Agents can be tricked by hidden text on a web page. In the test Google shows, only one point three percent of those attacks worked.", "tricked", "percent"),
    card("lock", "Does it stay on task?", [["Actions you didn't ask for", "cut by more than half"], ["Made-up claims", "nearly halved"]], "Google also reports that actions you didn't ask for dropped by more than half, and made up claims were nearly halved. Nearly halved is not zero, so keep checking.", "half", "checking"),
    card("warning", "The catches", [["Many scores", "Google's own tests"], ["Best scores", "need the highest thinking"]], "Now the catches. Many of these numbers are Google's own tests, and the best scores use the highest thinking level, which costs more.", "own", "more"),
    vs("Trust the chart", "Run your own 5 prompts", "So don't trust a chart. Take five prompts you really use, run them, and compare the answers and the cost.", "five", "compare"),

    CH(7, "Verdict", "Last chapter. Who should use it?", ["who"], "who"),
    b("verdict", dict(items=[dict(who="Student", when="Long PDFs and notes, on Auto"), dict(who="Developer", when="Coding agents and helpers"),
                             dict(who="Business", when="Sorting and summaries in bulk")]),
      "Students: long PDFs and notes, on Auto. Developers: coding agents and helpers. Businesses: sorting and summaries in bulk.", "Students", "bulk"),
    lst(["Free on Auto in Gemini", "Choose it in AI Studio", "$1.50 in, $7.50 out", "Test your own prompts"], "Recap: free on Auto, choose it in AI Studio, one fifty in and seven fifty out, and always test your own prompts.", "free", "test"),
    B("CTA", "cta", dict(title="Comment below", follow="Omilabs"), "Which job would you give it first? Tell me in the comments, and subscribe to Omilabs for AI tools explained simply.", ["comments", "subscribe"], "comments"),
    ],
    thumb=dict(a="Gemini Helium", b="", top="GOOGLE NEW", hook="FREE USERS GET IT", accent=GOO, colorA="#111111"),
)

if __name__ == "__main__":
    U.SHORTS, U.LONG = SHORTS, LONG
    sys.exit(1 if U.write(os.path.dirname(os.path.abspath(__file__))) else 0)
