# Update batch (23 Dec 2026, every-2-days Omilabs routine): one Short per usable AI update of 20-23 Dec 2026 not covered yet + long av23 (Claude Opus 5.6 and Sonnet 5.6).
# Rules v3/v4 + viral audit (4 Dec) + English only (9 Dec) + topic mix (12 Dec) + research->video rule (15 Dec).
# Facts ONLY from these official pages (read 23 Dec 2026):
#   Claude Opus 5.6 / Sonnet 5.6 (21 Dec): anthropic.com/news/claude-opus-5-6 + claude.com/changelog/claude-opus-5-6-and-sonnet-5-6.
#   Claude 3D Builds (21 Dec): claude.com/blog/claude-3d-builds + support.claude.com/en/articles/19151300.
#   Antigravity mobile (21 Dec): antigravity.google/blog/antigravity-mobile.
#   Voxtral 3.1 (21 Dec): docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family.
#   ElevenLabs (21 Dec): elevenlabs.io/docs/changelog (designed voices in songs; early end-of-turn events in realtime Speech to Text).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import specs_ud as U
from specs_ud import b, hook, vs, card, flow, lst, web, stat, EL, CLA, GOO
from specs_long import B, CH

MIS = "#FA520F"
SHORTS = {}
SHORTS["o6001k"] = ("CLAUDE OPUS 5.6", CLA, "Claude Opus 5.6 Finished a Job Opus 5.5 Couldn't", "Claude Opus 5.6", [
  hook("Old model gave up halfway?", "Claude Opus 5.6", "NEW", "3/5", "builds that worked", "AI gives up on long jobs? Opus 5.6 finished one the old model never did.", "gives", "finished"),
  card("star", "The test", [["Task", "a Linux desktop in a browser"], ["Time limit", "10 minutes"]], "Anthropic's test: build a working Linux desktop inside a browser, in ten minutes.", "Linux", "ten"),
  vs("Opus 5.5: never finished", "Opus 5.6: worked in 3 of 5 tries", "Opus 5.5 never finished. Opus 5.6 got it working in three of five tries.", "never", "three"),
  card("clock", "Long jobs", [["Works for", "hours, little steering"], ["Example", "trace an outage to its cause"]], "It can work for hours with little steering, like tracing an outage to its root cause.", "hours", "outage"),
  card("wallet", "Price", [["Same as", "Opus 5.5"], ["Plans", "paid plans + API"]], "It costs the same as Opus 5.5, on paid plans and the API.", "same", "paid"),
  card("code", "Model ID", [["API", "claude-opus-5-6"]], "Developers, the model ID is claude opus five six.", "Developers", "ID"),
  vs("Short chats", "Long, messy jobs", "So it shines on long, messy jobs. Which job would you hand it first?", "long", "first"),
])
SHORTS["s6001k"] = ("CLAUDE SONNET 5.6", CLA, "Claude's Free Plan Just Got a Smarter Model", "Claude", [
  hook("Using Claude for free?", "Claude Sonnet 5.6", "FREE", "94%", "planted errors found", "Using Claude for free? Your default model just got a lot smarter.", "free", "smarter"),
  card("check", "What changed", [["Free plan default", "Sonnet 5.6"], ["Since", "21 December 2026"]], "Sonnet 5.6 is now the default on the free plan.", "default", "free"),
  vs("Sonnet 5.5: found 65% of errors", "Sonnet 5.6: found 94%", "In a big audit, it found ninety four percent of planted errors. The old one, sixty five.", "ninety", "sixty"),
  card("edit", "Slide test", [["Edits asked", "1,048"], ["Sonnet 5.6", "all correct"]], "Asked for over a thousand slide edits, it got every one right.", "thousand", "every"),
  lst(["Fixing bugs", "Drafting reports", "Filling in forms"], "Use it for fixing bugs, drafting reports and filling in forms.", "bugs", "forms"),
  card("bolt", "Do nothing", [["Open", "claude.ai"], ["It's already", "selected"]], "You don't switch anything. Open Claude, and it's already selected.", "switch", "selected"),
  card("star", "Try this", [["Paste", "a long document"], ["Ask", "find every mistake"]], "Paste a long document and ask: find every mistake. What will you check first?", "mistake", "first"),
])
SHORTS["td001k"] = ("CLAUDE 3D BUILDS", CLA, "3D Printing Without CAD: Just Chat with Claude", "3D Printing", [
  hook("Can't use CAD software?", "Claude 3D Builds", "HOW TO", "0", "CAD skills needed", "Want to 3D print something, but can't use CAD? Just describe it to Claude.", "print", "describe"),
  card("chat", "Anthropic's example", [["Ask", "a low bookshelf, two shelves"], ["Size", "48 in wide, 28 in tall"]], "Example: design a low bookshelf with two shelves, forty eight inches wide.", "bookshelf", "forty"),
  flow(["Settings", "Capabilities", "Create and edit files: on"], "First, in Settings, Capabilities, turn on create and edit files.", "Settings", "files"),
  flow(["Change: circle a spot", "Parts: type exact size", "Try it: physics test"], "Then fix it: circle a spot, type exact sizes, or test it with physics.", "circle", "physics"),
  card("image", "Export", [["STL", "shape only"], ["3MF", "colors + print settings"], ["STEP", "other CAD apps"]], "Export STL, 3MF or STEP, or download the 3MF straight for your printer.", "STL", "printer"),
  card("users", "Who gets it", [["Beta", "Pro, Max, Ultra"], ["Cost", "uses more of your limit"]], "It's a beta on Pro, Max and Ultra, and each design uses more of your limit.", "beta", "limit"),
  card("warning", "Remember", [["Stress tests", "estimates only"]], "Its stress tests are estimates. So, what would you print first?", "estimates", "print"),
])
SHORTS["am001k"] = ("ANTIGRAVITY MOBILE", GOO, "Approve Your AI Coding Agent from Your Phone", "AI Coding Agent", [
  hook("Agent stuck while you're out?", "Antigravity app", "NEW", "1", "hand to approve", "Coding agent waiting, and you're away from your desk? Answer from your phone.", "waiting", "phone"),
  lst(["Android", "iPhone and iPad", "Tablets and foldables"], "Google's Antigravity is now an app on Android and iPhone.", "Android", "iPhone"),
  card("bolt", "Needs you", [["Top of the app", "agents waiting on you"], ["Alerts", "only when blocked or done"]], "Agents waiting on you show up first. It only pings when one is blocked or done.", "first", "pings"),
  flow(["Desktop or CLI", "Pair the app", "Approve with one tap"], "Pair it with the desktop app or the command line, then approve from anywhere.", "Pair", "approve"),
  card("globe", "No laptop at all?", [["Remote agents", "Google-managed environments"]], "No laptop? Start a task in a Google managed environment instead.", "laptop", "Google"),
  card("users", "Who can use it", [["Account", "personal Gmail works"], ["Not in", "EEA, UK, Switzerland"]], "A personal Gmail account works. It's not in Europe, the UK or Switzerland.", "Gmail", "Europe"),
  card("star", "Try it", [["First task", "something small"]], "Give it a small task first. What would you approve from your couch?", "small", "couch"),
])
SHORTS["vo001k"] = ("VOXTRAL 3.1", MIS, "Transcribe Audio: One Hour for 21 Cents", "Transcribe Audio", [
  hook("Transcripts costing too much?", "Mistral Voxtral 3.1", "NEW", "$0.0035", "per minute", "Paying too much for transcripts? This costs a third of a cent a minute.", "audio", "cent"),
  stat("$0.21", "For one hour of audio", "So one hour of audio is about twenty one cents.", "hour", "twenty"),
  lst(["Mini Transcribe", "Small Transcribe", "Realtime Transcribe", "Mini TTS"], "Mistral released four audio models: three for transcribing, one for speech.", "four", "speech"),
  web("console.mistral.ai", "AI Studio", "Try them in Mistral AI Studio, or by API. They're in public preview.", "Studio", "preview"),
  card("globe", "Languages", [["Transcribe", "54 languages"], ["Realtime", "46 languages"]], "Transcription covers fifty four languages, realtime covers forty six.", "fifty", "forty"),
  card("wave", "Text to speech", [["Price", "$13 per 1M characters"], ["Voice clone", "30-second clip"]], "The speech model costs thirteen dollars per million characters, and clones from thirty seconds.", "thirteen", "thirty"),
  card("warning", "Big files", [["API", "up to 2 GB"], ["AI Studio", "up to 1 GB"]], "Files can be up to two gigabytes. So, what will you transcribe first?", "two", "transcribe"),
])
SHORTS["sg001k"] = ("ELEVENLABS MUSIC", EL, "Make Your Own AI Voice Sing a Song", "AI Voice", [
  hook("Want a singer nobody else has?", "ElevenLabs Music", "NEW", "1", "voice, yours only", "Want a singer no one else has? Design one, then make it sing.", "singer", "sing"),
  flow(["Voice Design", "Describe the voice", "Save it"], "Step one: in Voice Design, describe the voice you want, and save it.", "Design", "save"),
  card("chat", "Example description", [["Try", "warm, husky female voice, slow and soulful"]], "For example: a warm, husky voice, slow and soulful.", "warm", "soulful"),
  flow(["Music", "Pick your designed voice", "Generate the song"], "Step two: open Music, pick that voice, and generate your song.", "Music", "generate"),
  card("globe", "Bonus", [["Song with lyrics", "translate it"], ["Then", "re-sing it"]], "Bonus: a song with lyrics can be translated, and sung again.", "translated", "again"),
  card("bolt", "Also in Flows", [["Use", "the Flows music node"]], "It also works in the music node inside Flows.", "Flows", "node"),
  card("users", "Who gets it", [["Plans", "paid plans"], ["Since", "21 December 2026"]], "It's on paid plans. So what would your singer sound like?", "paid", "singer"),
])
SHORTS["et001k"] = ("ELEVENLABS STT", EL, "Make Your Voice Agent Reply Faster", "Voice Agent", [
  hook("Voice agent slow to reply?", "ElevenLabs Speech to Text", "FIX", "0.3", "lowest early threshold", "Your voice agent waits too long before it answers? Get an early signal.", "waits", "early"),
  vs("Wait for the final transcript", "Start thinking on an early hint", "Normally your agent waits for the final transcript. Now it can start early.", "final", "early"),
  card("code", "Turn it on", [["commit_strategy", "turn_prediction"], ["eager_end_of_turn_threshold", "0.3 to 0.95"]], "Use turn prediction, and set the eager end of turn threshold.", "prediction", "eager"),
  flow(["eager_end_of_turn", "turn_resumed", "committed_transcript"], "You get eager end of turn first. If the caller keeps talking, turn resumed.", "eager", "resumed"),
  card("bolt", "What to do", [["On eager", "start preparing a reply"], ["On resumed", "drop it"]], "So start preparing on eager, and drop it if the turn resumes.", "preparing", "drop"),
  card("warning", "Defaults", [["Eager events", "off by default"], ["end_of_turn_threshold", "0.9"]], "Eager events are off by default. The normal threshold is zero point nine.", "off", "nine"),
  card("check", "Where", [["Realtime", "Speech to Text API"], ["Since", "21 December 2026"]], "It's in realtime Speech to Text. So how fast does your agent reply?", "realtime", "fast"),
])

LONG = {}
LONG["av23"] = dict(
    series="CLAUDE 5.6", music="KLING 4.0", search_kw="Claude Opus 5.6", lang="en",
    title="Claude Opus 5.6 and Sonnet 5.6: What Changed",
    beats=[
    hook("Is the new Claude worth it?", "Claude Opus 5.6", "NEW", "65", "on the AA Intelligence Index", "Anthropic just released Claude Opus 5.6 and Sonnet 5.6. Here's what they finished that the old models couldn't.", "released", "finished"),
    card("star", "The result first", [["Task", "solve a jigsaw by mouse and keyboard"], ["Opus 5.6", "5 of 5 runs"], ["Opus 5.5", "0 of 5"]], "The result first. Anthropic asked the models to solve a jigsaw puzzle with a mouse and keyboard. Opus 5.6 finished all five runs. Opus 5.5 finished none.", "five", "none"),
    lst(["Opus 5.6: long, hard jobs", "Sonnet 5.6: free plan default", "Same prices as 5.5"], "The short version: Opus 5.6 is for long, hard jobs. Sonnet 5.6 is now the free default. And prices did not go up.", "long", "free"),
    lst(["What's new", "Opus 5.6 tests", "Sonnet 5.6 tests", "Prices and plans", "Limits", "Which to use"], "In this video: what's new, the tests, prices and plans, the limits, and which one to pick.", "tests", "pick"),

    CH(1, "What's new", "Chapter one. What's new?", ["new"], "new"),
    card("check", "Released", [["Date", "21 December 2026"], ["Models", "Opus 5.6, Sonnet 5.6"]], "Both models came out on December twenty first, and both are generally available.", "twenty", "available"),
    card("star", "Opus 5.6 got better at", [["Vision", "dense charts, documents"], ["Building", "3D models, front-end web"]], "Anthropic says Opus 5.6 got better at vision, dense charts and documents, front end web work, and 3D models.", "vision", "3D"),
    card("bolt", "Thinking", [["Now", "always on"], ["Effort", "Low, Medium, High, Max"]], "Thinking is now always on. You control how hard it works with effort levels, from Low to Max.", "always", "effort"),
    card("image", "Shipped alongside", [["Claude 3D Builds", "design objects to 3D print"], ["Plans", "beta on Pro, Max, Ultra"]], "Alongside them came Claude 3D Builds, where you design an object in chat and export it for a 3D printer.", "3D", "printer"),

    CH(2, "Opus 5.6 tests", "Chapter two. What can Opus 5.6 do?", ["Opus"], "Opus"),
    card("globe", "Test 1: Linux desktop", [["Build", "a desktop in a browser"], ["Limit", "10 minutes"], ["Opus 5.6", "worked 3 of 5 times"]], "Test one. Build a working Linux desktop inside a browser in ten minutes. Opus 5.6 did it three times out of five. Opus 5.5 never finished.", "three", "never"),
    card("bolt", "Test 2: circuit board", [["Task", "a board that is also a motor"], ["Opus 5.6", "passed 3 of 5"], ["Opus 5.5", "never passed"]], "Test two. Design a circuit board that doubles as a motor. Opus 5.6 passed every check three times out of five. Opus 5.5 never passed.", "motor", "passed"),
    card("clock", "Works for hours", [["Example", "audit a large codebase"], ["Or", "trace an outage to its cause"]], "Anthropic says it can work for hours with little steering, like auditing a large codebase, or tracing an outage to its root cause.", "hours", "outage"),
    card("star", "Benchmarks (Anthropic's table)", [["AA Intelligence Index", "65 vs 61 (GPT-6.3 Astra)"], ["Terminal-Bench 4.1", "73.0% vs 67.3%"]], "On Anthropic's own table, Opus 5.6 scores sixty five on the Artificial Analysis Intelligence Index, against sixty one for GPT six point three Astra.", "sixty", "Astra"),
    card("warning", "Not first everywhere", [["AutomationBench 1.5", "Opus 5.6: 63%"], ["Gemini 4 Neon", "71%"]], "But it is not first everywhere. On AutomationBench, Gemini 4 Neon scores seventy one, ahead of Opus at sixty three.", "not", "Gemini"),

    CH(3, "Sonnet 5.6 tests", "Chapter three. Sonnet 5.6, the free one.", ["free"], "free"),
    card("check", "Free plan default", [["On claude.ai", "Sonnet 5.6"], ["You do", "nothing, it's selected"]], "Sonnet 5.6 is the new default model on the free plan. You don't change anything. It's already selected.", "default", "selected"),
    vs("Sonnet 5.5: 65% of errors found", "Sonnet 5.6: 94% found", "In a 540 page audit with planted errors, Sonnet 5.6 found ninety four percent. Sonnet 5.5 found sixty five.", "ninety", "sixty"),
    card("edit", "Slide edits", [["Edits asked", "1,048"], ["Sonnet 5.6", "all correct"], ["Sonnet 5.5", "missed 44"]], "Asked for one thousand and forty eight slide edits, Sonnet 5.6 got all of them right. The old one missed forty four.", "all", "missed"),
    lst(["Fixing bugs", "Drafting reports", "Filling in forms"], "Anthropic built it for everyday work: fixing bugs, drafting reports, and filling in forms.", "everyday", "forms"),
    card("chat", "Try this prompt", [["Paste", "a long contract or report"], ["Ask", "list every mistake with page numbers"]], "Try this on the free plan. Paste a long report and ask: list every mistake, with page numbers.", "mistake", "page"),

    CH(4, "Prices and plans", "Chapter four. Prices and plans.", ["prices"], "prices"),
    card("wallet", "API price per 1M tokens", [["Opus 5.6", "$4 in, $20 out"], ["Sonnet 5.6", "$2 in, $10 out"]], "On the API, Opus 5.6 costs four dollars per million input tokens and twenty per million output. Sonnet is half that.", "four", "half"),
    card("wallet", "In rupees, roughly", [["Opus 5.6", "about ₹340 in, ₹1,700 out"], ["Sonnet 5.6", "about ₹170 in, ₹850 out"]], "In rupees, that's roughly three hundred forty and one thousand seven hundred for Opus, before tax.", "rupees", "tax"),
    card("check", "Same as before", [["Prices", "same as the 5.5 models"]], "Those are the same prices as the 5.5 models. So you get more for the same money.", "same", "money"),
    lst(["Free: Sonnet 5.6", "Paid: both, in apps and Claude Code", "API, AWS, Google Cloud, Foundry"], "Free gets Sonnet. Paid plans get both, in the apps and Claude Code. Developers get them on the API, AWS, Google Cloud and Microsoft Foundry.", "Free", "Developers"),
    card("code", "Model IDs", [["Opus", "claude-opus-5-6"], ["Sonnet", "claude-sonnet-5-6"]], "The model IDs are claude opus five six, and claude sonnet five six.", "IDs", "sonnet"),
    card("warning", "Enterprise", [["Default", "off"], ["Turn on", "Organization settings > Models"]], "On Enterprise they are off by default. An owner turns them on in Organization settings, Models.", "off", "owner"),

    CH(5, "Limits", "Chapter five. The limits.", ["limits"], "limits"),
    card("warning", "Some topics are redirected", [["Topics", "biology, cyber, cryptography"], ["Plus", "LLM pretraining research"]], "Some requests get redirected to an older model: parts of biology, cybersecurity, cryptography, and LLM pretraining research.", "redirected", "older"),
    card("check", "How often", [["Affected", "under 0.5% of sessions"], ["Everyday coding", "works as usual"]], "Anthropic says that affects under half a percent of sessions. Everyday coding works as usual.", "half", "usual"),
    card("code", "For developers", [["Structured outputs", "no schema guarantee"], ["Thinking summaries", "no longer stream"]], "Developers, check two changes: structured outputs no longer guarantee a schema match, and thinking summaries no longer stream.", "structured", "stream"),
    card("bolt", "Save money", [["Sonnet 5.6 on Low effort", "cheaper"], ["Still", "beats Sonnet 5.5"]], "A money tip: Sonnet 5.6 on Low effort costs less, and Anthropic says it still beats Sonnet 5.5.", "Low", "beats"),

    CH(6, "Which to use", "Last chapter. Which one should you use?", ["which"], "which"),
    b("verdict", dict(items=[dict(who="Student", when="Sonnet 5.6, free"), dict(who="Creator", when="Sonnet 5.6, Opus for big builds"),
                             dict(who="Business", when="Opus 5.6 for long jobs, Sonnet for volume")]),
      "Students: Sonnet, it's free. Creators: Sonnet daily, Opus for big builds. Businesses: Opus for long jobs, Sonnet for volume.", "Students", "Businesses"),
    vs("Opus for every small question", "Sonnet daily, Opus for hard jobs", "Don't use Opus for every small question. Use Sonnet daily, and switch to Opus when a job is long and hard.", "small", "hard"),
    lst(["Free: try Sonnet 5.6 today", "Paid: give Opus 5.6 a long job", "Developers: check the API changes"], "Recap: on free, try Sonnet today. On paid, give Opus a long job. Developers, check the API changes first.", "free", "Developers"),
    B("CTA", "cta", dict(title="Comment below", follow="Omilabs"), "Which job will you give Claude first? Tell me in the comments, and subscribe to Omilabs for AI tools explained simply.", ["comments", "subscribe"], "comments"),
    ],
    thumb=dict(a="Claude", b="", top="NEW", hook="FINALLY FINISHED IT", accent=CLA, colorA="#111111"),
)

if __name__ == "__main__":
    U.SHORTS, U.LONG = SHORTS, LONG
    sys.exit(1 if U.write(os.path.dirname(os.path.abspath(__file__))) else 0)
