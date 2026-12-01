# ElevenLabs Scribe v3 (launched 10 Nov 2026): 1 long explainer (av14) + 3 Hinglish Shorts (sc001..sc003).
# Made by the every-2-days Omilabs routine, 1 Dec 2026. Rules v3/v4: problem on frame 0, Shorts <=40 s, no outro.
# Facts ONLY from (read 1 Dec 2026):
#   elevenlabs.io/blog/scribe-v3 ; elevenlabs.io/docs/capabilities/speech-to-text ; elevenlabs.io/docs/overview/models
#   elevenlabs.io/docs/changelog/2026/11/23 ; elevenlabs.io/pricing/api ; elevenlabs.io/docs/eleven-creative/playground/speech-to-text
# Where official pages disagree (Live language count, entity types, UI file size) the script avoids the number.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from specs_long import B, CH


def b(v, d, say, *hl):
    return B(v.upper(), v, d, say, hl, hl[0] if hl else "")


LONG = {}
LONG["av14"] = dict(
    series="ELEVENLABS SCRIBE", music="ELEVENLABS V4", search_kw="Scribe v3",
    title="ElevenLabs Scribe v3: AI Transcription Explained",
    summary="ElevenLabs Scribe v3 and Scribe v3 Live explained in Hinglish: what the new speech-to-text models are, what improved over Scribe v2 "
            "(27% fewer word errors, 43% fewer errors for Live, better Hindi), features (diarization up to 32 speakers, word timestamps, audio "
            "event tags, keyterm prompting, entity detection, speaker names), how to use it in the app and the API (model ids scribe_v3 and "
            "scribe_v3_live), price ($0.20/hour batch, $0.22/hour Live) and limits. Facts from ElevenLabs' official blog, docs and pricing page.",
    tags=["scribe v3", "elevenlabs scribe v3", "elevenlabs speech to text", "ai transcription", "speech to text hindi",
          "scribe v3 live", "elevenlabs srt", "audio to text", "omilabs"],
    sources=["elevenlabs.io/blog/scribe-v3 (10 Nov 2026)", "elevenlabs.io/docs/capabilities/speech-to-text",
             "elevenlabs.io/docs/overview/models", "elevenlabs.io/pricing/api", "elevenlabs.io/docs/changelog/2026/11/23"],
    hashtags="#ScribeV3 #ElevenLabs #SpeechToText #Hinglish",
    thumb=dict(a="Scribe v3", b="", top="ELEVENLABS NEW", hook="27% FEWER ERRORS", accent="#F2542D", colorA="#111111"),
    beats=[
    b("hook", dict(problem="Transcript mein galtiyan?", brand="Scribe v3", pill="NEW MODEL", stat="27%", sub="कम word errors"),
      "आपकी audio का transcript गलतियों से भरा आता है? ElevenLabs का नया Scribe v3 इसे fix करने आया है।", "Scribe", "v3", "गलतियों"),
    b("versus", dict(bad="गलत transcript = घंटों manual editing", good="सही transcript = subtitles, notes, data तुरंत"),
      "गलत transcript मतलब घंटों की manual editing। सही transcript मतलब subtitles, meeting notes और call data, तुरंत।", "editing", "तुरंत"),
    b("list", dict(items=["Scribe v3 क्या है", "v2 से क्या बेहतर", "Hindi में कैसा", "Features", "App और API में use", "Price और limits", "Verdict"]),
      "आज सात चीज़ें: Scribe v3 क्या है, क्या बेहतर हुआ, Hindi में कैसा है, features, use कैसे करें, price, और आखिर में verdict।", "सात", "verdict"),
    b("card", dict(icon="star", title="इस video का base", rows=[["Source", "ElevenLabs blog + docs"], ["Launch", "10 Nov 2026"], ["Checked", "1 Dec 2026"]]),
      "हर बात ElevenLabs के official blog, docs और pricing page से है। Launch दस November दो हज़ार छब्बीस को हुआ।", "official", "docs"),

    CH(1, "Scribe v3 क्या है", "Chapter एक: Scribe v3 असल में है क्या।", ["क्या"], "क्या"),
    b("flow", dict(nodes=["Audio / Video", "Scribe v3", "Text + timestamps"]),
      "Scribe, ElevenLabs का speech to text model है। Audio या video दो, और text वापस मिलता है, timestamps के साथ।", "speech", "text"),
    b("duo", dict(a=dict(icon="book", title="Scribe v3", rows=[["Type", "batch"], ["For", "recorded files"], ["Model id", "scribe_v3"]]),
                  b=dict(icon="bolt", title="Scribe v3 Live", rows=[["Type", "realtime"], ["For", "live calls, agents"], ["Model id", "scribe_v3_live"]]), accentB="#2F6BFF"),
      "इसके दो versions हैं। Scribe v3 recorded files के लिए, और Scribe v3 Live realtime के लिए, जैसे live calls और voice agents।", "Live", "realtime"),
    b("card", dict(icon="wave", title="कहाँ काम आता है", rows=[["Creators", "subtitles, captions"], ["Business", "meetings, call recordings"], ["Developers", "voice agents, apps"]]),
      "Creators के लिए subtitles, business के लिए meetings और call recordings, और developers के लिए voice agents।", "subtitles", "agents"),
    b("versus", dict(bad="Scribe = translator", good="Scribe = जो बोला वही लिखता है"),
      "एक बात साफ़ कर दूँ: Scribe translate नहीं करता। जिस भाषा में बोला गया, उसी में लिखता है।", "translate", "नहीं"),
    b("card", dict(icon="check", title="Default model", rows=[["Website", "Scribe v3 default"], ["App", "v3 और v3 Live default"], ["Switch", "बस model_id बदलो"]]),
      "Website और app पर अब यही default है। और API में v2 से v3 पर जाने के लिए सिर्फ model id बदलना है।", "default", "model"),

    CH(2, "v2 से क्या बेहतर", "Chapter दो: Scribe v2 से कितना बेहतर है।", ["बेहतर"], "बेहतर"),
    b("stat", dict(value="27%", label="Scribe v3: Scribe v2 से कम word errors"),
      "ElevenLabs के test में Scribe v3 में, Scribe v2 से सत्ताईस percent कम word errors आए।", "सत्ताईस", "errors"),
    b("table", dict(title="Word error rate (कम = बेहतर)", cols=["Scribe v2", "Scribe v3"], rows=[
        dict(k="FLEURS, 102 languages", v=["16.94%", "12.38%"], win=1),
        dict(k="Diarization errors", v=["base", "12% कम"], win=1),
        dict(k="3+ speakers", v=["base", "17% कम"], win=1)]),
      "Error rate सोलह point नौ चार से घटकर बारह point तीन आठ percent। और speakers पहचानने में बारह percent कम गलतियाँ।", "बारह", "speakers"),
    b("card", dict(icon="globe", title="Batch: language gains", rows=[["German", "42% बेहतर"], ["Spanish", "35% बेहतर"], ["Tamil", "29% बेहतर"], ["English", "23% बेहतर"]]),
      "कुछ languages में फर्क और बड़ा है: German बयालीस, Spanish पैंतीस, Tamil उनतीस, और English तेईस percent बेहतर।", "Tamil", "English"),
    b("stat", dict(value="43%", label="Scribe v3 Live: v2 Realtime से कम errors"),
      "Live version में तो और बड़ा jump है: Scribe v2 Realtime से तैंतालीस percent कम errors।", "तैंतालीस", "Live"),
    b("card", dict(icon="users", title="Live diarization", rows=[["English DER", "3.1%"], ["दूसरे realtime models", "5.9% से 7.3%"]]),
      "Live में कौन बोल रहा है, ये पहचानने की error English में तीन point एक percent, दूसरे realtime models में छह से सात percent।", "कौन", "बोल"),
    b("versus", dict(bad="ये numbers = हर audio की guarantee", good="ये ElevenLabs के अपने tests हैं"),
      "पर ध्यान रखो, ये सारे numbers ElevenLabs के अपने tests के हैं। आपकी audio पर result अलग हो सकता है, इसलिए खुद test करो।", "tests", "test"),

    CH(3, "Hindi में कैसा है", "Chapter तीन: Hindi और Indian languages में कैसा है।", ["Hindi"], "Hindi"),
    b("stat", dict(value="36%", label="Hindi: Scribe v3 Live में semantic errors कम"),
      "Hindi के लिए अच्छी खबर: Scribe v3 Live में Hindi की semantic errors छत्तीस percent कम हुईं।", "Hindi", "छत्तीस"),
    b("card", dict(icon="globe", title="Languages", rows=[["Support", "90+ languages"], ["Hindi", "हाँ (hin)"], ["Tamil batch", "29% बेहतर"]]),
      "Scribe नब्बे से ज़्यादा languages support करता है, जिसमें Hindi है, और Tamil में batch accuracy उनतीस percent बेहतर हुई।", "नब्बे", "Hindi"),
    b("card", dict(icon="chat", title="Hinglish audio", rows=[["Live", "multilingual mode"], ["मतलब", "बीच sentence में language switch"], ["Batch", "secondary language codes"]]),
      "Hinglish वालों के लिए: Live में multilingual mode है, जो बीच sentence में भाषा बदलने को handle करता है। Batch में secondary language दे सकते हो।", "multilingual", "Hinglish"),
    b("versus", dict(bad="सिर्फ English demo देखकर फैसला", good="अपनी Hindi call recording पर test"),
      "Tip: English demo देखकर फैसला मत करो। अपनी असली Hindi call recording डालकर देखो, कितना सही आता है।", "Hindi", "test"),

    CH(4, "Features", "Chapter चार: features, जो असल में काम आते हैं।", ["features"], "features"),
    b("card", dict(icon="users", title="Speaker diarization", rows=[["Batch", "32 speakers तक"], ["Live", "diarize = true"], ["Speaker names", "अभी free, सब plans"]]),
      "Diarization से पता चलता है कौन बोल रहा है, batch में बत्तीस speakers तक। और speaker names feature अभी सब plans पे free है।", "बत्तीस", "names"),
    b("card", dict(icon="clock", title="Timestamps", rows=[["Level", "हर word का time"], ["Use", "subtitles, search"], ["Export", "SRT, DOCX, PDF"]]),
      "हर word का timestamp मिलता है, इसलिए subtitles बनाना आसान। Export में SRT, DOCX और PDF मिलते हैं।", "timestamp", "SRT"),
    b("card", dict(icon="wave", title="Audio event tags", rows=[["क्या", "हँसी, तालियाँ जैसी आवाज़ें"], ["कहाँ", "Tag audio events toggle"]]),
      "Audio event tagging भी है: हँसी या तालियाँ जैसी आवाज़ें transcript में tag हो जाती हैं।", "हँसी", "tag"),
    b("card", dict(icon="key", title="Keyterm prompting", rows=[["क्या", "brand, नाम, technical words"], ["Batch", "1,000 keyterms तक"], ["Live", "50 keyterms तक"]]),
      "Keyterm prompting सबसे काम का feature है। अपने brand और नाम पहले से दो, batch में एक हज़ार तक, Live में पचास तक।", "Keyterm", "brand"),
    b("list", dict(items=["Entity detection (नाम, नंबर)", "Numbers: digits या words", "Webhooks (async results)", "Multichannel: 5 channels तक"]),
      "और भी हैं: entity detection, numbers को digits या words में लिखना, webhooks, और पाँच channels तक multichannel audio।", "entity", "webhooks"),
    b("card", dict(icon="bolt", title="Live extras", rows=[["Turn prediction", "बात कब खत्म हुई"], ["Keyterm library", "10,000 terms तक"]]),
      "Live में turn prediction है, जो समझता है बोलने वाले की बात कब खत्म हुई। और दस हज़ार terms तक की keyterm library।", "turn", "library"),

    CH(5, "कैसे use करें", "Chapter पाँच: app में और API में कैसे use करें।", ["use"], "use"),
    b("flow", dict(nodes=["Dashboard", "Speech to Text", "Transcribe files", "Upload", "Export"]),
      "App में: Speech to Text page खोलो, Transcribe files दबाओ, file upload करो, और ready होने पर Export।", "Transcribe", "Export"),
    b("card", dict(icon="edit", title="Upload के options", rows=[["Language", "Detect (default)"], ["Audio events", "toggle"], ["Keyterms", "अपने words"]]),
      "Upload के समय language detect पर छोड़ सकते हो, audio events on कर सकते हो, और अपने keyterms डाल सकते हो।", "language", "keyterms"),
    b("card", dict(icon="video", title="Files", rows=[["Audio", "mp3, wav, m4a, flac..."], ["Video", "mp4, mov, mkv, webm..."], ["API limit", "5 GB, 15 घंटे"]]),
      "Audio और video दोनों चलते हैं: mp3, wav, mp4, mov वगैरह। API में एक file पाँच GB और पंद्रह घंटे तक।", "video", "पंद्रह"),
    b("card", dict(icon="code", title="API: batch", rows=[["Endpoint", "POST /v1/speech-to-text"], ["model_id", "scribe_v3"], ["Long files", "8 min chunks, parallel"]]),
      "API में batch के लिए speech to text endpoint पर model id scribe v3 भेजो। लंबी files आठ minute के टुकड़ों में parallel चलती हैं।", "API", "endpoint"),
    b("card", dict(icon="code", title="API: realtime", rows=[["Connect", "WebSocket /v1/speech-to-text/realtime"], ["model_id", "scribe_v3_live"], ["Browser", "single-use token"]]),
      "Realtime के लिए WebSocket से जुड़ो, model id scribe v3 live। Browser से चलाना है तो single use token बनाओ।", "WebSocket", "token"),
    b("versus", dict(bad="SDK में हर नया Live feature", good="Turn prediction, multilingual: WebSocket से"),
      "एक limit: turn prediction, multilingual mode और keyterm library अभी official SDKs में नहीं हैं, इनके लिए सीधा WebSocket use करो।", "SDKs", "WebSocket"),
    b("card", dict(icon="cpu", title="Voice agents में", rows=[["कहाँ", "Agent settings → ASR"], ["Model", "Scribe v3 Live"], ["Medical", "सिर्फ ElevenAgents में"]]),
      "ElevenLabs voice agent बना रहे हो, तो agent settings में speech recognition model Scribe v3 Live चुनो।", "agent", "Live"),

    CH(6, "Price और limits", "Chapter छह: price कितना है, और limits क्या हैं।", ["price"], "price"),
    b("table", dict(title="API price (per hour of audio)", cols=["Scribe v3", "Scribe v3 Live"], rows=[
        dict(k="Base", v=["$0.20", "$0.22"]),
        dict(k="Keyterm prompting", v=["+$0.05", "+$0.05"]),
        dict(k="v2 से फर्क", v=["same price", "same price"])]),
      "API पर Scribe v3 बीस cents प्रति घंटा, Live बाईस cents। Price v2 जितना ही है, यानी accuracy बढ़ी पर दाम नहीं।", "बीस", "cents"),
    b("card", dict(icon="wallet", title="Plans (monthly)", rows=[["Free", "है (limits के साथ)"], ["Starter", "$6"], ["Creator", "$22"], ["Pro", "$99"]]),
      "Plans में free tier है, फिर Starter छह dollar, Creator बाईस dollar, और Pro निन्यानवे dollar महीना।", "free", "Starter"),
    b("versus", dict(bad="सोचना: silence free है", good="Billing में silence भी गिना जाता है"),
      "ध्यान दो: billing में silence भी गिना जाता है। तो लंबे खाली हिस्से पहले काट दो, पैसे बचेंगे।", "silence", "पैसे"),
    b("list", dict(items=["Translate नहीं करता", "कुछ Live features SDK में नहीं", "Data residency में speaker names नहीं", "Numbers = ElevenLabs के tests"]),
      "Limits याद रखो: translate नहीं करता, कुछ Live features SDK में नहीं, data residency में speaker names नहीं, और numbers company के अपने tests के हैं।", "Limits", "translate"),

    CH(7, "Real examples", "Chapter सात: तीन real examples, कैसे use करें।", ["examples"], "examples"),
    b("card", dict(icon="video", title="YouTube creator", rows=[["Task", "Hinglish video के subtitles"], ["Steps", "upload → keyterms → SRT"]]),
      "Example एक: YouTube creator। Video upload करो, अपने channel और product के नाम keyterms में डालो, और SRT export करके YouTube पे लगाओ।", "SRT", "keyterms"),
    b("card", dict(icon="mobile", title="Sales team", rows=[["Task", "रोज़ की call recordings"], ["Use", "diarization + entity detection"]]),
      "Example दो: sales team की call recordings। Diarization से agent और customer अलग दिखेंगे, और entity detection से नाम और नंबर निकलेंगे।", "Diarization", "नंबर"),
    b("card", dict(icon="cpu", title="Voice agent builder", rows=[["Task", "Hindi calling agent"], ["Use", "Scribe v3 Live + turn prediction"]]),
      "Example तीन: Hindi calling agent। Scribe v3 Live लगाओ, ताकि caller की बात जल्दी और सही समझ आए।", "Live", "Hindi"),
    b("versus", dict(bad="पहले दिन 1,000 घंटे की audio", good="पहले 10 files पे test, फिर scale"),
      "और सीधे हज़ारों घंटे की audio मत डालो। पहले दस files पे test करो, गलतियाँ देखो, फिर scale करो।", "test", "scale"),
    CH(8, "Common गलतियाँ", "Chapter आठ: तीन गलतियाँ जो लोग करते हैं।", ["गलतियाँ"], "गलतियाँ"),
    b("versus", dict(bad="Transcript को बिना पढ़े publish", good="ज़रूरी नाम और नंबर एक बार check"),
      "पहली गलती: transcript बिना पढ़े publish करना। नाम, नंबर और dates एक बार ज़रूर check करो।", "check", "गलती"),
    b("versus", dict(bad="Language हमेशा auto पर", good="Mixed audio में language बताओ"),
      "दूसरी गलती: mixed language audio में भी सब auto पे छोड़ना। Hindi English मिली है, तो language settings खुद दो।", "language", "Hindi"),
    b("versus", dict(bad="API key सीधे browser code में", good="Browser के लिए single-use token"),
      "तीसरी गलती: API key सीधा website के code में डाल देना। Browser के लिए हमेशा single use token use करो।", "token", "key"),

    CH(9, "Verdict","आखिरी chapter: verdict, किसे लेना चाहिए।", ["verdict"], "verdict"),
    b("verdict", dict(items=[dict(who="Creator", when="Subtitles + SRT, app से"), dict(who="Business", when="Calls + meetings, speakers"),
                             dict(who="Developer", when="Live + agents, API")]),
      "Creators subtitles के लिए app से use करो। Business call recordings और meetings के लिए। Developers Live model को agents में लगाओ।", "Creators", "Developers"),
    b("list", dict(items=["v2 use करते हो → model_id बदलो", "Hindi audio → पहले test", "Brand names → keyterms", "Silence → पहले काटो"]),
      "Recap: v2 वाले बस model id बदलो, Hindi audio पर पहले test करो, brand names keyterms में डालो, और silence पहले काटो।", "Recap", "keyterms"),
    B("CTA", "cta", dict(title="Comment करो", follow="Omilabs"),
      "आप Scribe किस काम के लिए use करोगे? Comment करो, और AI tools Hinglish में समझने के लिए Omilabs subscribe करो।", ["Comment", "subscribe"], "Comment"),
    ])

SHORTS = {}
SHORTS["sc001"] = ("Scribe v3: Better Hindi Speech to Text", "Scribe v3", [
  b("hook", dict(problem="Hindi transcript galat aata hai", brand="Scribe v3", pill="NEW", stat="36%", sub="Hindi errors कम"),
    "Hindi audio का transcript हर बार गलत आता है?", "Hindi", "गलत"),
  b("stat", dict(value="36%", label="Scribe v3 Live: Hindi semantic errors कम"),
    "ElevenLabs Scribe v3 Live में Hindi errors छत्तीस percent कम हुए।", "छत्तीस", "Hindi"),
  b("versus", dict(bad="Scribe v2: ज़्यादा गलतियाँ", good="Scribe v3: 27% कम word errors"),
    "Recorded files वाले Scribe v3 में भी सत्ताईस percent कम errors।", "सत्ताईस", "errors"),
  b("flow", dict(nodes=["Speech to Text", "Transcribe files", "Upload", "Export"]),
    "Speech to Text खोलो, file upload करो, और transcript export करो।", "upload", "export"),
  b("card", dict(icon="wallet", title="API price", rows=[["Scribe v3", "$0.20 / घंटा"], ["v3 Live", "$0.22 / घंटा"]]),
    "API पर बीस cents प्रति घंटा, v2 जितना ही।", "बीस", "cents"),
  b("card", dict(icon="check", title="Test करो", rows=[["Numbers", "ElevenLabs के tests"], ["आप", "अपनी Hindi call डालो"]]),
    "अपनी Hindi recording डालो, और देखो क्या transcript अब भी गलत आता है।", "Hindi", "गलत"),
])
SHORTS["sc002"] = ("ElevenLabs SRT: Subtitles from Any Video", "ElevenLabs SRT", [
  b("hook", dict(problem="Subtitles banane mein ghante?", brand="ElevenLabs", pill="SRT", stat="1", sub="click export"),
    "Video के subtitles बनाने में घंटों लग जाते हैं?", "subtitles", "घंटों"),
  b("card", dict(icon="video", title="Scribe v3", rows=[["Input", "mp4, mov, mkv, webm"], ["Output", "हर word का timestamp"]]),
    "ElevenLabs Scribe v3 में सीधा video डालो, हर word का timestamp मिलता है।", "video", "timestamp"),
  b("flow", dict(nodes=["Speech to Text", "Transcribe files", "Upload video", "Export SRT"]),
    "Transcribe files दबाओ, video upload करो, फिर Export में SRT चुनो।", "Export", "SRT"),
  b("card", dict(icon="key", title="नाम सही चाहिए?", rows=[["Keyterms", "brand, नाम पहले दो"], ["Events", "हँसी, तालियाँ tag"]]),
    "Upload से पहले brand और नाम keyterms में डालो, spelling सही आएगी।", "keyterms", "spelling"),
  b("versus", dict(bad="Scribe = translator", good="जो भाषा बोली, वही subtitles"),
    "ध्यान रहे, ये translate नहीं करता, जो भाषा बोली वही लिखता है।", "translate", "नहीं"),
  b("stat", dict(value="90+", label="languages, Hindi भी"),
    "नब्बे से ज़्यादा languages, Hindi भी। अब subtitles में घंटे क्यों?", "नब्बे", "subtitles"),
])
SHORTS["sc003"] = ("Transcript Gets Names Wrong? Use Keyterm Prompting", "keyterm prompting", [
  b("hook", dict(problem="Transcript mein naam galat", brand="ElevenLabs Scribe", pill="FIX", stat="1,000", sub="keyterms तक"),
    "AI transcript में आपका brand या customer का नाम गलत लिखा आता है?", "नाम", "गलत"),
  b("card", dict(icon="key", title="Keyterm prompting", rows=[["क्या", "पहले से words की list"], ["Example", "brand, शहर, product"]]),
    "Fix है keyterm prompting: ज़रूरी words की list पहले दो।", "keyterm", "list"),
  b("card", dict(icon="book", title="Limit", rows=[["Batch (Scribe v3)", "1,000 keyterms"], ["Live", "50 keyterms"]]),
    "Scribe v3 batch में एक हज़ार keyterms तक, Live में पचास तक।", "हज़ार", "पचास"),
  b("flow", dict(nodes=["Transcribe files", "Keyterms डालो", "Upload", "Check"]),
    "App में upload के समय keyterms डालो, API में keyterms parameter।", "keyterms", "API"),
  b("card", dict(icon="wallet", title="Cost", rows=[["Extra", "$0.05 / घंटा"], ["Base v3", "$0.20 / घंटा"]]),
    "इसका extra cost पाँच cents प्रति घंटा है।", "पाँच", "cents"),
  b("versus", dict(bad="हर word keyterm में", good="सिर्फ नाम और rare words"),
    "हर word मत डालो, सिर्फ नाम और rare words। फिर नाम गलत नहीं आएगा।", "नाम", "rare"),
])


def write(root):
    sys.path.insert(0, os.path.join(root, "scripts"))
    import qa_rules as Q
    bad = 0
    for vid, sp in LONG.items():
        sp = dict(sp); music = sp.pop("music")
        spec = dict(id=vid, format="long", voice="hi-IN-MadhurNeural", rate="+0%", accent="#F2542D", watermark="omilabs", music=music, rules="v3", **sp)
        for k in ("summary", "tags", "sources", "hashtags"):
            spec.pop(k, None)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in spec["beats"]) / 13.0
        print(vid, len(spec["beats"]), "beats ~%.1f min" % (est / 60), "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for vid, (title, kw, beats) in SHORTS.items():
        spec = dict(id=vid, series="ELEVENLABS SCRIBE", title=title, search_kw=kw, voice="hi-IN-MadhurNeural", rate="+8%",
                    accent="#F2542D", watermark="omilabs", music="ELEVENLABS V4", rules="v3", beats=beats)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in beats) / Q.CHARS_PER_SEC
        print(vid, len(beats), "beats ~%.0f s" % est, "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return bad


if __name__ == "__main__":
    sys.exit(1 if write(os.path.dirname(os.path.abspath(__file__))) else 0)
