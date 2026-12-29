# Update batch (29 Dec 2026, every-2-days Omilabs routine): ids ending in q.
# Update Short dv001q (ElevenLabs default voices expire 31 Dec 2026) + long av26 on the same topic,
# news Short cg002q (cg001q first render not used) (Google DeepMind cryptanalysis safeguards for Gemini, 27 Dec, style "news"),
# evergreen ElevenAgents fill: tr001q (transfer to a human), vm001q (voicemail detection).
# Rules v3/v4 + viral audit (4 Dec) + English only (9 Dec) + topic mix (12 Dec) + research->video (15 Dec) + news rule (27 Dec).
# Facts ONLY from these official pages (read 29 Dec 2026):
#   elevenlabs.io/docs/help-center/product/voices/my-voices/what-are-default-voices (expiry 31 Dec 2026, replacement table, Infinity voices)
#   elevenlabs.io/docs/help-center/product/voices/my-voices/how-do-i-access-eleven-labs-default-voices (Type: Default filter, Copy voice ID, List voices API)
#     NOTE: this second page says "Default voices that are not re-routed can stop working at any time in 2027": we only quote the 31 Dec date
#     as "ElevenLabs' help page says", and never claim what happens to API calls after it.
#   deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/ (27 Dec 2026)
#   elevenlabs.io/docs/eleven-agents/customization/tools/system-tools/transfer-to-number and .../voicemail-detection
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import specs_ud as U
from specs_ud import b, hook, vs, card, flow, lst, stat, EL
from specs_long import B, CH

def N(v, d, say, *hl): return b(v, d, say, *hl)

SHORTS = {}
SHORTS["dv001q"] = ("ELEVENLABS VOICES", EL, "Your ElevenLabs Voice Ends Dec 31: Swap It", "ElevenLabs Voice", [
  hook("Your AI voice ends Dec 31?", "ElevenLabs", "DEADLINE", "31", "December 2026", "Sarah, George or Brian? ElevenLabs says default voices expire December thirty first.", "Sarah", "expire"),
  card("users", "Who is affected", [["Default voices", "accounts created before March 2026"]], "Default voices are only on accounts created before March twenty twenty six.", "before", "March"),
  card("search", "Find yours", [["My Voices", "filter Type: Default"], ["Menu", "More actions, Copy voice ID"]], "In My Voices, filter type default, and copy each voice ID you use.", "default", "ID"),
  lst(["Sarah: Talia", "George: Eldrin", "Brian: Sawyer", "Liam: Lawrence"], "Then swap. Sarah becomes Talia, George becomes Eldrin, Brian becomes Sawyer.", "Talia", "Sawyer"),
  card("check", "Replacements", [["Type", "Infinity voices"], ["Notice period", "infinite"]], "The new ones are Infinity voices, with an infinite notice period.", "Infinity", "infinite"),
  card("warning", "Test first", [["ElevenLabs says", "not a strict 1-to-1 match"]], "Tone can differ, so test before the thirty first. Which voice are you using?", "test", "using"),
])

SHORTS["cg002q"] = ("GEMINI SAFEGUARDS", "#4285F4", "Google Blocks Gemini from Breaking Encryption", "Gemini", [
  N("hook", dict(problem="AI could break encryption?", pill="TRUE STORY", scene="solo", stat="7", sub="other labs pledged", brand="Google DeepMind"),
    "Google just stopped its newest Gemini models from helping anyone break encryption.", "stopped", "encryption"),
  N("headline", dict(outlet="Google DeepMind", date="27 Dec 2026", text="Dedicated cryptanalysis safeguards for Gemini", hl=["cryptanalysis", "safeguards"], badge="OFFICIAL BLOG"),
    "This is from Google DeepMind's own blog, December twenty seventh.", "DeepMind's", "blog"),
  N("solo", dict(prop="laptop", text="Carbon + Neon", badge="NEWEST MODELS"),
    "The safeguards are rolling out on its latest models, Gemini Carbon and Neon.", "Carbon", "Neon"),
  N("alert", dict(text="THE RISK", sub="AI is speeding up code-breaking"),
    "Why? Google says AI is rapidly speeding up the risk of breaking widely used cryptography.", "speeding", "cryptography"),
  N("terminal", dict(lines=[["break widely used crypto", "blocked"], ["weaken hardness assumptions", "blocked"]], badge="NOW REFUSED"),
    "So Gemini now refuses to break those schemes, or weaken the math they rely on.", "refuses", "math"),
  N("terminal", dict(lines=[["move code to post-quantum", "allowed"], ["security reviews", "allowed"], ["learn cryptography", "allowed"]], badge="STILL ALLOWED"),
    "Defenders can still move code to post quantum encryption, run security reviews, and study.", "post", "study"),
  N("headline", dict(outlet="Google DeepMind", date="27 Dec 2026", text="Guardrails can occasionally result in unnecessary refusals", hl=["unnecessary", "refusals"], badge="GOOGLE ADMITS"),
    "Google admits it may sometimes refuse things it shouldn't. Should every AI lab do this?", "refuse", "lab"),
])

SHORTS["tr001q"] = ("AI VOICE AGENTS", EL, "Let Your AI Agent Hand the Call to a Human", "AI Agent", [
  hook("Caller wants a real human?", "ElevenLabs Agents", "FIX", "3", "phone providers", "Caller keeps asking for a real person? Let your voice agent transfer the call.", "person", "transfer"),
  flow(["Agent tab", "Add tool", "Transfer to Human"], "In the Agent tab, add the transfer to number system tool, and choose Transfer to Human.", "Agent", "Human"),
  card("edit", "Add a rule", [["Condition", "User explicitly asks for a human"], ["Number", "+12125551234"]], "Click Add Rule. Write the condition in plain words, and the phone number to call.", "condition", "number"),
  vs("Cold: no summary", "Warm: human gets a summary", "Pick cold, with no summary, or warm, where your team hears a summary first.", "cold", "summary"),
  card("check", "Works with", [["Phone", "Twilio, Exotel, SIP trunk"], ["Not in", "the chat widget"]], "It works on Twilio, Exotel and SIP trunk calls. When should your agent hand over?", "Twilio", "over"),
])

SHORTS["vm001q"] = ("AI VOICE AGENTS", EL, "AI Calls Hit Voicemail? Leave a Message", "AI Calls", [
  hook("AI agent talking to voicemail?", "ElevenLabs Agents", "FIX", "1", "message, then hang up", "Your AI agent keeps talking to voicemail greetings? Turn on voicemail detection.", "voicemail", "detection"),
  card("bolt", "What it does", [["Detects", "an automated greeting"], ["Then", "leaves a message, ends the call"]], "The agent spots the automated greeting, can leave a message, and then ends the call.", "spots", "ends"),
  card("edit", "Voicemail Message", [["Text", "Sorry I missed you, {{user_name}}. I will call back later."]], "Write the voicemail message. Variables like user name work too.", "message", "name"),
  card("star", "After voicemail", [["Run a tool", "send a WhatsApp or SMS"], ["Or", "log the missed call in your CRM"]], "Then pick an after voicemail tool, like a WhatsApp text, or a note in your CRM.", "WhatsApp", "CRM"),
  card("chart", "See it later", [["Logged in", "conversation history + batch call results"]], "Every voicemail shows in your call history. What would your message say?", "history", "say"),
])

LONG = {}
LONG["av26b"] = dict(   # av26 script said "days away"; the long goes out mid-Jan (next el* slot), so date-neutral wording
    series="ELEVENLABS VOICES", music="KLING 4.0", search_kw="ElevenLabs Default Voices", lang="en",
    title="ElevenLabs Default Voices Expire: How to Switch",
    beats=[
    hook("Your ElevenLabs voice is ending?", "ElevenLabs", "END DATE", "19", "default voices", "ElevenLabs set an end date for default voices like Sarah, George and Brian: December thirty first. Here is how to switch.", "end", "switch"),
    card("star", "The result first", [["Sarah", "becomes Talia"], ["George", "becomes Eldrin"], ["Brian", "becomes Sawyer"]], "Here is the result first. Each old default voice has a named replacement. Sarah becomes Talia. George becomes Eldrin. Brian becomes Sawyer.", "replacement", "Sawyer"),
    card("check", "Why it's safer", [["New voices", "Infinity voices"], ["Notice period", "infinite"]], "The replacements are Infinity voices, which ElevenLabs gives an infinite notice period.", "Infinity", "infinite"),
    lst(["What default voices are", "Who is affected", "Find the voices you use", "The full swap table", "Test and switch", "Or make your own voice"], "In this video: what default voices are, who is affected, how to find yours, the full swap table, testing, and making your own voice.", "affected", "own"),

    CH(1, "What default voices are", "Chapter one. What are default voices?", ["What"], "What"),
    card("globe", "Default voices", [["Made by", "ElevenLabs"], ["Where", "in the voice selection menu"]], "Default voices are the ready made voices you could pick from the voice menu, without adding them to My Voices.", "ready", "menu"),
    card("warning", "The date", [["Help page", "expire on December 31, 2026"], ["After that", "no longer accessible"]], "The help page says they will expire on December thirty first, and will no longer be accessible after that date.", "thirty", "accessible"),
    card("warning", "A second page", [["Access page", "may stop working at any time in 2027"]], "A second help page says voices that are not re routed can stop working at any time in twenty twenty seven. Either way, switch now.", "second", "now"),
    card("chat", "Why it matters", [["Same voice", "your brand sound"], ["After Dec 31", "no longer accessible"]], "If your channel, product or phone agent uses one of these voices, that voice is part of your brand. Plan the switch now.", "brand", "switch"),
    vs("Wait and hope", "Switch now", "So don't wait. Switching takes only a few minutes.", "wait", "minutes"),

    CH(2, "Who is affected", "Chapter two. Who is affected?", ["affected"], "affected"),
    card("users", "Accounts", [["Default voices", "accounts created before March 2026"]], "Default voices are only available on accounts created before March twenty twenty six. Newer accounts never had them.", "before", "never"),
    lst(["Text to Speech projects", "Voice agents", "Apps calling the API"], "If you are on an older account, check your text to speech projects, your voice agents, and any app that calls the API with a voice ID.", "agents", "ID"),
    card("check", "Not the same as Legacy", [["Legacy voices", "already removed earlier"], ["API", "Legacy IDs route to replacements"]], "This is not the old Legacy voice change. Legacy voices were removed earlier, and their API IDs route to replacements.", "Legacy", "replacements"),

    CH(3, "Find the voices you use", "Chapter three. Find the voices you use.", ["Find"], "Find"),
    flow(["My Voices", "Filter: Type Default", "More actions", "Copy voice ID"], "Open My Voices and filter by type default. On each voice, open more actions and click copy voice ID.", "default", "ID"),
    card("code", "Developers", [["API", "List voices endpoint"], ["Look for", "default voice IDs in your code"]], "Developers can call the list voices endpoint, then search your code for those voice IDs.", "list", "code"),
    card("check", "No need to add them", [["Default voices", "already in the voice menu"], ["My Voices", "filter shows them"]], "You don't need to add default voices to My Voices. They already appear in the voice menu, and the filter shows them.", "menu", "filter"),
    card("edit", "Make a list", [["Voice", "where it is used"], ["Sarah", "support agent, intro video"]], "Make a simple list: each default voice you use, and every place it is used, like a support agent or an intro video.", "list", "used"),
    card("search", "Example IDs", [["Sarah", "EXAVITQu4vr4xnSDxMaL"], ["George", "JBFqnCBsd6RMkjVDRZzb"]], "For example, Sarah's ID starts with E X A V. George's starts with J B F Q.", "Sarah's", "George's"),

    CH(4, "The full swap table", "Chapter four. The swap table, from ElevenLabs' own help page.", ["swap"], "swap"),
    card("users", "Swap 1 of 5", [["Roger", "Darian, warm storyteller"], ["Sarah", "Talia, warm soft guide"], ["Laura", "Elara, crisp narrator"]], "Roger becomes Darian. Sarah becomes Talia. Laura becomes Elara.", "Darian", "Elara"),
    card("users", "Swap 2 of 5", [["Charlie", "Baxter, calm Aussie"], ["George", "Eldrin, British baritone"], ["Callum", "Callum, husky trickster"]], "Charlie becomes Baxter. George becomes Eldrin. Callum keeps his name, as a new husky trickster voice.", "Baxter", "husky"),
    card("users", "Swap 3 of 5", [["River", "Elowen, upbeat narrator"], ["Harry", "Kaelen"], ["Liam", "Lawrence, bright"], ["Alice", "Alicia, global anchor"]], "River becomes Elowen. Harry becomes Kaelen. Liam becomes Lawrence. Alice becomes Alicia.", "Elowen", "Alicia"),
    card("users", "Swap 4 of 5", [["Matilda", "Maisie, friendly"], ["Will", "Warren, cool"], ["Jessica", "Jade, upbeat"], ["Eric", "Eddie, helpful"]], "Matilda becomes Maisie. Will becomes Warren. Jessica becomes Jade. Eric becomes Eddie.", "Maisie", "Eddie"),
    card("users", "Swap 5 of 5", [["Chris", "Caleb, trusted guide"], ["Brian", "Sawyer, storyteller"], ["Daniel", "Finley, anchor"], ["Lily", "Florence"], ["Bill", "Wyatt, mentor"]], "Chris becomes Caleb. Brian becomes Sawyer. Daniel becomes Finley. Lily becomes Florence. And Bill becomes Wyatt.", "Caleb", "Wyatt"),

    CH(5, "Test and switch", "Chapter five. Test, then switch.", ["Test"], "Test"),
    card("warning", "Not a perfect match", [["ElevenLabs says", "not a strict 1-to-1 replacement"], ["May differ", "tone and style"]], "ElevenLabs says this is not a strict one to one replacement. Tone and style may differ.", "strict", "differ"),
    flow(["Copy a real script", "Play old voice", "Play new voice", "Pick the best fit"], "So paste a real script, play the old voice, then the new one, and pick the best fit.", "real", "fit"),
    card("code", "Then update", [["Agents", "change the voice in the agent"], ["API", "replace the voice ID"]], "Then update each voice agent, and replace the old voice ID in your code.", "agent", "code"),
    card("users", "Voice agents", [["Agent settings", "pick the new voice"], ["Then", "run a test call"]], "For a voice agent, pick the new voice in the agent's settings, then run a test call to hear it in a real conversation.", "agent's", "conversation"),
    card("bolt", "What Infinity voices are", [["Made by", "ElevenLabs"], ["Built from", "licensed recordings"]], "Infinity voices are created by ElevenLabs from licensed recordings, and they stay in the Voice Library.", "licensed", "Library"),
    card("search", "Not happy?", [["Voice Library", "try other Infinity voices"]], "Not happy with the match? Try other Infinity voices in the Voice Library.", "Library", "Infinity"),

    CH(6, "Or make your own voice", "Last chapter. Or make a voice that's only yours.", ["own"], "own"),
    lst(["Voice Design: describe it", "Voice Remixing: change one", "Instant Voice Clone: 10 seconds", "Professional Voice Clone: 10 minutes"], "Your options: design a voice from a description, remix one, an instant clone from ten seconds of audio, or a professional clone from ten minutes.", "design", "minutes"),
    card("lock", "Only clone with consent", [["Clone", "your own voice"], ["Or", "a voice you have rights to"]], "Only clone your own voice, or a voice you have clear permission to use.", "own", "permission"),
    card("check", "Clone tip", [["Instant clone", "each file at least 5 seconds"]], "For an instant clone, each audio file must be at least five seconds long.", "five", "long"),
    b("verdict", dict(items=[dict(who="Student", when="swap to the listed Infinity voice"), dict(who="Creator", when="test 2-3 voices on a real script"),
                             dict(who="Business", when="update every agent and API voice ID now")]),
      "Students: just swap to the listed voice. Creators: test two or three voices on a real script. Businesses: update every agent and voice ID now.", "Students", "Businesses"),
    lst(["Find: filter Type Default", "Swap: use the table", "Test on a real script"], "Recap: find your default voices, swap with the table, and test the new voice on a real script.", "find", "test"),
    B("CTA", "cta", dict(title="Comment below", follow="Omilabs"), "Which default voice were you using, and what did you switch to? Tell me in the comments, and subscribe to Omilabs for AI tools explained simply.", ["comments", "subscribe"], "comments"),
    ],
    thumb=dict(a="ElevenLabs", b="", top="DEC 31", hook="VOICE ENDS?", accent="#FF4D4D", colorA="#111111"),
)

if __name__ == "__main__":
    U.SHORTS, U.LONG = SHORTS, LONG
    U.EXTRA = {"cg002q": dict(style="news")}
    sys.exit(1 if U.write(os.path.dirname(os.path.abspath(__file__))) else 0)
