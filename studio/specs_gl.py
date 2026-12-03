# Google Gemini 4 Live + Gemini 4 Live Translate (launched 2 Dec 2026): 1 long explainer (av15) + 3 Hinglish Shorts (gl001..gl003).
# Made by the every-2-days Omilabs routine, 3 Dec 2026. Rules v3/v4: problem on frame 0, Shorts <=40 s, no outro.
# Facts ONLY from (read 3 Dec 2026):
#   blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/ (2 Dec 2026)
#   ai.google.dev/gemini-api/docs/pricing + /changelog: checked 3 Dec, Gemini 4 Live NOT listed yet (no model id, no API price).
# So the script never states an API price or model id; it says the price is not published yet. Benchmarks = Google's own tests.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from specs_long import B, CH

ACC = "#1A73E8"


def b(v, d, say, *hl):
    return B(v.upper(), v, d, say, hl, hl[0] if hl else "")


LONG = {}
LONG["av15b"] = dict(
    series="GEMINI LIVE", music="ELEVENLABS V4", search_kw="Gemini 4 Live",
    title="Gemini 4 Live: Google's Fastest AI Voice Explained",
    beats=[
    b("hook", dict(problem="AI voice ka delay?", brand="Gemini 4 Live", pill="NEW MODEL", stat="0.39s", sub="पहला जवाब"),
      "AI से बात करो और जवाब में लंबा pause? Google का नया Gemini 4 Live यही fix करने आया है।", "Gemini", "pause"),
    b("versus", dict(bad="Delay = user बीच में काट देता है", good="Fast reply = असली बातचीत जैसा"),
      "Voice AI में delay सबसे बड़ी problem है। जवाब देर से आए तो user बीच में बोल देता है, और बातचीत टूट जाती है।", "delay", "टूट"),
    b("list", dict(items=["Gemini 4 Live क्या है", "पहले से क्या बेहतर", "Live Translate", "Features", "कहाँ use करें", "Price और limits", "Verdict"]),
      "आज सात चीज़ें: ये क्या है, क्या बेहतर हुआ, Live Translate, features, कहाँ use करें, price और limits, और verdict।", "सात", "verdict"),
    b("card", dict(icon="star", title="इस video का base", rows=[["Source", "Google का official blog"], ["Launch", "2 Dec 2026"], ["Checked", "3 Dec 2026"]]),
      "हर बात Google के official blog से है, जो दो December दो हज़ार छब्बीस को आया।", "official", "blog"),

    CH(1, "Gemini 4 Live क्या है", "Chapter एक: Gemini 4 Live असल में है क्या।", ["क्या"], "क्या"),
    b("flow", dict(nodes=["आप बोलो", "Gemini 4 Live", "आवाज़ में जवाब"]),
      "Gemini 4 Live एक speech to speech model है। आप बोलते हो, और ये सीधे आवाज़ में, real time में जवाब देता है।", "speech", "real"),
    b("duo", dict(a=dict(icon="chat", title="Gemini 4 Live", rows=[["काम", "बातचीत, voice agents"], ["पहले था", "Gemini 3.8 Live"]]),
                  b=dict(icon="globe", title="Gemini 4 Live Translate", rows=[["काम", "live translation"], ["पहले था", "Gemini 3.5 Live Translate"]]), accentB="#F2542D"),
      "Launch में दो models हैं। Gemini 4 Live बातचीत के लिए, और Gemini 4 Live Translate, live translation के लिए।", "दो", "Translate"),
    b("versus", dict(bad="पुराना तरीका: speech → text → model → voice", good="Speech to speech: एक ही model, सीधी आवाज़"),
      "पुराने voice bots में आवाज़ पहले text बनती थी, फिर जवाब, फिर दोबारा आवाज़। Speech to speech में ये सब एक model करता है।", "speech", "model"),
    b("card", dict(icon="wave", title="किसके लिए", rows=[["आम user", "Gemini app में Gemini Live"], ["Developer", "AI Studio, Live API"], ["Business", "voice agents, support"]]),
      "आम users के लिए ये Gemini app में है, developers के लिए AI Studio और Live API में, और business के लिए voice agents।", "Gemini", "developers"),

    CH(2, "क्या बेहतर हुआ", "Chapter दो: पिछले model से क्या बेहतर हुआ।", ["बेहतर"], "बेहतर"),
    b("stat", dict(value="0.39s", label="Initial latency (पहले एक second से ज़्यादा)"),
      "सबसे बड़ा बदलाव speed। शुरुआती latency शून्य दशमलव तीन नौ second, पहले ये एक second से ज़्यादा थी।", "latency", "second"),
    b("stat", dict(value="3x+", label="Time to first audio: Gemini 3.8 Live से तेज़"),
      "Google के मुताबिक पहली आवाज़ आने का time, Gemini 3.8 Live से तीन गुना से भी ज़्यादा तेज़ है।", "तीन", "तेज़"),
    b("table", dict(title="Tau Voice v2 score (ज़्यादा = बेहतर)", cols=["3.8 Live", "4 Live"], rows=[
        dict(k="Score", v=["65.1%", "79.6%"], win=1),
        dict(k="Thinking", v=["-", "adjustable"], win=1)]),
      "Reasoning test Tau Voice v2 में score पैंसठ point एक से बढ़कर उन्यासी point छह percent हो गया।", "उन्यासी", "score"),
    b("card", dict(icon="cpu", title="Thinking levels", rows=[["High", "multi-step काम"], ["Low", "simple बातचीत, तेज़"]]),
      "Thinking level भी adjust होता है। मुश्किल काम के लिए high, और simple बातचीत के लिए low, ताकि जवाब तेज़ आए।", "Thinking", "high"),
    b("versus", dict(bad="ये numbers = हर app की guarantee", good="ये Google के अपने tests हैं"),
      "पर याद रखो, ये सारे numbers Google के अपने tests के हैं। आपके app में result अलग हो सकता है, खुद test करो।", "tests", "test"),

    CH(3, "Live Translate", "Chapter तीन: Gemini 4 Live Translate।", ["Translate"], "Translate"),
    b("stat", dict(value="70+", label="languages में live speech translation"),
      "Live Translate सत्तर से ज़्यादा languages में बोली हुई बात को live translate करता है।", "सत्तर", "translate"),
    b("table", dict(title="Translation शुरू होने का wait", cols=["पहले", "अब"], rows=[
        dict(k="Wait", v=["3 sec से ज़्यादा", "2 sec से कम"], win=1)]),
      "पहले translation शुरू होने में तीन second से ज़्यादा लगते थे, अब दो second से कम।", "तीन", "दो"),
    b("card", dict(icon="globe", title="Hindi वालों के लिए", rows=[["Improved", "English ↔ Hindi"], ["क्यों मुश्किल था", "word order अलग"]]),
      "Hindi वालों के लिए खास बात: English और Hindi में word order अलग होता है, और Google ने इसी की accuracy बेहतर की है।", "Hindi", "word"),
    b("card", dict(icon="wave", title="Echo handling", rows=[["Problem", "अपनी आवाज़ दोबारा translate"], ["Fix", "बेहतर echo handling"]]),
      "Echo handling भी सुधरी है, यानी model speaker से आई अपनी ही आवाज़ को दोबारा translate नहीं करता।", "Echo", "दोबारा"),
    b("card", dict(icon="mobile", title="कहाँ मिलेगा", rows=[["Google Translate app", "Android, iOS, globally"], ["Headphones", "कोई भी"], ["Meet", "eligible subscribers"]]),
      "Google Translate app में Android और iOS पर, कोई भी headphones लगाकर। Meet में eligible subscribers के लिए।", "Translate", "headphones"),

    b("card", dict(icon="clock", title="Intelligent eyewear", rows=[["Shelves पर", "10 Dec 2026"], ["Translate", "पहले US और Korea"]]),
      "Google के intelligent eyewear दस December को आ रहे हैं, उनमें translate पहले सिर्फ US और Korea में मिलेगा।", "eyewear", "Korea"),
    CH(4, "Features", "Chapter चार: features जो असल में काम के हैं।", ["features"], "features"),
    b("card", dict(icon="video", title="Proactive video", rows=[["क्या", "camera या screen देखता है"], ["कब बोलता", "scene बदले तब"], ["Status", "Live API में preview"]]),
      "Proactive video: model आपका camera या screen देखता है, और scene बदलने पर खुद बोल पड़ता है।", "camera", "screen"),
    b("card", dict(icon="users", title="Real test", rows=[["Aira", "proactive video prototype test"], ["Status", "testing, launch नहीं"]]),
      "Aira नाम की company इसका proactive video prototype test कर रही है। यानी अभी testing है, पूरा launch नहीं।", "Aira", "testing"),
    b("card", dict(icon="bolt", title="Tool use", rows=[["पहले", "user को तुरंत जवाब"], ["साथ में", "tool का काम parallel"]]),
      "Tool use में, model पहले user को तुरंत बताता है कि काम हो रहा है, और पीछे tool का काम parallel चलता है।", "तुरंत", "parallel"),
    b("stat", dict(value="2,000+", label="preset voices (AI Studio + Live API)"),
      "Developers के लिए दो हज़ार से ज़्यादा preset voices हैं, AI Studio और Live API दोनों में।", "हज़ार", "voices"),
    b("card", dict(icon="users", title="Custom voice", rows=[["किसके लिए", "Tier 3 projects"], ["शर्त", "verbal consent verification"]]),
      "Custom voice भी बना सकते हो, पर सिर्फ Tier 3 projects के लिए, और बोलकर consent verify करना पड़ता है।", "Custom", "consent"),
    b("card", dict(icon="globe", title="Gemini app accents", rows=[["Local accents", "India, US, UK"], ["और", "Indonesia, Korea, Brazil"]]),
      "Gemini app में local accent वाली voices आई हैं, जिसमें India भी है।", "accent", "India"),
    b("card", dict(icon="lock", title="Safety", rows=[["Watermark", "SynthID (सुनाई नहीं देता)"], ["कहाँ", "दोनों models की हर audio"]]),
      "Safety के लिए दोनों models की हर audio में SynthID watermark है, जो सुनाई नहीं देता पर पहचाना जा सकता है।", "SynthID", "watermark"),

    CH(5, "कहाँ use करें", "Chapter पाँच: इसे कहाँ और कैसे use करें।", ["कहाँ"], "कहाँ"),
    b("flow", dict(nodes=["Gemini app", "Gemini Live", "बोलो"]),
      "सबसे आसान तरीका: Gemini app खोलो, Gemini Live शुरू करो, और बोलना शुरू करो।", "Gemini", "Live"),
    b("flow", dict(nodes=["AI Studio", "Live", "Voice चुनो", "Test"]),
      "Developer हो तो AI Studio में Live खोलो, voice चुनो, और अपने prompt पर test करो।", "Studio", "test"),
    b("card", dict(icon="code", title="Live API", rows=[["Status", "preview"], ["Docs", "ai.google.dev, Live API"], ["Partners", "LiveKit, Agora, Stream"]]),
      "App बनाना है तो Gemini Live API है, अभी preview में। LiveKit, Agora और Stream जैसे partners भी support करते हैं।", "API", "preview"),
    b("card", dict(icon="edit", title="Antigravity voice mode", rows=[["कहाँ", "desktop app + CLI"], ["क्या", "बोलकर coding steer करो"], ["बड़े actions", "फिर भी click चाहिए"]]),
      "Google Antigravity में voice mode है: बोलकर काम बीच में steer कर सकते हो, पर बड़े actions के लिए click चाहिए।", "Antigravity", "click"),
    b("card", dict(icon="chat", title="Search Live", rows=[["नया", "आवाज़ के साथ screen पर visuals"], ["Rollout", "आने वाले हफ्तों में"]]),
      "Search Live में अब आवाज़ के साथ screen पर visuals भी आएँगे, जो आने वाले हफ्तों में rollout होगा।", "Search", "visuals"),

    CH(6, "Price और limits", "Chapter छह: price और limits, ईमानदारी से।", ["price"], "price"),
    b("card", dict(icon="wallet", title="Price (3 Dec 2026)", rows=[["Gemini app", "Gemini Live सबके लिए"], ["API price", "अभी published नहीं"], ["Model id", "अभी docs में नहीं"]]),
      "Price की बात: Gemini app में Gemini Live सबके लिए है। पर API का price और model id, तीन December तक official pricing page पर नहीं है।", "price", "API"),
    b("versus", dict(bad="Blog पढ़कर budget fix करना", good="Pricing page पर official rate का wait"),
      "इसलिए किसी वेबसाइट के अंदाज़े पर budget मत बनाओ। Official pricing page पर rate आने का इंतज़ार करो।", "budget", "Official"),
    b("list", dict(items=["Developers के लिए अभी preview", "Business API: coming soon", "Eyewear translate: पहले US, Korea", "Benchmarks = Google के tests"]),
      "Limits: developers के लिए अभी preview है, business API coming soon है, और numbers Google के अपने tests के हैं।", "preview", "Limits"),
    b("card", dict(icon="warning", title="जो पता नहीं", rows=[["Gemini 4 Live languages", "blog में count नहीं"], ["Meet translate", "सिर्फ eligible plans"]]),
      "और Gemini 4 Live कितनी languages बोलता है, ये blog में साफ़ नहीं लिखा। Hindi पर पहले खुद test करो।", "Hindi", "test"),

    CH(7, "Real examples", "Chapter सात: तीन real examples।", ["examples"], "examples"),
    b("card", dict(icon="mobile", title="Student / traveller", rows=[["Task", "दूसरी भाषा में बात"], ["Use", "Translate app + headphones"]]),
      "Example एक: दूसरे शहर या देश में बात करनी है। Translate app खोलो, headphones लगाओ, और live translation सुनो।", "Translate", "headphones"),
    b("card", dict(icon="cpu", title="Voice agent builder", rows=[["Task", "fast customer support agent"], ["Use", "Live API + low thinking"]]),
      "Example दो: customer support voice agent। Live API से बनाओ, simple सवालों के लिए thinking low रखो, ताकि जवाब तेज़ आए।", "agent", "low"),
    b("card", dict(icon="video", title="Creator / helper app", rows=[["Task", "screen देखकर मदद"], ["Use", "Proactive video (preview)"]]),
      "Example तीन: screen या camera देखकर मदद करने वाला app। Proactive video इसी के लिए है, अभी preview में।", "Proactive", "screen"),
    b("versus", dict(bad="पहले दिन production में डालना", good="पहले 20 real calls पर test"),
      "पर preview model को सीधे production में मत डालो। पहले बीस असली calls पर test करो, फिर scale करो।", "test", "preview"),

    CH(8, "Common गलतियाँ", "Chapter आठ: तीन गलतियाँ जो लोग करेंगे।", ["गलतियाँ"], "गलतियाँ"),
    b("versus", dict(bad="Google का benchmark = मेरा result", good="अपने users के साथ test"),
      "पहली गलती: Google के benchmark को अपना result मान लेना। अपने असली users के साथ test करो।", "benchmark", "test"),
    b("versus", dict(bad="हर सवाल पर high thinking", good="Simple सवाल पर low thinking"),
      "दूसरी गलती: हर सवाल पर high thinking। इससे जवाब धीमा होगा, simple बातों पर low रखो।", "thinking", "धीमा"),
    b("versus", dict(bad="किसी और की आवाज़ बिना permission", good="Custom voice सिर्फ consent के साथ"),
      "तीसरी गलती: किसी और की आवाज़ बिना permission copy करना। Custom voice में verbal consent ज़रूरी है।", "consent", "आवाज़"),
    CH(9, "Verdict", "आखिरी chapter: verdict, किसे use करना चाहिए।", ["verdict"], "verdict"),
    b("verdict", dict(items=[dict(who="Student", when="Gemini app + Translate app"), dict(who="Creator", when="AI Studio में voices test"),
                             dict(who="Business", when="API GA और price का wait")]),
      "Students Gemini app और Translate app use करो। Creators AI Studio में voices test करो। Business, API का official price आने तक wait करो।", "Students", "Business"),
    b("list", dict(items=["Delay problem → 0.39s claim", "Hindi translate → खुद test", "API → preview, price pending", "हर audio → SynthID"]),
      "Recap: delay कम हुआ, Hindi translate बेहतर हुआ पर खुद test करो, API अभी preview है, और हर audio में SynthID है।", "Recap", "Hindi"),
    B("CTA", "cta", dict(title="Comment करो", follow="Omilabs"),
      "आप Gemini 4 Live किस काम में use करोगे? Comment करो, और AI tools Hinglish में समझने के लिए Omilabs subscribe करो।", ["Comment", "subscribe"], "Comment"),
    ],
    thumb=dict(a="Gemini 4 Live", b="", top="GOOGLE NEW", hook="0.39 SEC REPLIES", accent=ACC, colorA="#111111"),
)

SHORTS = {}
SHORTS["gl001b"] = ("Gemini 4 Live: AI Voice That Replies in 0.39s", "Gemini 4 Live", [
  b("hook", dict(problem="AI voice reply mein delay?", brand="Gemini 4 Live", pill="NEW", stat="0.39s", sub="पहला जवाब"),
    "AI से बात करो और जवाब में लंबा pause आता है?", "pause", "AI"),
  b("stat", dict(value="0.39s", label="Gemini 4 Live: initial latency"),
    "Google का नया Gemini 4 Live, शुरुआती latency शून्य दशमलव तीन नौ second।", "Gemini", "latency"),
  b("versus", dict(bad="पहले: 1 second से ज़्यादा", good="अब: 3 गुना से तेज़ पहली आवाज़"),
    "पहले ये एक second से ज़्यादा था, अब पहली आवाज़ तीन गुना से तेज़।", "तीन", "तेज़"),
  b("card", dict(icon="cpu", title="Speed trick", rows=[["Simple बात", "low thinking"], ["मुश्किल काम", "high thinking"]]),
    "Simple बातों के लिए thinking low रखो, जवाब और तेज़।", "thinking", "low"),
  b("card", dict(icon="mobile", title="कहाँ try करें", rows=[["App", "Gemini Live"], ["Developers", "AI Studio (preview)"]]),
    "Gemini app में Gemini Live, या developers AI Studio में try करो।", "Gemini", "Studio"),
  b("card", dict(icon="warning", title="ध्यान दो", rows=[["Numbers", "Google के tests"], ["API price", "अभी published नहीं"]]),
    "Numbers Google के tests हैं। तो खुद check करो, pause सच में गया या नहीं।", "pause", "check"),
])
SHORTS["gl002b"] = ("Gemini Live Translate: Hindi in Real Time", "Gemini Live Translate", [
  b("hook", dict(problem="Language samajh nahi aati?", brand="Live Translate", pill="NEW", stat="70+", sub="languages"),
    "सामने वाले की भाषा समझ नहीं आती? AI अब कान में translate करेगा।", "भाषा", "translate"),
  b("stat", dict(value="70+", label="Gemini 4 Live Translate: languages"),
    "Google का Gemini 4 Live Translate, सत्तर से ज़्यादा languages।", "सत्तर", "Translate"),
  b("versus", dict(bad="पहले: 3 sec से ज़्यादा wait", good="अब: 2 sec से कम"),
    "Translation शुरू होने का wait तीन second से घटकर दो second से कम।", "दो", "wait"),
  b("card", dict(icon="globe", title="Hindi", rows=[["Improved", "English ↔ Hindi"], ["Problem था", "word order अलग"]]),
    "English और Hindi का word order अलग है, उसकी accuracy सुधारी गई।", "Hindi", "accuracy"),
  b("flow", dict(nodes=["Google Translate app", "कोई भी headphones", "Live सुनो"]),
    "Google Translate app खोलो, कोई भी headphones लगाओ, और live सुनो।", "Translate", "headphones"),
  b("card", dict(icon="check", title="Test करो", rows=[["Android, iOS", "globally"], ["आप", "अपनी Hindi बोलकर देखो"]]),
    "अपनी Hindi बोलकर देखो, क्या अब भी भाषा समझ नहीं आती?", "Hindi", "भाषा"),
])
SHORTS["gl003b"] = ("Gemini Live Can Now Watch Your Screen", "Gemini Live", [
  b("hook", dict(problem="AI ko screen dikhani hai?", brand="Gemini 4 Live", pill="PREVIEW", stat="Video", sub="proactive"),
    "हर बार AI को screen का screenshot भेजते हो? अब ज़रूरत नहीं।", "screen", "AI"),
  b("card", dict(icon="video", title="Proactive video", rows=[["देखता है", "live camera या screen"], ["बोलता है", "जब scene बदले"]]),
    "Gemini 4 Live live camera या screen देखता है, और scene बदले तो खुद बोलता है।", "camera", "बोलता"),
  b("card", dict(icon="bolt", title="Tool use", rows=[["पहले", "तुरंत जवाब"], ["पीछे", "tool का काम parallel"]]),
    "Tool वाला काम हो, तो पहले तुरंत बताता है, काम पीछे parallel चलता है।", "तुरंत", "parallel"),
  b("flow", dict(nodes=["AI Studio", "Live", "Proactive video toggle", "Screen share"]),
    "AI Studio में Live खोलो, proactive video toggle on करो, screen share करो।", "toggle", "Studio"),
  b("card", dict(icon="warning", title="Limit", rows=[["Live API", "अभी preview"], ["Business API", "coming soon"]]),
    "Live API में ये अभी preview है, production से पहले test करो।", "preview", "test"),
  b("card", dict(icon="lock", title="Safety", rows=[["Audio", "SynthID watermark"]]),
    "तो अगली बार screenshot नहीं, सीधे screen दिखाओ।", "screen", "screenshot"),
])


def write(root):
    sys.path.insert(0, os.path.join(root, "scripts"))
    import qa_rules as Q
    bad = 0
    for vid, sp in LONG.items():
        sp = dict(sp); music = sp.pop("music")
        spec = dict(id=vid, format="long", voice="hi-IN-MadhurNeural", rate="+0%", accent=ACC, watermark="omilabs", music=music, rules="v3", **sp)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in spec["beats"]) / 13.0
        print(vid, len(spec["beats"]), "beats ~%.1f min" % (est / 60), "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for vid, (title, kw, beats) in SHORTS.items():
        spec = dict(id=vid, series="GEMINI LIVE", title=title, search_kw=kw, voice="hi-IN-MadhurNeural", rate="+8%",
                    accent=ACC, watermark="omilabs", music="ELEVENLABS V4", rules="v3", beats=beats)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in beats) / Q.CHARS_PER_SEC
        print(vid, len(beats), "beats ~%.0f s" % est, "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return bad


if __name__ == "__main__":
    sys.exit(1 if write(os.path.dirname(os.path.abspath(__file__))) else 0)
