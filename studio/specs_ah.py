# Agent Harness explainer (av16) + 2 Shorts (ah001, ah002) + GPT-6.2 Astra vs Sol price Short (g6001).
# Made by the every-2-days Omilabs routine, 5 Dec 2026. Rules v3/v4 + viral audit (4 Dec): answer early, Shorts <=30-40 s, no outro.
# Facts ONLY from (read 5 Dec 2026):
#   deeplearning.ai/courses/agent-harness-engineering + learn.deeplearning.ai lesson 1 transcript (course "Updated Dec 3, 2026"):
#     definition, lessons, file-organizer example, guardrails, memory, context compaction, OpenWorker Harness SDK (openworker.com).
#     Course price NOT stated on the page -> script never says "free".
#   developers.openai.com/api/docs/pricing + /guides/latest-model: gpt-6.2-astra $8 in / $0.40 cached / $40 out per 1M,
#     gpt-6.2-sol $2 / $0.10 / $10; "Astra for the most demanding tasks, Sol for complex work at lower cost"; start reasoning at medium.
#     INR shown as approx at ~Rs 85/$ (labelled "approx").
# The voice-agent tie-in (Bolna / ElevenLabs Agents = harness around an LLM) is our own explanation, said as an analogy.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from specs_long import B, CH

ACC = "#7C3AED"


def b(v, d, say, *hl):
    return B(v.upper(), v, d, say, hl, hl[0] if hl else "")


LONG = {}
LONG["av16"] = dict(
    series="AGENT HARNESS", music="ELEVENLABS V4", search_kw="Agent Harness",
    title="What Is an Agent Harness? AI Agents Explained",
    beats=[
    b("hook", dict(problem="LLM sirf baat karta hai?", brand="Agent Harness", pill="AI AGENTS", stat="LLM + Loop", sub="= Agent"),
      "ChatGPT जैसा LLM सिर्फ जवाब देता है, काम नहीं करता? उसे agent बनाता है एक harness।", "harness", "agent"),
    b("versus", dict(bad="LLM अकेला: सिर्फ text जवाब", good="LLM + harness: actions लेता है"),
      "सीधा जवाब: harness वो code है जो LLM के चारों तरफ लिखा जाता है, ताकि वो आपके लिए actions ले सके।", "code", "actions"),
    b("flow", dict(nodes=["Request", "LLM सोचता है", "Tool चलाओ", "Result वापस", "फिर LLM"]),
      "आपका code LLM को बार बार loop में call करता है, और LLM खुद decide करता है कि अगला step क्या हो।", "loop", "decide"),
    b("list", dict(items=["Harness क्या है", "Loop और tools", "Guardrails", "Memory", "Voice agents से connection", "शुरू कैसे करें", "गलतियाँ"]),
      "आज सात चीज़ें: harness क्या है, loop और tools, guardrails, memory, voice agents से connection, शुरुआत, और गलतियाँ।", "सात", "guardrails"),
    b("card", dict(icon="book", title="इस video का base", rows=[["Course", "Agent Harness Engineering"], ["By", "DeepLearning.AI, Andrew Ng"], ["Updated", "3 Dec 2026"]]),
      "ये सब DeepLearning.AI के नए short course, Agent Harness Engineering पर based है, जो Andrew Ng पढ़ाते हैं।", "Andrew", "course"),

    CH(1, "Harness क्या है", "Chapter एक: harness असल में है क्या।", ["क्या"], "क्या"),
    b("card", dict(icon="cpu", title="Course की definition", rows=[["Harness", "LLM के चारों तरफ का code"], ["काम", "LLM को actions लेने देना"]]),
      "Course की definition: agent harness वो code है जो आप LLM के चारों तरफ wrap करते हो, ताकि वो actions ले सके।", "wrap", "actions"),
    b("versus", dict(bad="Harness = कोई नया model", good="Harness = आपका code + tools"),
      "Harness कोई नया model नहीं है। ये आपका code है, और अक्सर वो tools भी, जो आपको खुद बनाने पड़ते हैं।", "model", "tools"),
    b("duo", dict(a=dict(icon="chat", title="LLM", rows=[["करता है", "सोचना, decide करना"], ["नहीं करता", "file, API, call"]]),
                  b=dict(icon="bolt", title="Harness", rows=[["करता है", "tool चलाना, loop"], ["रखता है", "rules, memory"]]), accentB="#F2542D"),
      "LLM सोचता और decide करता है। Harness असली काम करता है: tool चलाना, loop चलाना, और rules रखना।", "decide", "rules"),
    b("card", dict(icon="star", title="Agent बदलो तो क्या बदलता है", rows=[["ज़्यादातर", "instructions"], ["और", "tools"]]),
      "Course की एक काम की line: एक agent से दूसरे agent में ज़्यादातर सिर्फ instructions और tools बदलते हैं।", "instructions", "tools"),

    CH(2, "Loop और tools", "Chapter दो: loop और tools कैसे काम करते हैं।", ["loop"], "loop"),
    b("card", dict(icon="code", title="Example: file organizer", rows=[["Problem", "गंदा Downloads folder"], ["Goal", "files को subfolders में"]]),
      "Course का example: एक गंदा Downloads folder, और agent को files subfolders में organize करनी हैं।", "Downloads", "organize"),
    b("list", dict(items=["list_dir: folder में क्या है", "mk_dir: नया folder", "move_file: file shift"]),
      "इसके लिए तीन tools: list dir से folder देखो, mk dir से नया folder बनाओ, move file से file shift करो।", "tools", "folder"),
    b("flow", dict(nodes=["LLM: list_dir चलाओ", "Harness चलाता है", "File list वापस", "LLM: mk_dir"]),
      "LLM बोलता है list dir चलाओ। Harness tool चलाता है, result वापस देता है, और LLM अगला step चुनता है।", "Harness", "result"),
    b("card", dict(icon="check", title="Loop कब रुकता है", rows=[["जब", "LLM कहे काम पूरा"], ["तब", "user को final जवाब"]]),
      "ये loop तब तक चलता है जब तक LLM ना कहे कि काम पूरा, फिर user को final जवाब जाता है।", "loop", "पूरा"),
    b("versus", dict(bad="हर step आप hard-code करो", good="LLM अगला step खुद चुने"),
      "फर्क समझो: normal script में हर step आप लिखते हो। Agent में LLM अगला step खुद चुनता है।", "script", "खुद"),

    CH(3, "Guardrails", "Chapter तीन: guardrails, यानी safety।", ["guardrails"], "guardrails"),
    b("versus", dict(bad="Agent को पूरी छूट", good="Agent + guardrails"),
      "जो agent files move कर सकता है, वो गलत file भी छू सकता है। इसीलिए guardrails ज़रूरी हैं।", "guardrails", "गलत"),
    b("card", dict(icon="lock", title="Guardrail 1", rows=[["Block", "sensitive files पढ़ना"]]),
      "पहला guardrail: sensitive files को पढ़ना ही block कर दो।", "block", "sensitive"),
    b("card", dict(icon="key", title="Guardrail 2", rows=[["Redact", "API keys"], ["कब", "LLM देखे उससे पहले"]]),
      "दूसरा: API keys को LLM तक पहुँचने से पहले ही redact कर दो, यानी छुपा दो।", "keys", "redact"),
    b("card", dict(icon="users", title="Guardrail 3", rows=[["Approval", "confidential file move से पहले"], ["कौन", "इंसान, यानी आप"]]),
      "तीसरा: confidential file move करने से पहले agent आपसे approval माँगे।", "approval", "confidential"),
    b("versus", dict(bad="Prompt में लिखा: 'keys मत देखो'", good="Code में block: LLM तक पहुँचे ही नहीं"),
      "ध्यान दो: ये rules prompt में request नहीं, harness के code में लगते हैं। Code वाला rule ज़्यादा भरोसेमंद है।", "code", "prompt"),

    CH(4, "Memory", "Chapter चार: memory।", ["memory"], "memory"),
    b("card", dict(icon="bookmark", title="Memory example", rows=[["पहली बार", "पूछो: files कैसे organize करूँ?"], ["अगली बार", "वही preference use"]]),
      "File organizer पहली बार पूछता है कि files कैसे organize करूँ, और अगली बार वही preference याद रखता है।", "पूछता", "याद"),
    b("versus", dict(bad="हर बार वही सवाल", good="एक बार पूछो, याद रखो"),
      "बिना memory, agent हर बार वही सवाल पूछेगा। Memory से user का time बचता है।", "memory", "सवाल"),
    b("card", dict(icon="chart", title="Context compaction", rows=[["Problem", "लंबी बातचीत, context भर जाता है"], ["Course में", "context compaction topic"]]),
      "लंबे काम में context भर जाता है। Course में context compaction भी cover है, यानी पुरानी बातों को छोटा करना।", "context", "compaction"),

    CH(5, "Voice agents से connection", "Chapter पाँच: इसका voice agents से क्या लेना देना।", ["voice"], "voice"),
    b("flow", dict(nodes=["Caller बोलता है", "LLM", "Tool: booking / CRM", "आवाज़ में जवाब"]),
      "Omilabs पर हम जो voice agents बनाते हैं, वो भी यही pattern है: LLM, tools, loop, और rules, बस बीच में आवाज़।", "voice", "pattern"),
    b("duo", dict(a=dict(icon="chat", title="Bolna / ElevenLabs Agents", rows=[["Prompt", "= instructions"], ["Function calls", "= tools"]]),
                  b=dict(icon="lock", title="आपकी settings", rows=[["Limits, transfer", "= guardrails"], ["Call history", "= memory"]]), accentB="#F2542D"),
      "Bolna या ElevenLabs Agents में prompt instructions है, function calls tools हैं, और call settings guardrails जैसी हैं।", "prompt", "tools"),
    b("versus", dict(bad="Voice agent fail = model खराब", good="अक्सर harness की कमी"),
      "इसलिए agent गलत काम करे तो सिर्फ model को blame मत करो। अक्सर tool, rule या memory की कमी होती है।", "blame", "कमी"),

    CH(6, "शुरू कैसे करें", "Chapter छह: आप शुरू कैसे करें।", ["शुरू"], "शुरू"),
    b("card", dict(icon="book", title="Course details", rows=[["Level", "Beginner"], ["Length", "करीब 1 घंटा, 5 video lessons"], ["Extra", "code example + quiz"]]),
      "Course beginner level का है: करीब एक घंटा, पाँच video lessons, एक code example और एक quiz।", "Beginner", "घंटा"),
    b("list", dict(items=["Wrap an LLM with a harness", "Why harness engineering", "Guardrails", "Memory", "Practice build with Andrew"]),
      "Lessons: LLM को harness में wrap करना, क्यों ज़रूरी है, guardrails, memory, और Andrew के साथ practice build।", "Lessons", "practice"),
    b("card", dict(icon="code", title="SDK", rows=[["नाम", "OpenWorker Harness SDK"], ["Type", "open source"], ["Site", "openworker.com"]]),
      "Course में open source OpenWorker Harness SDK use होता है, जिसकी site है openworker dot com।", "OpenWorker", "open"),
    b("card", dict(icon="wallet", title="Price", rows=[["Course page", "price साफ़ नहीं लिखा"], ["Platform", "free trial + paid plan"]]),
      "Price: course page पर इस course का price साफ़ नहीं लिखा। Platform पर free trial और paid plan है, join से पहले check करो।", "price", "check"),
    b("flow", dict(nodes=["1 task चुनो", "2-3 tools", "Loop", "1 guardrail", "Test"]),
      "मेरी सलाह: एक छोटा task चुनो, दो तीन tools दो, loop बनाओ, एक guardrail लगाओ, और test करो।", "task", "guardrail"),

    CH(7, "गलतियाँ", "Chapter सात: तीन गलतियाँ।", ["गलतियाँ"], "गलतियाँ"),
    b("versus", dict(bad="पहले दिन 20 tools", good="2-3 tools से शुरुआत"),
      "पहली गलती: पहले ही दिन बीस tools दे देना। LLM confuse होगा, दो तीन से शुरू करो।", "tools", "confuse"),
    b("versus", dict(bad="Delete / move बिना approval", good="खतरनाक action पर approval"),
      "दूसरी गलती: delete या move जैसे खतरनाक actions बिना approval के। इंसान को loop में रखो।", "approval", "खतरनाक"),
    b("versus", dict(bad="Keys और passwords LLM को दिखाना", good="LLM से पहले redact"),
      "तीसरी गलती: API keys और passwords सीधे LLM को दिखाना। हमेशा पहले redact करो।", "redact", "keys"),

    CH(8, "Verdict", "आखिरी chapter: किसके लिए क्या।", ["verdict"], "verdict"),
    b("verdict", dict(items=[dict(who="Student", when="Course से concept + file organizer"), dict(who="Creator", when="छोटा personal agent, 2-3 tools"),
                             dict(who="Business", when="Voice agent में guardrails + approval")]),
      "Student course से concept सीखो। Creator छोटा personal agent बनाओ। Business अपने voice agent में guardrails और approval पक्के करो।", "Student", "Business"),
    b("list", dict(items=["Harness = LLM के चारों तरफ code", "Loop + tools = actions", "Guardrails code में", "Memory = कम सवाल"]),
      "Recap: harness LLM के चारों तरफ का code है, loop और tools से actions, guardrails code में, और memory से कम सवाल।", "Recap", "harness"),
    B("CTA", "cta", dict(title="Comment करो", follow="Omilabs"),
      "आप अपना पहला agent किस काम के लिए बनाओगे? Comment करो, और AI tools Hinglish में समझने के लिए Omilabs subscribe करो।", ["Comment", "subscribe"], "Comment"),
    ],
    thumb=dict(a="Agent Harness", b="", top="AI AGENTS", hook="LLM CAN NOT ACT", accent=ACC, colorA="#111111"),
)

SHORTS = {}
SHORTS["ah001"] = ("AGENT HARNESS", ACC, "Why Your AI Agent Talks But Never Acts", "AI Agent", [
  b("hook", dict(problem="AI agent kaam nahi karta?", brand="Agent Harness", pill="FIX", stat="Loop", sub="+ tools"),
    "आपका AI agent सिर्फ बातें करता है, कोई काम नहीं करता?", "काम", "agent"),
  b("versus", dict(bad="LLM अकेला = सिर्फ text", good="LLM + harness = actions"),
    "क्योंकि LLM अकेला सिर्फ text देता है। उसे harness चाहिए।", "harness", "text"),
  b("card", dict(icon="cpu", title="Harness", rows=[["क्या", "LLM के चारों तरफ code"], ["काम", "loop में call + tools"]]),
    "Harness वो code है जो LLM को loop में call करता है।", "code", "loop"),
  b("flow", dict(nodes=["LLM: tool चलाओ", "Code चलाता है", "Result वापस"]),
    "LLM बोलता है कौन सा tool, आपका code चलाता है, result वापस।", "tool", "result"),
  b("list", dict(items=["list_dir", "mk_dir", "move_file"]),
    "File organizer के लिए बस तीन tools: list, make dir, move।", "तीन", "tools"),
  b("card", dict(icon="book", title="Source", rows=[["Course", "Agent Harness Engineering"], ["By", "DeepLearning.AI"]]),
    "तो agent बातें ही क्यों करता है? Tools और loop दो, काम करेगा।", "Tools", "loop"),
])
SHORTS["ah002"] = ("AGENT HARNESS", ACC, "AI Agent Touched the Wrong File? Add Guardrails", "AI Agent", [
  b("hook", dict(problem="Agent ne galat file chhui?", brand="Guardrails", pill="SAFETY", stat="3", sub="rules"),
    "AI agent ने गलत file छू दी, या API key देख ली?", "गलत", "key"),
  b("card", dict(icon="lock", title="Rule 1", rows=[["Block", "sensitive files पढ़ना"]]),
    "Rule एक: sensitive files पढ़ना code में block करो।", "block", "sensitive"),
  b("card", dict(icon="key", title="Rule 2", rows=[["Redact", "API keys, LLM से पहले"]]),
    "Rule दो: API keys LLM तक पहुँचने से पहले redact करो।", "redact", "keys"),
  b("card", dict(icon="users", title="Rule 3", rows=[["Approval", "confidential file move से पहले"]]),
    "Rule तीन: confidential file move से पहले आपसे approval।", "approval", "confidential"),
  b("versus", dict(bad="Prompt में 'please मत करो'", good="Harness code में block"),
    "Prompt में please लिखना काफी नहीं, rule harness के code में लगाओ।", "code", "Prompt"),
  b("card", dict(icon="book", title="Source", rows=[["Course", "Agent Harness Engineering"], ["Example", "file organizer agent"]]),
    "तीन rules, और agent फिर कभी गलत file नहीं छुएगा।", "rules", "गलत"),
])
SHORTS["g6001"] = ("GPT-6.2", "#10A37F", "GPT-6.2 Astra vs Sol: 4x Price Difference", "GPT-6.2", [
  b("hook", dict(problem="Astra ya Sol, kaun?", brand="GPT-6.2", pill="API PRICE", stat="4x", sub="price gap"),
    "GPT-6.2 Astra या Sol, कौन सा लो? गलत चुना तो चार गुना bill।", "चार", "bill"),
  b("table", dict(title="Per 1M tokens (Standard API)", cols=["Astra", "Sol"], rows=[
      dict(k="Input", v=["$8", "$2"], win=1), dict(k="Output", v=["$40", "$10"], win=1)]),
    "Astra: input आठ dollar, output चालीस। Sol: दो और दस। Per million tokens।", "Astra", "Sol"),
  b("stat", dict(value="~₹3,400", label="Astra output, 1M tokens (approx, ₹85/$)"),
    "रुपयों में Astra output करीब चौंतीस सौ, Sol करीब साढ़े आठ सौ।", "रुपयों", "Sol"),
  b("duo", dict(a=dict(icon="star", title="Astra", rows=[["OpenAI", "most demanding tasks"]]),
                b=dict(icon="bolt", title="Sol", rows=[["OpenAI", "complex work, lower cost"]]), accentB="#F2542D"),
    "OpenAI के हिसाब से Astra सबसे मुश्किल काम के लिए, Sol कम cost पर complex काम।", "Astra", "Sol"),
  b("card", dict(icon="wallet", title="Bill बचाओ", rows=[["Cached input", "Astra $0.40, Sol $0.10"], ["Reasoning", "medium से शुरू"]]),
    "Cached input सस्ता है, और reasoning medium से शुरू करो।", "Cached", "medium"),
  b("card", dict(icon="check", title="Source", rows=[["OpenAI", "API pricing page, 5 Dec 2026"]]),
    "पहले Sol पर test करो, फिर सोचो, Astra या Sol?", "Sol", "Astra"),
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
    for vid, (series, acc, title, kw, beats) in SHORTS.items():
        spec = dict(id=vid, series=series, title=title, search_kw=kw, voice="hi-IN-MadhurNeural", rate="+8%",
                    accent=acc, watermark="omilabs", music="ELEVENLABS V4", rules="v3", beats=beats)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in beats) / Q.CHARS_PER_SEC
        print(vid, len(beats), "beats ~%.0f s" % est, "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return bad


if __name__ == "__main__":
    sys.exit(1 if write(os.path.dirname(os.path.abspath(__file__))) else 0)
