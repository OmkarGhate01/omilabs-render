# ChatGPT dots explainer (av18e, English long; was av18 Hinglish) + English Shorts dt001e, dt002e, dt003e.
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
# 9 Dec 2026 (Omkar): "don't use Hindi text, stay in English only" -> av18 remade fully in English as av18e
# (English narration en-US-AndrewNeural, English on-screen text). The Hinglish av18 render is not used.
LONG["av18e"] = dict(
    series="CHATGPT DOTS", music="KLING 4.0", search_kw="ChatGPT Dots", lang="en",
    title="ChatGPT Dots: Always-On AI Agent Explained",
    when="2026-12-19T13:30:00Z",
    beats=[
    b("hook", dict(problem="Still doing every task yourself?", brand="ChatGPT dots", pill="NEW AGENT", stat="24/7", sub="always on"),
      "Bills, follow-ups, research. Why are you still doing all of it yourself? ChatGPT's new dots work around the clock.", "dots", "clock"),
    b("versus", dict(bad="Chat: answers only when you ask", good="Dot: keeps working in the background"),
      "Here is the short answer. A dot is an always-on agent. A normal chat waits for you. A dot keeps working in the background.", "always-on", "background"),
    b("card", dict(icon="star", title="2 Dec 2026", rows=[["Dots now on", "ChatGPT Plus too"], ["Before", "Pro + Business Premium only"]]),
      "Since December second, dots are on ChatGPT Plus. Before that, they were only on Pro and Business Premium.", "Plus", "Pro"),
    b("list", dict(items=["What a dot is", "What it can do", "Price", "How to set one up", "Control and safety", "Limits", "Verdict"]),
      "Today, seven things: what a dot is, what it can do, the price, setup, control, limits, and my verdict.", "seven", "verdict"),

    CH(1, "What a dot is", "Chapter one. What exactly is a dot?", ["dot"], "dot"),
    b("card", dict(icon="cpu", title="Each dot has", rows=[["Its own", "cloud computer + browser"], ["Learns", "from your feedback"], ["Works", "toward goals, 24/7"]]),
      "According to OpenAI, every dot has its own cloud computer and browser. It learns from your feedback and works toward your goals around the clock.", "computer", "feedback"),
    b("versus", dict(bad="A new prompt every time", good="Set a goal once, the dot keeps going"),
      "The difference is simple. In a chat, you write a new prompt every time. With a dot, you set a goal once, and it keeps going.", "goal", "going"),
    b("card", dict(icon="cpu", title="Models", rows=[["3 Nov 2026 update", "GPT-6.1 Terra added"]]),
      "In the November third update, GPT six point one Terra was added to the models that power dots.", "Terra", "models"),
    b("flow", dict(nodes=["ChatGPT", "Slack", "Teams", "Voice call"]),
      "You can talk to your dot in ChatGPT, in Slack, in Teams, and even on a voice call.", "Slack", "voice"),

    CH(2, "What it can do", "Chapter two. What can a dot actually do?", ["do"], "do"),
    b("stat", dict(value="10,000+", label="Plugins in the dots directory"),
      "Through plugins, a dot can connect to more than ten thousand apps, like HubSpot, Figma and Atlassian.", "thousand", "apps"),
    b("list", dict(items=["Internet bill went up? Find a better deal", "TV price dropped? Price-match or refund", "Apartment hunting", "A weekday morning brief"]),
      "OpenAI's own examples: a better internet deal when your bill goes up, a refund or price match when a TV gets cheaper, apartment hunting, and a morning brief.", "deal", "brief"),
    b("list", dict(items=["Overnight lead research", "Track and draft follow-ups", "Build a website + launch video"]),
      "For creators and freelancers: lead research overnight, tracking and drafting follow-ups, and building a website with a launch video.", "research", "follow-ups"),
    b("card", dict(icon="users", title="Business examples", rows=[["Engineers", "triage bugs + update Linear"], ["Finance", "flag budget discrepancies"], ["Leaders", "meeting prep"]]),
      "In business, engineers triage bugs and update Linear, and finance teams flag budget discrepancies at month end.", "Linear", "budget"),
    b("versus", dict(bad="The dot does everything without asking", good="Big actions wait for your approval"),
      "But note this. For things like refunds or purchases, OpenAI describes asking for your approval first. A dot does not just do everything silently.", "approval", "silently"),

    CH(3, "Price", "Chapter three. The price, the question everyone asks.", ["price"], "price"),
    b("table", dict(title="Which plans get dots (OpenAI, 2 Dec)", cols=["Dots", "Note"], rows=[
        {"k": "Plus", "v": ["Yes", "worldwide"], "win": 0}, {"k": "Pro", "v": ["Yes", "+ text"], "win": 0},
        {"k": "Business", "v": ["Yes", "Standard + Premium"], "win": 0}, {"k": "Enterprise", "v": ["On by default", "billed from 14 Jan"], "win": 0}]),
      "Dots are now on Plus, Pro, Business Standard and Business Premium, and turned on by default for Enterprise.", "Plus", "Enterprise"),
    b("card", dict(icon="wallet", title="Extra cost?", rows=[["Plus / Pro / Business", "included in the plan"], ["Usage", "temporarily extended"]]),
      "There is no separate price listed. Dots are included in these plans, and usage is temporarily extended right now.", "included", "extended"),
    b("card", dict(icon="warning", title="Enterprise", rows=[["Until 13 Jan 2027", "no additional charge"], ["From 14 Jan 2027", "billing starts"]]),
      "Enterprise customers pay nothing extra until January thirteenth, twenty twenty-seven. Billing starts on January fourteenth.", "thirteenth", "Billing"),
    b("versus", dict(bad="Talking to a dot uses up your chat limit", good="Dot conversations don't count"),
      "Good news: conversations with your dot do not count toward your ChatGPT usage limits.", "limits", "not"),
    b("card", dict(icon="warning", title="But these do count", rows=[["Codex tasks it starts", "normal usage"], ["ChatGPT Work tasks", "normal usage"]]),
      "But if the dot starts a task in Codex or ChatGPT Work, that counts as normal usage.", "Codex", "counts"),
    b("card", dict(icon="key", title="Free or Go plan?", rows=[["OpenAI's pages", "not mentioned"], ["So for now", "paid plans"]]),
      "The Free and Go plans are not mentioned on OpenAI's pages. So for now, this is a paid-plan feature.", "Free", "paid"),

    CH(4, "Set one up", "Chapter four. How to set up your first dot.", ["set"], "set"),
    b("flow", dict(nodes=["Desktop app / browser", "Create the dot", "Connect apps", "It introduces itself", "Message from mobile"]),
      "The steps: create your dot in the ChatGPT desktop app or a desktop browser, connect your apps, let it introduce itself, then message it from your phone.", "desktop", "phone"),
    b("versus", dict(bad="First setup on your phone", good="First setup on desktop"),
      "Remember, the first setup happens on desktop. The mobile app is for messaging after that.", "desktop", "mobile"),
    b("card", dict(icon="star", title="Give it a small first goal", rows=[["Small", "one task, clear result"], ["Example", "my brief every day at 8 AM"]]),
      "My advice: make the first goal small and clear, like send me a brief every morning at eight.", "small", "brief"),
    b("card", dict(icon="key", title="Keep plugins minimal", rows=[["At first", "only the apps you need"], ["Later", "add more when needed"]]),
      "And connect only the apps you need at first. You can add plugins later, and uninstall them too.", "need", "uninstall"),

    CH(5, "Control and safety", "Chapter five. Control, the most important part.", ["Control"], "Control"),
    b("table", dict(title="Custom Rules", cols=["Action"], rows=[
        {"k": "Allow", "v": ["the dot just does it"], "win": 0}, {"k": "Require approval", "v": ["it asks you first"], "win": 0},
        {"k": "Block", "v": ["it never does it"], "win": 0}]),
      "With Custom Rules, you can set each action to allow, require approval, or block.", "Rules", "block"),
    b("card", dict(icon="chart", title="Activity View", rows=[["Shows", "what the dot did in the background"]]),
      "Activity View shows you everything the dot did in the background.", "Activity", "background"),
    b("card", dict(icon="lock", title="Always in your hands", rows=[["Changing a password", "only you"], ["Sending an email", "option to approve first"]]),
      "Sensitive tasks like changing a password always stay with you, and you can approve an email before it is sent.", "password", "approve"),
    b("versus", dict(bad="The dot's work is always right", good="Review important work yourself"),
      "OpenAI itself says dots can still make mistakes. So always review important work.", "mistakes", "review"),

    CH(6, "Limits", "Chapter six. The limits you should know.", ["limits"], "limits"),
    b("card", dict(icon="wallet", title="Buying with Wallet", rows=[["Where", "U.S. only"], ["Who", "Plus + Pro"], ["Every purchase", "needs approval"]]),
      "Checkout with ChatGPT Wallet is only for Plus and Pro users in the U.S., and every purchase needs your approval.", "Wallet", "U.S."),
    b("card", dict(icon="users", title="Texting your dot", rows=[["iMessage / RCS", "eligible Pro users"]]),
      "Texting your dot by message is only for eligible Pro users.", "Texting", "Pro"),
    b("list", dict(items=["How many dots: not stated", "Daily limit: not stated", "Language list: not stated", "Free / Go: not mentioned"]),
      "And these are not stated on the pages: how many dots you can make, the daily limit, and which languages are supported. Test it yourself.", "not", "Test"),

    CH(7, "Verdict", "Last chapter. Who should use it, and how.", ["Verdict"], "Verdict"),
    b("verdict", dict(items=[dict(who="Student", when="On Plus: daily brief + study reminders"), dict(who="Creator", when="Overnight research + follow-ups"),
                             dict(who="Business", when="Enterprise: no extra charge until 13 Jan")]),
      "Students on Plus, start with a daily brief. Creators, hand it research and follow-ups. Businesses on Enterprise, test it before billing starts on January fourteenth.", "Students", "Businesses"),
    b("list", dict(items=["Always-on agent with its own cloud computer", "Included in Plus, Pro and Business", "Controlled with Custom Rules", "Review important work"]),
      "Recap: a dot is an always-on agent, included in Plus, Pro and Business, controlled with Custom Rules. And review anything important.", "Recap", "review"),
    B("CTA", "cta", dict(title="Comment below", follow="Omilabs"),
      "What is the first job you would give your dot? Tell me in the comments, and subscribe to Omilabs for AI tools explained simply.", ["comments", "subscribe"], "comments"),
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
        voice = VOICE_EN if sp.get("lang") == "en" else "hi-IN-MadhurNeural"
        spec = dict(id=vid, format="long", voice=voice, rate="+0%", accent=ACC, watermark="omilabs", music=music, rules="v3", **sp)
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
