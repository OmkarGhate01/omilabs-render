# Update batch (1 Jan 2027, every-2-days Omilabs routine): ids ending in t.
# Update Shorts from Alibaba's Qwen-Audio-4 launch (30 Dec 2026): qa001t (voice cloning with qwen-audio-4-tts),
#   ql001t (qwen-audio-4-live full-duplex speech), qs001t (speaker labels with qwen-audio-4-asr) + long av28 (Qwen-Audio-4 explained).
# Fill: mv001t (ElevenAgents multi-voice support, evergreen how-to, not covered in a Short before).
# No news Short this run: no big story of 30 Dec-1 Jan had a company page we could read (see TOPIC_QUEUE.md).
# Rules v3/v4 + viral audit (4 Dec) + English only (9 Dec) + topic mix (12 Dec) + research->video (15 Dec) + news rule (27 Dec).
# Facts ONLY from these official pages (read 1 Jan 2027):
#   alibabacloud.com/help/en/model-studio/newly-released-models (last updated 31 Dec 2026), entries dated 2026-12-30, Singapore:
#     qwen-audio-4-asr-streaming: real-time ASR, optional real-time speaker diarization, "a wide range of languages and Chinese dialects",
#       custom hotwords, overlapping-speech recognition.
#     qwen-audio-4-asr: "an audio language model for speech recognition and speaker diarization", auto language detection or a set target language.
#     qwen-audio-4-tts: natural speech in multiple languages, separate control of timbre and speaking style, "multiple voice cloning modes",
#       target duration, word emphasis.
#     qwen-audio-4-live: "a next-generation, natively full-duplex speech interaction model service", background reasoning model, tool calling.
#     No price / free quota on the page: scripts never state a price.
#   alibabacloud.com/help/en/model-studio/voice-cloning-user-guide (last updated 31 Dec 2026): target models qwen-audio-4-tts and
#     qwen-audio-4-live (Beijing, Singapore); a voice is bound to one target model ("You cannot use the same voice ID across models");
#     audio WAV (16-bit) / MP3 / M4A, "10-20 seconds recommended; no more than 60 seconds", <=10 MB, >=16 kHz, at least 5 s of continuous
#     clear reading; "Voice creation is free", synthesis billed per target model; 1,000 custom voices per account (shared with voice design);
#     create voice (DashScope SDK 2.0.1+ voices.create target_model/prefix/url) -> synthesize with the voice ID; Live: set session.voice
#     in the first session.update. Languages: Chinese (dialects), English, Japanese, Korean, Russian, French, German, Portuguese, Thai,
#     Indonesian, Vietnamese, Spanish, Italian, Malaysian, Filipino, Arabic. Hindi is NOT listed: scripts say so.
#   ElevenLabs docs, eleven-agents/customization/voice/multi-voice-support (Voice tab > Multi-voice support > Add voice; label, voice,
#     model family Turbo/Flash/Multilingual, language override, description; XML-style tags; returns to the default voice).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import specs_ud as U
from specs_ud import b, hook, vs, card, flow, lst, stat, web, EL
from specs_long import B, CH

QW = "#8B5CF6"

SHORTS = {}
SHORTS["qa001t"] = ("QWEN AUDIO 4", QW, "Clone Your Voice in 20s with Qwen-Audio-4", "Qwen-Audio-4", [
  hook("Clone your voice fast?", "Qwen-Audio-4", "HOW TO", "20s", "of clear audio", "Want an AI voice like yours? Qwen-Audio-4 needs ten to twenty seconds.", "you", "twenty"),
  vs("Before: hours of studio recording", "After: one 10-20 second clip", "No hours of recording. One short, clear clip of you reading is enough.", "hours", "clip"),
  card("mic", "Record the clip", [["Length", "10-20 seconds, max 60"], ["Quality", "16 kHz or more, under 10 MB"]], "Record ten to twenty seconds, at sixteen kilohertz or better, under ten megabytes.", "twenty", "megabytes"),
  card("code", "Create the voice", [["Target model", "qwen-audio-4-tts"], ["Cost", "voice creation is free"]], "Create the voice for qwen audio four TTS. Alibaba says creating a voice is free.", "TTS", "free"),
  card("play", "Speak any text", [["Use", "your new voice ID"], ["Billed", "per synthesis, not per voice"]], "Then send any text with your new voice ID, and it speaks in your voice.", "text", "voice"),
  card("warning", "One catch", [["Hindi", "not in the language list"], ["Voice ID", "works with one model only"]], "One catch: Hindi isn't on the list yet. So which language would you clone first?", "Hindi", "first"),
])

SHORTS["ql001t"] = ("QWEN AUDIO 4", QW, "Qwen-Audio-4 Live Listens While It Talks", "Qwen-Audio-4", [
  hook("Can't interrupt your AI voice?", "Qwen-Audio-4 Live", "NEW", "2", "ways at once", "Tired of waiting for an AI voice? Qwen-Audio-4 Live listens while it talks.", "waiting", "listens"),
  vs("Old: talk, wait, then it replies", "Live: both speak and listen at once", "Old voice bots take turns. Live is full duplex, so both sides can speak at once.", "turns", "once"),
  flow(["You speak", "It listens as it talks", "Reasoning in the background", "Tool call"], "While it talks, a reasoning model works in the background, and it can call tools.", "background", "tools"),
  card("mic", "Use your own voice", [["Clone for", "qwen-audio-4-live"], ["Set", "session.voice in session.update"]], "You can even clone a voice for Live and set it in the first session update.", "clone", "session"),
  card("globe", "Where it runs", [["Alibaba Cloud", "Model Studio"], ["Regions", "Singapore and Beijing"]], "It's on Alibaba Cloud Model Studio, in Singapore and Beijing.", "Model", "Singapore"),
  card("star", "Built for", [["Voice agents", "calls that feel natural"], ["Support bots", "that can be interrupted"]], "Perfect for voice agents you can interrupt. Would your callers notice the difference?", "interrupt", "notice"),
])

SHORTS["qs001t"] = ("QWEN AUDIO 4", QW, "Who Said What? Qwen-Audio-4 Labels Speakers", "Qwen-Audio-4", [
  hook("Who said what in the call?", "Qwen-Audio-4 ASR", "HOW TO", "1", "model does both", "Messy meeting transcript? Qwen-Audio-4 ASR writes the words and labels who said them.", "transcript", "who"),
  vs("Before: one wall of text", "After: Speaker 1, Speaker 2, clearly split", "Before, one wall of text. After, every line tagged speaker one or speaker two.", "wall", "tagged"),
  card("code", "Pick the model", [["Files", "qwen-audio-4-asr"], ["Live audio", "qwen-audio-4-asr-streaming"]], "Use qwen audio four ASR for files, or the streaming version for live audio.", "files", "streaming"),
  card("globe", "Language", [["Auto", "detects the language"], ["Or", "set a target language"]], "It detects the language on its own, or you set the target language yourself.", "detects", "target"),
  card("check", "Streaming extras", [["Hotwords", "your product and brand names"], ["Overlap", "people talking at once"]], "The streaming model adds custom hotwords, and handles people talking over each other.", "hotwords", "over"),
  card("star", "Use it for", [["Sales calls", "who promised what"], ["Meetings", "notes per person"]], "Great for sales calls and meeting notes. Whose words would you check first?", "sales", "first"),
])

SHORTS["mv001t"] = ("AI AGENT FIX", EL, "One ElevenLabs Agent, Many Voices", "ElevenLabs", [
  hook("One boring agent voice?", "ElevenLabs Agents", "HOW TO", "1", "agent, many voices", "Your AI agent stuck with one voice? ElevenLabs agents can switch voices mid-call.", "stuck", "switch"),
  vs("Before: one voice for every role", "After: narrator, teacher, character", "Before, one flat voice for everything. After, a narrator, a teacher, or a character.", "flat", "character"),
  web("Agent > Voice > Multi-voice support", "Add voice", "Open your agent, go to the Voice tab, find Multi-voice support, and click Add voice.", "Voice", "Add"),
  card("edit", "Set up each voice", [["Label", "e.g. Spanish, Happy, Teacher"], ["Description", "when to use this voice"]], "Give it a label, pick the voice, and describe when the agent should use it.", "label", "describe"),
  card("code", "How it switches", [["Tag", "<spanish>Hola!</spanish>"], ["No tag", "back to the default voice"]], "The agent wraps lines in tags like Spanish, then returns to its default voice.", "tags", "default"),
  card("star", "Great for", [["Tutors", "a native voice per language"], ["Stories", "a voice per character"]], "Perfect for language tutors and stories. Which voices would your agent need?", "tutors", "voices"),
])

LONG = {}
LONG["av28"] = dict(
    series="QWEN AUDIO 4", music="KLING 4.0", search_kw="Qwen-Audio-4", lang="en",
    title="Qwen-Audio-4 Explained: TTS, Cloning, ASR, Live",
    beats=[
    hook("Need one voice AI for everything?", "Qwen-Audio-4", "EXPLAINED", "4", "new audio models", "Alibaba just shipped four voice models at once: cloning, speaker-labeled transcripts, and a voice you can interrupt.", "four", "interrupt"),
    card("star", "The result first", [["Your voice", "cloned from 10-20 s"], ["Transcripts", "with speaker labels"], ["Live", "talks while it listens"]], "Here's the result first. Your own voice cloned from a short clip, transcripts that label every speaker, and a live voice that talks while it listens.", "cloned", "listens"),
    card("check", "Released", [["Date", "30 December 2026"], ["Where", "Alibaba Cloud Model Studio"]], "All four are in Alibaba Cloud Model Studio's release notes, dated December thirtieth, twenty twenty six.", "December", "Studio"),
    lst(["The four models", "Text to speech controls", "Clone your own voice", "Transcripts and speaker labels", "Live full-duplex voice", "Limits and where it runs"], "In this video: the four models, speech controls, cloning your voice, transcripts with speaker labels, the live model, and the limits.", "models", "limits"),

    CH(1, "The four models", "Chapter one. The four Qwen-Audio-4 models.", ["four"], "four"),
    card("play", "qwen-audio-4-tts", [["Job", "text to natural speech"], ["Extra", "multiple voice cloning modes"]], "First, qwen audio four TTS turns text into natural speech in multiple languages, with multiple voice cloning modes.", "TTS", "cloning"),
    card("edit", "qwen-audio-4-asr", [["Job", "speech to text"], ["Extra", "speaker diarization"]], "Second, qwen audio four ASR turns speech into text and does speaker diarization, meaning it labels who spoke.", "ASR", "diarization"),
    card("bolt", "qwen-audio-4-asr-streaming", [["Job", "real-time transcription"], ["Extra", "hotwords, overlapping speech"]], "Third, the streaming ASR model transcribes in real time, with hotwords and overlapping speech.", "streaming", "real"),
    card("chat", "qwen-audio-4-live", [["Job", "speech to speech"], ["Extra", "natively full-duplex"]], "And fourth, qwen audio four Live, a natively full duplex speech to speech model for voice conversations.", "Live", "duplex"),
    flow(["Text", "TTS voice", "ASR transcript", "Live conversation"], "So you get speaking, listening, and talking back, all from one family.", "speaking", "talking"),

    CH(2, "Text to speech controls", "Chapter two. What you can control in text to speech.", ["control"], "control"),
    card("mic", "Timbre and style", [["Timbre", "what the voice sounds like"], ["Style", "how it speaks"]], "Alibaba says timbre and speaking style are controlled separately. So the same voice can speak in a different style.", "timbre", "style"),
    card("chart", "Target duration", [["Set", "how long the audio should run"], ["Use", "fit a slot in your video"]], "You can set a target duration, handy when the audio has to fit an exact slot in a video or an ad.", "duration", "slot"),
    card("edit", "Word emphasis", [["Stress", "the words that matter"], ["Example", "a price or a deadline"]], "And word emphasis, so the voice stresses the words that matter, like a price or a deadline.", "emphasis", "stresses"),
    card("globe", "Multiple languages", [["Includes", "English, Chinese, Japanese, Arabic"], ["Plus", "Spanish, French, German and more"]], "It speaks multiple languages, including English, Chinese, Japanese, Arabic, Spanish, French and German.", "languages", "German"),
    card("warning", "Hindi?", [["Voice cloning list", "Hindi not listed"], ["Check", "the docs before you build"]], "Important for India: Hindi is not in the voice cloning language list right now, so check the docs before you build.", "Hindi", "docs"),

    CH(3, "Clone your own voice", "Chapter three. Clone your own voice.", ["Clone"], "Clone"),
    card("mic", "The clip", [["Length", "10-20 seconds recommended"], ["Max", "60 seconds, 10 MB"]], "Record a clip of ten to twenty seconds. The maximum is sixty seconds and ten megabytes.", "twenty", "sixty"),
    card("check", "Clip quality", [["Format", "WAV 16-bit, MP3 or M4A"], ["Sample rate", "16 kHz or more"]], "Use WAV, MP3 or M4A at sixteen kilohertz or more, with at least five seconds of continuous, clear reading.", "sixteen", "clear"),
    flow(["Upload clip URL", "Create voice for a target model", "Get a voice ID", "Synthesize text"], "The flow: give the clip, create a voice for a target model, get a voice ID, then synthesize any text with it.", "voice", "synthesize"),
    card("code", "Target models", [["Speech", "qwen-audio-4-tts"], ["Conversation", "qwen-audio-4-live"]], "The target model is qwen audio four TTS for speech, or qwen audio four Live for conversations.", "TTS", "Live"),
    card("warning", "One voice, one model", [["Rule", "a voice ID works with one model"], ["So", "create it again for the other"]], "Note: a voice is tied to one model. You can't use the same voice ID across models, so create it again for the other.", "tied", "again"),
    card("wallet", "Cost", [["Creating a voice", "free"], ["Speaking", "billed per model"]], "Alibaba says creating a voice is free. You pay when it speaks, billed by the target model.", "free", "billed"),
    card("users", "Limit", [["Custom voices", "1,000 per account"], ["Shared with", "voice design"]], "Each account can hold one thousand custom voices, shared with voice design.", "thousand", "design"),
    card("warning", "Only clone with consent", [["Your voice", "yes"], ["Someone else's", "only with permission"]], "And only clone your own voice, or a voice you have clear permission to use.", "own", "permission"),

    CH(4, "Transcripts and speaker labels", "Chapter four. Transcripts and speaker labels.", ["Transcripts"], "Transcripts"),
    vs("Plain transcript: one block of text", "Diarized: Speaker 1, Speaker 2", "A plain transcript is one block of text. With diarization, every line says who spoke it.", "block", "who"),
    card("globe", "Language", [["Auto", "detects the language"], ["Or", "set a target language"]], "The ASR model detects the language automatically, or you can set a target language.", "detects", "target"),
    card("bolt", "Streaming version", [["Speaker labels", "in real time, optional"], ["Languages", "many, plus Chinese dialects"]], "The streaming model can label speakers in real time, and covers a wide range of languages and Chinese dialects.", "real", "dialects"),
    card("key", "Custom hotwords", [["Add", "product and brand names"], ["Result", "fewer spelling mistakes"]], "Custom hotwords let you add your product and brand names, so they come out right.", "hotwords", "right"),
    card("users", "Overlapping speech", [["When", "two people talk at once"], ["Model", "still recognizes both"]], "And it's built to recognize overlapping speech, when two people talk at once.", "overlapping", "once"),
    card("star", "Use cases", [["Sales calls", "who promised what"], ["Meetings", "notes per person"], ["Support", "agent vs customer"]], "Use it for sales calls, meeting notes per person, and support calls split into agent and customer.", "sales", "support"),

    CH(5, "Live full-duplex voice", "Chapter five. The live model for voice agents.", ["Live"], "Live"),
    vs("Half-duplex: talk, wait, reply", "Full-duplex: both sides at once", "Most voice bots take turns. Full duplex means both sides can speak and listen at the same time.", "turns", "same"),
    card("bolt", "Background reasoning", [["While talking", "a reasoning model works"], ["Plus", "tool calling"]], "Alibaba says Live has a background reasoning model and tool calling, so it can look things up while the chat goes on.", "reasoning", "tool"),
    card("mic", "Your voice in Live", [["Create", "voice for qwen-audio-4-live"], ["Then", "set session.voice in session.update"]], "You can give Live a cloned voice: create it for qwen audio four Live, wait until it's ready, then set it in the first session update.", "cloned", "session"),
    card("star", "Good for", [["Voice agents", "callers can interrupt"], ["Assistants", "that act with tools"]], "That makes it a fit for voice agents callers can interrupt, and assistants that act with tools.", "interrupt", "tools"),

    CH(6, "Limits and where it runs", "Last chapter. Limits, and where it runs.", ["Limits"], "Limits"),
    card("globe", "Regions", [["Release notes", "Singapore"], ["Voice cloning", "Singapore and Beijing"]], "The release notes list these models under Singapore, and voice cloning runs in Singapore and Beijing.", "Singapore", "Beijing"),
    card("code", "How to call it", [["API", "DashScope"], ["Python SDK", "version 2.0.1 or later"]], "You call it through Alibaba's DashScope API. The cloning example needs the DashScope Python SDK two point zero point one or later.", "DashScope", "later"),
    card("wallet", "Price", [["Check", "Model Studio pricing page"]], "The release notes don't list prices, so check Model Studio's pricing page before you scale up.", "prices", "pricing"),
    b("verdict", dict(items=[dict(who="Student", when="clone your voice and test TTS"), dict(who="Creator", when="set target duration for voiceovers"),
                             dict(who="Business", when="speaker labels for calls, Live for agents")]),
      "Students: clone your voice and test it. Creators: use target duration for voiceovers. Businesses: speaker labels for calls, and Live for voice agents.", "Students", "Businesses"),
    lst(["TTS: timbre, style, duration", "Clone from 10-20 seconds", "ASR labels every speaker", "Live talks while it listens"], "Recap: TTS with style and duration control, cloning from a short clip, transcripts that label speakers, and Live that talks while it listens.", "cloning", "Live"),
    B("CTA", "cta", dict(title="Comment below", follow="Omilabs"), "Which one would you try first, cloning or Live? Tell me in the comments, and subscribe to Omilabs for AI voice tools explained simply.", ["comments", "subscribe"], "comments"),
    ],
    thumb=dict(a="Qwen-Audio-4", b="", top="NEW", hook="4 VOICE AIs", accent="#FFD23F", colorA="#111111"),
)

if __name__ == "__main__":
    U.SHORTS, U.LONG = SHORTS, LONG
    U.EXTRA = {}
    sys.exit(1 if U.write(os.path.dirname(os.path.abspath(__file__))) else 0)
