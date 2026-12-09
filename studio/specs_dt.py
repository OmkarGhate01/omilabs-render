# ChatGPT dots explainer (av18, Hinglish long) + English Shorts dt001e, dt002e, dt003e.
# Made by the every-2-days Omilabs routine, 9 Dec 2026. Rules v3/v4 + viral audit (4 Dec) + English Shorts (8 Dec).
# Facts ONLY from (read 9 Dec 2026):
#   openai.com/index/introducing-dots (29 Sep 2026): always-on agents, each with its own cloud computer + browser, learns from
#     feedback, works toward goals 24/7. First rollout: Pro + Business Premium in eligible markets; Enterprise/Edu beta via admin.
#     "Your first dot is included ... at no extra cost". Conversations with the dot do NOT count toward ChatGPT usage limits;
#     tasks it starts in Codex / ChatGPT Work count as usual. Setup: create the first dot in the ChatGPT desktop app or desktop
#     browser, connect apps, let it introduce itself; after setup message it from the mobile app. Channels: ChatGPT, Slack, Teams,
#     voice calls. Custom Rules: allow / require approval / block actions. Activity View. Sensitive tasks (e.g. changing a
#     password) always stay with the user. "Dots can still make mistakes, so always review consequential work."
#     Update 3 Nov 2026: GPT-6.1 Terra added to the models that power dots.
#   openai.com/index/bringing-dots-to-more-people-in-chatgpt (2 Dec 2026): Plus worldwide; available globally on Plus, Pro,
#     Business Standard, Business Premium; enabled by default on Enterprise; expansion to EEA, UK, Switzerland. Included with
#     Plus, Pro, Business "with temporarily extended usage". Enterprise: no additional charge through 13 Jan 2027, billing from
#     14 Jan 2027. Wallet checkout: Plus + Pro in the U.S. only, each purchase needs approval. Text (iMessage/RCS): eligible Pro.
#     10,000+ plugins; partners incl. OpenTable, Instacart, DoorDash, Walmart, Best Buy, Figma, HubSpot, Atlassian.
#     Examples: internet bill increase + better deal, price-match/refund after a TV price drop (with approval), apartment
#     hunting, overnight lead research, follow-ups, weekday morning brief; business: engineers triage bugs + update Linear,
#     finance flags budget discrepancies. Privacy: uninstall plugins, set instructions, approve an email before sending;
#     new dots Privacy Center.
#   NOT stated on these pages: Free / Go plan access, number-of-dots cap, daily run limits, Hindi support, India-specific list,
#     separate price. The video says so instead of guessing. No plan prices in Rs/$ are quoted (pricing page not verified).
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from specs_long import B, CH

ACC = "#10A37F"
VOICE_EN = "en-US-AndrewNeural"


def b(v, d, say, *hl):
    return B(v.upper(), v, d, say, hl, hl[0] if hl else "")


LONG = {}
LONG["av18"] = dict(
    series="CHATGPT DOTS", music="KLING 4.0", search_kw="ChatGPT Dots",
    title="ChatGPT Dots Explained: AI Agent That Works 24/7",
    when="2026-12-19T13:30:00Z",
    beats=[
    b("hook", dict(problem="Roz ke kaam khud kyon karo?", brand="ChatGPT dots", pill="NEW AGENT", stat="24/7", sub="always on"),
      "रोज़ के bills, follow ups, research, सब खुद क्यों करो? ChatGPT का नया dot ये चौबीस घंटे करता है।", "dot", "चौबीस"),
    b("versus", dict(bad="Chat: आप पूछो, तब जवाब", good="Dot: खुद काम करता रहता है"),
      "सीधा जवाब: dot एक always on agent है। Normal chat आपके पूछने पर चलता है, dot पीछे से काम करता रहता है।", "always", "पीछे"),
    b("card", dict(icon="star", title="2 Dec 2026", rows=[["Dots अब", "ChatGPT Plus पर भी"], ["Pehle", "सिर्फ Pro + Business Premium"]]),
      "दो December से dots ChatGPT Plus पर भी आ गए। पहले ये सिर्फ Pro और Business Premium में थे।", "Plus", "Pro"),
    b("list", dict(items=["Dot क्या है", "क्या कर सकता है", "Price", "कैसे बनाएँ", "Control और safety", "Limits", "Verdict"]),
      "आज सात चीज़ें: dot क्या है, क्या कर सकता है, price, कैसे बनाएँ, control, limits, और verdict।", "सात", "verdict"),

    CH(1, "Dot क्या है", "Chapter एक: dot असल में है क्या।", ["dot"], "dot"),
    b("card", dict(icon="cpu", title="एक dot", rows=[["अपना", "cloud computer + browser"], ["सीखता है", "आपके feedback से"], ["काम", "goals की तरफ, 24/7"]]),
      "OpenAI के हिसाब से हर dot का अपना cloud computer और browser होता है, ये feedback से सीखता है, और goal पर लगातार काम करता है।", "computer", "feedback"),
    b("versus", dict(bad="हर बार नया prompt", good="एक बार goal, dot याद रखता है"),
      "फर्क ये है: chat में हर बार नया prompt देना पड़ता है। Dot को एक बार goal बताओ, वो आगे बढ़ता रहता है।", "goal", "आगे"),
    b("card", dict(icon="cpu", title="Model", rows=[["3 Nov 2026 update", "GPT-6.1 Terra भी dots में"]]),
      "तीन November के update में GPT छह point एक Terra भी उन models में जुड़ा जो dots चलाते हैं।", "Terra", "models"),
    b("flow", dict(nodes=["ChatGPT", "Slack", "Teams", "Voice call"]),
      "Dot से आप ChatGPT में, Slack में, Teams में बात कर सकते हो, और voice call भी।", "Slack", "voice"),

    CH(2, "क्या कर सकता है", "Chapter दो: dot असल में क्या काम कर सकता है।", ["काम"], "काम"),
    b("stat", dict(value="10,000+", label="Plugins in the dots directory"),
      "Plugins से dot दस हज़ार से ज़्यादा apps से जुड़ सकता है, जैसे HubSpot, Figma, Atlassian।", "हज़ार", "apps"),
    b("list", dict(items=["Internet bill बढ़ा? Better deal ढूँढो", "TV सस्ता हुआ? Price-match / refund", "Flat ढूँढना", "हर सुबह का brief"]),
      "OpenAI के examples: internet bill बढ़ा तो better deal, TV का price गिरा तो refund या price match, flat ढूँढना, और सुबह का brief।", "bill", "brief"),
    b("list", dict(items=["रात भर lead research", "Follow-up track + draft", "Website + launch video"]),
      "Creators और freelancers के लिए: रात भर lead research, follow ups track करके draft करना, website और launch video बनाना।", "lead", "follow"),
    b("card", dict(icon="users", title="Business examples", rows=[["Engineers", "bugs triage + Linear update"], ["Finance", "budget गड़बड़ी flag"], ["Leaders", "meeting prep"]]),
      "Business में: engineers bugs triage करके Linear update करवाते हैं, finance team budget की गड़बड़ी पकड़ती है।", "Linear", "budget"),
    b("versus", dict(bad="Dot सब कुछ बिना पूछे कर देगा", good="बड़े काम पर आपकी approval"),
      "पर ध्यान दो: refund या purchase जैसे काम पर OpenAI approval माँगने की बात करता है। Dot सब कुछ बिना पूछे नहीं करता।", "approval", "पूछे"),

    CH(3, "Price", "Chapter तीन: price, सबसे ज़रूरी सवाल।", ["price"], "price"),
    b("table", dict(title="Dots किस plan में (OpenAI, 2 Dec)", cols=["Dots", "Note"], rows=[
        {"k": "Plus", "v": ["हाँ", "worldwide"], "win": 0}, {"k": "Pro", "v": ["हाँ", "+ text"], "win": 0},
        {"k": "Business", "v": ["हाँ", "Standard + Premium"], "win": 0}, {"k": "Enterprise", "v": ["default on", "बिल 14 Jan से"], "win": 0}]),
      "Dots अब Plus, Pro, Business Standard और Business Premium पर हैं, और Enterprise पर default on।", "Plus", "Enterprise"),
    b("card", dict(icon="wallet", title="Extra पैसा?", rows=[["Plus / Pro / Business", "plan में included"], ["Usage", "अभी temporarily extended"]]),
      "अलग से कोई price नहीं लिखा। Dots इन plans में included हैं, और अभी usage temporarily बढ़ाया गया है।", "included", "temporarily"),
    b("card", dict(icon="warning", title="Enterprise", rows=[["13 Jan 2027 तक", "कोई extra charge नहीं"], ["14 Jan 2027 से", "billing शुरू"]]),
      "Enterprise के लिए तेरह January दो हज़ार सत्ताईस तक free, और चौदह January से billing शुरू।", "तेरह", "billing"),
    b("versus", dict(bad="Dot से बात = chat limit खत्म", good="Dot से बात limit में नहीं गिनी जाती"),
      "अच्छी बात: dot से बातचीत ChatGPT की usage limit में नहीं गिनी जाती।", "limit", "नहीं"),
    b("card", dict(icon="warning", title="पर ये गिना जाता है", rows=[["Dot ने शुरू किया Codex task", "usage में गिना"], ["ChatGPT Work task", "usage में गिना"]]),
      "पर dot अगर Codex या ChatGPT Work में task शुरू करे, तो वो normal usage में गिना जाता है।", "Codex", "गिना"),
    b("card", dict(icon="key", title="Free / Go plan?", rows=[["OpenAI page", "कोई ज़िक्र नहीं"], ["मतलब", "अभी paid plans पर"]]),
      "Free और Go plan का OpenAI के page पर कोई ज़िक्र नहीं। तो अभी ये paid plans की चीज़ है।", "Free", "paid"),

    CH(4, "कैसे बनाएँ", "Chapter चार: अपना पहला dot कैसे बनाएँ।", ["बनाएँ"], "बनाएँ"),
    b("flow", dict(nodes=["Desktop app / browser", "Dot बनाओ", "Apps connect", "Dot intro देगा", "Mobile से message"]),
      "Steps: ChatGPT desktop app या desktop browser में dot बनाओ, apps connect करो, dot अपना intro देगा, फिर mobile से message करो।", "desktop", "mobile"),
    b("versus", dict(bad="Phone से पहला dot", good="पहला setup desktop पर"),
      "ध्यान रहे, पहला setup desktop पर होता है। Mobile app setup के बाद message करने के लिए है।", "desktop", "Mobile"),
    b("card", dict(icon="star", title="पहला goal ऐसा दो", rows=[["छोटा", "एक काम, साफ result"], ["Example", "हर सुबह 8 बजे मेरा brief"]]),
      "मेरी सलाह: पहला goal छोटा और साफ दो, जैसे हर सुबह आठ बजे मेरा brief भेजो।", "छोटा", "brief"),
    b("card", dict(icon="key", title="Plugins कम रखो", rows=[["शुरू में", "सिर्फ ज़रूरी apps"], ["बाद में", "ज़रूरत पर जोड़ो"]]),
      "और शुरू में सिर्फ ज़रूरी apps connect करो। Plugins बाद में जोड़ सकते हो, और हटा भी सकते हो।", "ज़रूरी", "हटा"),

    CH(5, "Control और safety", "Chapter पाँच: control, जो सबसे ज़रूरी है।", ["control"], "control"),
    b("table", dict(title="Custom Rules", cols=["Action"], rows=[
        {"k": "Allow", "v": ["dot खुद कर ले"], "win": 0}, {"k": "Require approval", "v": ["पहले आपसे पूछे"], "win": 0},
        {"k": "Block", "v": ["कभी न करे"], "win": 0}]),
      "Custom Rules से हर action को allow, approval required, या block कर सकते हो।", "Rules", "block"),
    b("card", dict(icon="chart", title="Activity View", rows=[["दिखाता है", "dot ने पीछे क्या किया"]]),
      "Activity View में दिखता है कि dot ने background में क्या क्या किया।", "Activity", "background"),
    b("card", dict(icon="lock", title="हमेशा आपके हाथ में", rows=[["Password बदलना", "सिर्फ आप"], ["Email भेजना", "approve करने का option"]]),
      "Password बदलने जैसे sensitive काम हमेशा आपके पास रहते हैं, और email भेजने से पहले approve करने का option है।", "Password", "approve"),
    b("versus", dict(bad="Dot का काम = पक्का सही", good="ज़रूरी काम खुद review करो"),
      "OpenAI खुद कहता है dots गलती कर सकते हैं, तो ज़रूरी काम हमेशा review करो।", "गलती", "review"),

    CH(6, "Limits", "Chapter छह: limits, जो जानना ज़रूरी है।", ["limits"], "limits"),
    b("card", dict(icon="wallet", title="Wallet से खरीदारी", rows=[["कहाँ", "सिर्फ U.S."], ["कौन", "Plus + Pro"], ["हर purchase", "approval ज़रूरी"]]),
      "ChatGPT Wallet से checkout अभी सिर्फ U.S. में Plus और Pro users के लिए है, और हर purchase पर approval।", "Wallet", "U.S."),
    b("card", dict(icon="users", title="Text से बात", rows=[["iMessage / RCS", "eligible Pro users"]]),
      "Dot को text message से बात करना सिर्फ eligible Pro users के लिए है।", "text", "Pro"),
    b("list", dict(items=["कितने dots: page पर नहीं", "रोज़ की limit: नहीं लिखी", "Hindi support: नहीं लिखा", "Free / Go: ज़िक्र नहीं"]),
      "और ये बातें page पर नहीं लिखीं: कितने dots बना सकते हो, रोज़ की limit, और Hindi support। Try करके देखो।", "नहीं", "Hindi"),

    CH(7, "Verdict", "आखिरी chapter: किसके लिए क्या।", ["verdict"], "verdict"),
    b("verdict", dict(items=[dict(who="Student", when="Plus हो तो daily brief + study reminders"), dict(who="Creator", when="रात भर research + follow-ups"),
                             dict(who="Business", when="Enterprise पर 13 Jan तक free trial जैसा")]),
      "Student के पास Plus है तो daily brief से शुरू करो। Creator research और follow ups दो। Business Enterprise पर तेरह January तक बिना extra charge test करो।", "Student", "Business"),
    b("list", dict(items=["Always-on agent, अपना cloud computer", "Plus, Pro, Business में included", "Custom Rules से control", "ज़रूरी काम review करो"]),
      "Recap: dot एक always on agent है, Plus, Pro और Business में included, Custom Rules से control, और ज़रूरी काम review करो।", "Recap", "review"),
    B("CTA", "cta", dict(title="Comment करो", follow="Omilabs"),
      "आप अपने dot को पहला कौन सा काम दोगे? Comment करो, और AI tools Hinglish में समझने के लिए Omilabs subscribe करो।", ["Comment", "subscribe"], "Comment"),
    ],
    thumb=dict(a="ChatGPT dots", b="", top="OPENAI NEW", hook="WORKS WHILE YOU SLEEP", accent=ACC, colorA="#111111"),
)

# English Shorts (Omkar, 8 Dec). Formats vary: big-stat, myth-vs-fact, step flow.
SHORTS = {}
SHORTS["dt001e"] = ("CHATGPT DOTS", ACC, "ChatGPT Dots: The AI Agent That Never Stops", "ChatGPT Dots", [
  b("hook", dict(problem="Still doing every task yourself?", brand="ChatGPT dots", pill="NEW", stat="24/7", sub="always on"),
    "Still doing every boring task yourself? ChatGPT dots work around the clock.", "boring", "dots"),
  b("versus", dict(bad="Chat: answers when you ask", good="Dot: keeps working on your goal"),
    "A chat answers when you ask. A dot keeps working toward your goal.", "chat", "goal"),
  b("card", dict(icon="cpu", title="Each dot gets", rows=[["Its own", "cloud computer + browser"], ["Learns", "from your feedback"]]),
    "Each dot has its own cloud computer and browser, and learns from feedback.", "computer", "learns"),
  b("stat", dict(value="10,000+", label="Plugins it can connect"),
    "It connects to over ten thousand plugins.", "ten", "plugins"),
  b("list", dict(items=["Find a better internet deal", "Price-match after a drop", "Morning brief"]),
    "Find a better internet deal, ask for a price match, send a morning brief.", "deal", "brief"),
  b("card", dict(icon="check", title="Source", rows=[["OpenAI", "Introducing dots, 2 Dec update"]]),
    "So why are you still doing every boring task yourself?", "boring", "yourself"),
])
SHORTS["dt002e"] = ("CHATGPT DOTS", ACC, "ChatGPT Dots Price: Do You Need Pro?", "ChatGPT Dots", [
  b("hook", dict(problem="Need Pro for dots?", brand="ChatGPT dots", pill="PRICE", stat="Plus", sub="now included"),
    "Do you need ChatGPT Pro to get dots? Not anymore.", "Pro", "dots"),
  b("card", dict(icon="star", title="Since 2 Dec 2026", rows=[["Plus", "worldwide"], ["Pro", "yes"], ["Business", "Standard + Premium"]]),
    "Since December second, dots are on Plus worldwide, Pro, and Business.", "Plus", "Business"),
  b("stat", dict(value="$0", label="Extra fee listed for dots"),
    "There is no separate price. Dots are included in the plan.", "included", "price"),
  b("versus", dict(bad="Talking to a dot uses your chat limit", good="Dot chats don't count toward limits"),
    "And chatting with your dot does not count toward your usage limits.", "limits", "not"),
  b("card", dict(icon="warning", title="But", rows=[["Codex tasks it starts", "count as usual"], ["Free / Go", "not mentioned"]]),
    "But Codex tasks it starts do count. Free and Go aren't mentioned.", "Codex", "Free"),
  b("card", dict(icon="check", title="Source", rows=[["OpenAI", "openai.com, 2 Dec 2026"]]),
    "So, do you still think you need Pro to get dots?", "Pro", "dots"),
])
SHORTS["dt003e"] = ("CHATGPT DOTS", ACC, "Stop ChatGPT Dots Acting Without Asking", "ChatGPT Dots", [
  b("hook", dict(problem="AI agent acting without asking?", brand="ChatGPT dots", pill="FIX", stat="3", sub="rule types"),
    "Scared your ChatGPT dot will act without asking? Fix it in rules.", "Scared", "rules"),
  b("flow", dict(nodes=["Your dot", "Custom Rules", "Pick an action"]),
    "Open your dot's Custom Rules and pick an action.", "Custom", "action"),
  b("list", dict(items=["Allow", "Require approval", "Block"]),
    "Set it to allow, require approval, or block.", "approval", "block"),
  b("card", dict(icon="lock", title="Always yours", rows=[["Changing passwords", "stays with you"], ["Emails", "approve before send"]]),
    "Password changes always stay with you. Approve emails before they go.", "Password", "Approve"),
  b("card", dict(icon="chart", title="Activity View", rows=[["Shows", "what it did in the background"]]),
    "Activity View shows everything it did in the background.", "Activity", "background"),
  b("versus", dict(bad="Trust every result", good="Review important work"),
    "Dots can make mistakes. So is yours set to ask first?", "mistakes", "ask"),
])


def write(root):
    sys.path.insert(0, os.path.join(root, "scripts"))
    import qa_rules as Q
    bad = 0
    for vid, sp in LONG.items():
        sp = dict(sp); music = sp.pop("music"); sp.pop("when", None)
        spec = dict(id=vid, format="long", voice="hi-IN-MadhurNeural", rate="+0%", accent=ACC, watermark="omilabs", music=music, rules="v3", **sp)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in spec["beats"]) / 13.0
        print(vid, len(spec["beats"]), "beats ~%.1f min" % (est / 60), "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for vid, (series, acc, title, kw, beats) in SHORTS.items():
        spec = dict(id=vid, series=series, title=title, search_kw=kw, voice=VOICE_EN, rate="+8%", lang="en",
                    accent=acc, watermark="omilabs", music="KLING 4.0", rules="v3", beats=beats)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in beats) / Q.CHARS_PER_SEC
        print(vid, len(beats), "beats ~%.0f s" % est, "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return bad


if __name__ == "__main__":
    sys.exit(1 if write(os.path.dirname(os.path.abspath(__file__))) else 0)
