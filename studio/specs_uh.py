# Update batch (25 Dec 2026, every-2-days Omilabs routine): one Short per usable AI update of 22-25 Dec 2026 not covered yet,
# 2 evergreen ElevenAgents how-to fill Shorts, + long av24 (Kimi K3.2 Flash).
# Rules v3/v4 + viral audit (4 Dec) + English only (9 Dec) + topic mix (12 Dec) + research->video rule (15 Dec).
# Facts ONLY from these official pages (read 25 Dec 2026):
#   ChatGPT/Codex sound generation (24 Dec): community.openai.com/t/sound-generation-in-chatgpt-and-codex/1447015 (OpenAI announcement).
#   Kimi K3.2 Flash (22 Dec): kimi.com/blog/kimi-k3-2-flash.
#   Claude projects messaging (22 Dec, beta): claude.com/changelog/projects-can-message-each-other + code.claude.com/docs/en/claude-projects.
#   Evergreen: ElevenLabs docs, eleven-agents/customization/voice/pronunciation-dictionary and .../voice/speed-control.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import specs_ud as U
from specs_ud import b, hook, vs, card, flow, lst, web, stat, EL, OAI, CLA
from specs_long import B, CH

KIMI = "#2F8CFF"
SHORTS = {}
SHORTS["sn001m"] = ("CHATGPT SOUND", OAI, "Make Sound Effects for Your Video in ChatGPT", "Sound Effects", [
  hook("Video too quiet?", "ChatGPT Sound", "NEW", "4", "kinds of audio", "Silent video? ChatGPT can now make the sound effects for it.", "Silent", "sound"),
  lst(["Sound effects", "Ambience", "Instrumental music", "Speech"], "It makes sound effects, ambience, instrumental music and speech, in stereo.", "effects", "stereo"),
  flow(["ChatGPT desktop", "Plugins > Installed", "Sound: on"], "In the desktop app, open Plugins, Installed, and switch on Sound.", "Plugins", "Sound"),
  card("chat", "Then just ask", [["Example", "rain on a window, soft thunder"], ["Layer", "add footsteps on top"]], "Then ask for a sound, and layer more on top of it.", "ask", "layer"),
  card("bolt", "Best with", [["GPT-6.3 Astra", "sees and hears the scene"], ["Syncs", "sounds to visual cues"]], "With GPT 6.3 Astra, it can sync sounds to what happens on screen.", "Astra", "sync"),
  card("code", "Codex too", [["CLI", "/plugins > Sound"]], "In Codex, type slash plugins, pick Sound, and press space.", "Codex", "space"),
  card("users", "Who gets it", [["Plans", "all paid ChatGPT plans"], ["Where", "desktop and web"]], "It's on all paid plans, desktop and web. What sound would you make first?", "paid", "first"),
])
SHORTS["kf001m"] = ("KIMI K3.2 FLASH", KIMI, "1M Tokens of Context for 30 Cents: Kimi Flash", "Kimi", [
  hook("Long files too costly for AI?", "Kimi K3.2 Flash", "NEW", "$0.30", "per 1M input tokens", "Long files too expensive to send to AI? This model reads a million tokens, cheap.", "expensive", "million"),
  card("star", "What it is", [["Model", "Kimi K3.2 Flash"], ["Context", "1M tokens"]], "Kimi K3.2 Flash is Moonshot's first Flash model, with a one million token window.", "first", "million"),
  card("image", "It also reads", [["Input", "images and videos"]], "It also takes images and videos as input.", "images", "videos"),
  web("kimi.com", "Kimi K3.2 Flash", "Try it on kimi dot com, the Kimi app, or Kimi Work on your desktop.", "kimi", "desktop"),
  card("code", "In Kimi Code", [["Type", "/model"], ["Pick", "Kimi K3.2 Flash"]], "In Kimi Code, type slash model and pick it.", "slash", "pick"),
  card("wallet", "API price, per 1M tokens", [["Input", "$0.30"], ["Output", "$1.20"]], "API: thirty cents per million input tokens. The API is coming soon.", "thirty", "soon"),
  card("warning", "Tip", [["Effort", "use Low or High"], ["Max", "overthinks"]], "Tip: use Low or High effort. Max can overthink. What would you feed it first?", "Low", "first"),
])
SHORTS["cp001m"] = ("CLAUDE PROJECTS", CLA, "Let One Claude Project Ask Another for Help", "Claude Project", [
  hook("Copy-pasting between AI chats?", "Claude Projects", "BETA", "1", "sentence to hand over work", "Still copy pasting between your Claude projects? Now they can message each other.", "copy", "message"),
  card("chat", "Just say it", [["Type", "Ask my Docs site project which pages mention the old endpoint"]], "In one project, type: ask my Docs site project which pages mention the old endpoint.", "Docs", "endpoint"),
  card("check", "First time", [["Allow once", "sends this message"], ["Always allow", "lets them talk"], ["Deny", "nothing sent"]], "The first time, Claude shows the message and asks: allow once, always allow, or deny.", "allow", "deny"),
  vs("Copy the answer back yourself", "The reply comes back to your chat", "If the other project replies, the answer lands right back in your chat.", "replies", "back"),
  lst(["Pass on a decision", "Ask a question", "Hand over work"], "Use it to pass on a decision, ask a question, or hand over work.", "decision", "work"),
  card("bolt", "Turn it off", [["Project settings", "General"], ["Switch off", "messaging between projects"]], "To stop it, open Project settings, General, and switch messaging off.", "settings", "off"),
  card("users", "Who gets it", [["Plans", "Pro, Max, Ultra"], ["Status", "beta"]], "It's a beta on Pro, Max and Ultra. Which two projects would you connect?", "beta", "connect"),
])
SHORTS["pd001m"] = ("AI VOICE AGENTS", EL, "Voice Agent Says Your Brand Name Wrong? Fix It", "Voice Agent", [
  hook("Agent mispronounces your brand?", "ElevenLabs Agents", "FIX", "1", "dictionary file", "Your voice agent keeps saying your brand name wrong? Give it a dictionary.", "wrong", "dictionary"),
  vs("Agent guesses every name", "Agent reads your dictionary", "Without one, the agent guesses. With one, it says names your way.", "guesses", "way"),
  flow(["Open your agent", "Voice Settings", "Add pronunciation dictionary"], "Open your agent, go to Voice Settings, and add a pronunciation dictionary. Save.", "Voice", "Save"),
  card("code", "The file", [["Format", ".pls (XML)"], ["Alias", "UN = United Nations"]], "It's a P L S file. The easy way is an alias, like U N becomes United Nations.", "alias", "United"),
  card("edit", "Exact sounds", [["IPA", "precise"], ["CMU", "T AH M EY T OW"]], "For exact sounds, use IPA or CMU spelling. Claude or ChatGPT can write it for you.", "IPA", "write"),
  card("warning", "Model check", [["Phonemes work on", "v4, v3, Flash v2"], ["Other models", "use alias"]], "Phoneme tags work on v4, v3 and Flash v2. On other models, use alias.", "v4", "alias"),
  card("check", "Then test", [["Call it", "say the name"]], "Then call your agent and test. Which word does yours get wrong?", "test", "wrong"),
])
SHORTS["sp001m"] = ("AI VOICE AGENTS", EL, "Voice Agent Talks Too Fast? Change One Number", "Voice Agent", [
  hook("Agent talks too fast?", "ElevenLabs Agents", "FIX", "0.7", "slowest speed", "Callers say your voice agent talks too fast? Change one number.", "fast", "number"),
  stat("1.0", "Default speed", "Every agent starts at speed one point zero.", "one", "zero"),
  vs("0.7: slowest", "1.2: fastest", "You can go down to zero point seven, or up to one point two.", "seven", "two"),
  flow(["Open your agent", "Voice tab", "Move the speed slider", "Save"], "Open your agent, go to the Voice tab, move the speed control, and save.", "Voice", "save"),
  lst(["Slower: older callers", "Slower: teaching", "Faster: quick updates"], "Go slower for teaching or older callers, faster for quick updates.", "slower", "faster"),
  card("code", "Developers", [["Setting", "conversation_config.tts.speed"], ["Example", "1.1"]], "Developers: set tts speed in the agent config, for example one point one.", "speed", "one"),
  card("check", "Then test", [["Call it", "listen to a full answer"]], "Then call it and listen. What speed sounds right for your callers?", "listen", "right"),
])

LONG = {}
LONG["av24"] = dict(
    series="KIMI K3.2 FLASH", music="KLING 4.0", search_kw="Kimi K3.2 Flash", lang="en",
    title="Kimi K3.2 Flash: 1M Context for 30 Cents",
    beats=[
    hook("Need AI that reads huge files cheaply?", "Kimi K3.2 Flash", "NEW", "1M", "tokens of context", "Kimi K3.2 Flash reads a million tokens, images and video, and its API costs thirty cents per million input tokens.", "million", "thirty"),
    card("star", "The result first", [["Context", "1M tokens"], ["Input", "text, images, video"], ["API input", "$0.30 per 1M tokens"]], "The result first. One million tokens of context, image and video input, and a very low price per token.", "million", "price"),
    lst(["Fast and cheap", "Good at coding and agents", "K3.1 Pro still stronger on hard tasks"], "The short version: it is fast and cheap, good at coding and agent work, but Kimi K3.1 Pro is still stronger on the hardest tasks.", "cheap", "hardest"),
    lst(["What it is", "Where to try it", "Price", "Best uses", "Limits", "Who should use it"], "In this video: what it is, where to try it, the price, best uses, the limits, and who should use it.", "try", "limits"),

    CH(1, "What it is", "Chapter one. What is Kimi K3.2 Flash?", ["What"], "What"),
    card("check", "Moonshot's first Flash", [["Model", "Kimi K3.2 Flash"], ["Released", "22 December 2026"]], "Kimi K3.2 Flash is Moonshot AI's first Flash model, built for everyday work. It came out on December twenty second.", "first", "everyday"),
    card("bolt", "Built for", [["Speed", "latency-sensitive apps"], ["Volume", "high-volume work"]], "Moonshot built it for speed and cost: apps where every second counts, and jobs where you send thousands of requests.", "speed", "thousands"),
    card("image", "Reads more than text", [["Context window", "1M tokens"], ["Native input", "images and videos"]], "It has a one million token context window, and native support for image and video input.", "million", "video"),
    card("star", "Moonshot's own chart compares it with", [["Open", "DeepSeek V4.1 Flash, MiniMax M4"], ["Closed", "GPT 6.2 Sol, Claude Opus 5.5"]], "On Moonshot's own chart, it is compared with DeepSeek, MiniMax, GPT six point two Sol and Claude Opus five point five, across coding, agents and reasoning.", "chart", "reasoning"),

    card("bolt", "Strong at", [["Coding", "yes"], ["Reasoning", "yes"], ["Agent tasks", "yes"]], "Moonshot says it is strong at coding, reasoning and agent tasks, for its size and price.", "coding", "price"),
    card("globe", "Runs on new chips", [["Huawei", "Ascend 950DT"], ["T-Head", "Zhenwu M890"]], "It is also optimized for two new chips: Huawei's Ascend 950DT, and T-Head's Zhenwu M890.", "chips", "Zhenwu"),

    card("users", "Who it is for", [["Developers", "cheap agent steps"], ["Everyone", "long files in the app"]], "So who is it for? Developers who need cheap agent steps, and anyone who wants to drop a long file into a chat.", "Developers", "file"),

    CH(2, "Where to try it", "Chapter two. Where can you try it?", ["try"], "try"),
    web("kimi.com", "Kimi K3.2 Flash", "The easiest way: open kimi dot com in your browser and pick Kimi K3.2 Flash.", "kimi", "pick"),
    lst(["Kimi app: iOS, Android, HarmonyOS", "Kimi Work: Windows and macOS", "Kimi Code"], "It is also in the Kimi app on iPhone and Android, the Kimi Work desktop app, and Kimi Code.", "app", "Code"),
    card("code", "In Kimi Code", [["Type", "/model"], ["Pick", "Kimi K3.2 Flash"]], "In Kimi Code, type slash model, and select Kimi K3.2 Flash.", "slash", "select"),
    card("clock", "Don't see it yet?", [["Rollout", "up to 12 hours"]], "Don't see it yet? Moonshot says the rollout can take up to twelve hours to reach everyone.", "twelve", "everyone"),

    CH(3, "Price", "Chapter three. What does it cost?", ["cost"], "cost"),
    card("wallet", "API price per 1M tokens", [["Input", "$0.30"], ["Output", "$1.20"]], "On the Kimi API, it costs thirty cents per million input tokens, and one dollar twenty per million output tokens.", "thirty", "twenty"),
    card("wallet", "In rupees, roughly", [["Input", "about ₹26 per 1M"], ["Output", "about ₹102 per 1M"]], "In rupees, that is roughly twenty six rupees per million input tokens, and about one hundred and two for output, before tax.", "rupees", "tax"),
    card("check", "Cached input", [["Cached input", "$0.006 per 1M"], ["Reuse", "the same long prompt"]], "If you reuse the same long prompt, cached input costs just zero point six cents per million tokens.", "cached", "reuse"),
    card("warning", "API timing", [["Status", "coming soon on the Kimi API Platform"]], "One catch: the API is coming soon. Right now you use it in the Kimi apps.", "soon", "apps"),

    card("wallet", "Cache writes", [["5-minute cache", "$0.30 per 1M"], ["1-hour cache", "$0.60 per 1M"]], "Writing to the cache costs thirty cents per million for five minutes, or sixty cents for one hour.", "five", "hour"),
    vs("Pay full price for the same prompt", "Cache it, pay a tiny part", "So for long prompts you send again and again, caching saves a lot.", "again", "saves"),

    CH(4, "Best uses", "Chapter four. What should you use it for?", ["uses"], "uses"),
    lst(["High-volume jobs", "Fast apps", "Browser use", "Subagents for K3.1 Pro"], "Moonshot lists four uses: high volume work, fast apps, browser use, and subagents working under K3.1 Pro.", "four", "subagents"),
    vs("Pro model on every small step", "Pro plans, Flash does the steps", "That last one is smart. Let the Pro model plan, and let Flash do the many small steps for less money.", "plan", "steps"),
    card("chat", "Try this", [["Upload", "a long PDF or a screen recording"], ["Ask", "summarize it with timestamps"]], "Try this: upload a long PDF or a screen recording, and ask it to summarize the key points.", "upload", "summarize"),

    card("chat", "Try this too", [["Upload", "screenshots of a bug"], ["Ask", "find the cause, then the fix"]], "Or upload screenshots of a bug, and ask it to find the cause first, then the fix.", "screenshots", "fix"),
    card("bolt", "Prompt tip", [["Say", "answer in 5 bullet points"]], "And since it can over explain, ask for short answers, like: answer in five bullet points.", "short", "five"),

    CH(5, "Limits", "Chapter five. The limits.", ["limits"], "limits"),
    card("warning", "Moonshot's own list", [["1", "it over-explains"], ["2", "overthinks at Max effort"]], "Moonshot lists its own limits. It can over explain, and it overthinks at Max effort.", "explain", "Max"),
    card("check", "Fix", [["Everyday use", "Low or High effort"]], "The fix: for everyday use, pick Low or High effort.", "Low", "High"),
    card("code", "Coding agents", [["Problem", "may open files outside the task"], ["Fix", "set limits in the prompt or AGENTS.md"]], "In coding, it may open files outside the task. Set clear boundaries in your prompt, or in an AGENTS dot md file.", "files", "boundaries"),
    card("globe", "Open weights", [["Status", "coming shortly"]], "Moonshot says the open weights will come shortly, but they are not out yet.", "weights", "yet"),

    card("warning", "Check the facts", [["Benchmarks", "Moonshot's own chart"], ["Test", "on your own task first"]], "One more thing. The comparison chart is Moonshot's own, so test it on your own task before you switch anything important.", "own", "test"),

    CH(6, "Who should use it", "Last chapter. Who should use it?", ["who"], "who"),
    b("verdict", dict(items=[dict(who="Student", when="free in the Kimi app, long notes"), dict(who="Creator", when="summaries of long videos and docs"),
                             dict(who="Business", when="high-volume jobs once the API is live")]),
      "Students: try it in the Kimi app for long notes. Creators: summaries of long videos and docs. Businesses: high volume jobs, once the API is live.", "Students", "Businesses"),
    vs("Flash for the hardest problems", "Flash for fast, everyday work", "Don't use Flash for your hardest problems. Use it for fast, everyday work, and switch to K3.1 Pro when a job gets hard.", "hardest", "Pro"),
    card("check", "Quick plan", [["Today", "try it free in the app"], ["Later", "move volume jobs to the API"]], "A simple plan: try it today in the app, and move your high volume jobs to the API when it opens.", "today", "opens"),
    lst(["Try it on kimi.com", "Use Low or High effort", "Watch for the API launch"], "Recap: try it on kimi dot com, use Low or High effort, and watch for the API launch.", "kimi", "API"),
    B("CTA", "cta", dict(title="Comment below", follow="Omilabs"), "What would you feed a million token model first? Tell me in the comments, and subscribe to Omilabs for AI tools explained simply.", ["comments", "subscribe"], "comments"),
    ],
    thumb=dict(a="Kimi Flash", b="", top="NEW", hook="HUGE FILES, TINY PRICE", accent=KIMI, colorA="#111111"),
)

if __name__ == "__main__":
    U.SHORTS, U.LONG = SHORTS, LONG
    sys.exit(1 if U.write(os.path.dirname(os.path.abspath(__file__))) else 0)
