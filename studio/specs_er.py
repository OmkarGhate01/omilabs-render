# Amazon Ergo explainer (av17) + Shorts er001, er002 (Amazon Ergo) + ma001 (Claude Managed Agents on Amazon Bedrock).
# Made by the every-2-days Omilabs routine, 7 Dec 2026. Rules v3/v4 + viral audit (4 Dec): answer early, Shorts <=30-40 s, no outro.
# Facts ONLY from (read 7 Dec 2026):
#   aws.amazon.com/products/ergo (page updated 2 Dec 2026): open weight model for software engineering + agentic workflows,
#     1.1T total params MoE, 55B active per token, 1M context, 128K max output, Bedrock $1 in / $0.03 cached / $3 out per 1M,
#     400 output tok/s on Bedrock, Turbo mode (limited preview) 2,200 tok/s, weights on Hugging Face (amazon-fmr/ergo),
#     Amazon Ergo Open-Weights License: commercial use allowed (licence + AUP); separate agreement only for Model-as-a-Service
#     offerings when you + affiliates have > US$20M gross revenue in 12 months. Works with Claude Code, OpenAI Codex, OpenCode, Kiro.
#     Benchmarks = Amazon's own claim (first among US open weight models on 7 coding benchmarks, first among all compared on 4 of 7).
#     Bedrock: zero data retention, not used for training, IP indemnification. Fine-tuning on SageMaker AI. Languages / Hindi NOT stated.
#   developers.openai.com/api/docs/pricing (checked 5 Dec 2026): gpt-6.2-sol $2 in / $10 out, gpt-6.2-astra $8 / $40 per 1M.
#   claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock (2 Dec 2026): public preview, AWS operates it,
#     prompts/outputs/agent memory/session history stay within AWS, tools run in AgentCore Runtime sandboxes in your own AWS account
#     (one container per session), IAM + CloudTrail + encryption at rest included, no additional charge (pay Bedrock model usage +
#     AWS resources), self-hosted Managed Agents in private beta, Above Security: 41% lower model cost (customer claim).
#   INR shown as approx at ~Rs 85/$ (labelled "approx").
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from specs_long import B, CH

ACC = "#FF9900"
CLA = "#D97757"


def b(v, d, say, *hl):
    return B(v.upper(), v, d, say, hl, hl[0] if hl else "")


LONG = {}
LONG["av17"] = dict(
    series="AMAZON ERGO", music="ELEVENLABS V4", search_kw="Amazon Ergo",
    title="Amazon Ergo Explained: 1.1T Open AI Model",
    when="2026-12-15T13:30:00Z",
    beats=[
    b("hook", dict(problem="Coding AI ka bill zyada?", brand="Amazon Ergo", pill="NEW MODEL", stat="$3", sub="per 1M output"),
      "Coding AI का bill ज़्यादा आ रहा है? Amazon का नया Ergo output के तीन dollar per million लेता है।", "Ergo", "तीन"),
    b("versus", dict(bad="बंद model: सिर्फ API से", good="Ergo: weights download भी, API भी"),
      "सीधा जवाब: Ergo एक open weight model है। Weights free में download करो, या Amazon Bedrock पर API से चलाओ।", "open", "download"),
    b("card", dict(icon="code", title="Ergo किस काम का", rows=[["Focus", "software engineering"], ["और", "agentic workflows"]]),
      "Amazon के हिसाब से ये software engineering और agentic workflows के लिए बना है, यानी code लिखना और agents चलाना।", "software", "agents"),
    b("list", dict(items=["Ergo क्या है", "Size और context", "Price", "Speed", "License", "कैसे use करें", "Limits", "Verdict"]),
      "आज आठ चीज़ें: Ergo क्या है, size, price, speed, license, use कैसे करें, limits, और verdict।", "आठ", "verdict"),

    CH(1, "Ergo क्या है", "Chapter एक: Ergo असल में क्या है।", ["Ergo"], "Ergo"),
    b("card", dict(icon="cpu", title="Amazon Ergo", rows=[["By", "Amazon (AWS)"], ["Type", "open weight model"], ["Page", "aws.amazon.com/products/ergo"]]),
      "Ergo Amazon का frontier open weight model है, जिसका official page दो December को update हुआ।", "Amazon", "open"),
    b("versus", dict(bad="Open weight = पूरी तरह free, कोई rule नहीं", good="Open weight = weights मिलते हैं, license के rules के साथ"),
      "ध्यान दो: open weight का मतलब weights मिलते हैं, पर license के rules फिर भी लागू होते हैं।", "weights", "license"),
    b("list", dict(items=["Claude Code", "OpenAI Codex", "OpenCode", "Kiro"]),
      "Amazon कहता है Ergo, Claude Code, OpenAI Codex, OpenCode और Kiro जैसे coding tools के साथ काम करता है।", "Claude", "Kiro"),

    CH(2, "Size और context", "Chapter दो: size और context window।", ["size"], "size"),
    b("stat", dict(value="1.1T", label="Total parameters (mixture of experts)"),
      "Ergo में कुल एक point एक trillion parameters हैं। ये mixture of experts model है।", "trillion", "experts"),
    b("stat", dict(value="55B", label="Active parameters per token"),
      "पर हर token पर सिर्फ पचपन billion parameters active होते हैं। इसीलिए ये बड़ा होकर भी fast चलता है।", "पचपन", "active"),
    b("card", dict(icon="book", title="Context", rows=[["Max input (context)", "1M tokens"], ["Max output", "128K tokens"]]),
      "Context window एक million tokens का है, और एक जवाब में max एक लाख अट्ठाईस हज़ार tokens output।", "million", "output"),
    b("versus", dict(bad="बड़ा codebase टुकड़ों में भेजो", good="1M context में बड़ा हिस्सा एक साथ"),
      "Coding में इसका फायदा: बड़े codebase का बड़ा हिस्सा एक साथ model को दे सकते हो।", "codebase", "साथ"),

    CH(3, "Price", "Chapter तीन: price, जो सबसे बड़ी बात है।", ["price"], "price"),
    b("table", dict(title="Amazon Bedrock, per 1M tokens", cols=["USD", "₹ approx"], rows=[
        {"k": "Input", "v": ["$1", "~₹85"], "win": 0}, {"k": "Cached input", "v": ["$0.03", "~₹2.6"], "win": 0}, {"k": "Output", "v": ["$3", "~₹255"], "win": 0}]),
      "Bedrock पर price: input एक dollar, cached input तीन cent, और output तीन dollar, per million tokens।", "dollar", "cached"),
    b("card", dict(icon="wallet", title="रुपयों में (approx, ₹85/$)", rows=[["Input 1M", "करीब ₹85"], ["Output 1M", "करीब ₹255"]]),
      "रुपयों में, पचासी रुपये per dollar लें, तो input करीब पचासी रुपये और output करीब ढाई सौ पचपन रुपये।", "पचासी", "रुपये"),
    b("table", dict(title="Output price, per 1M tokens (list price)", cols=["Ergo", "GPT-6.2 Sol"], rows=[
        {"k": "Input", "v": ["$1", "$2"], "win": 0}, {"k": "Output", "v": ["$3", "$10"], "win": 0}]),
      "Compare करो: OpenAI का GPT छह point दो Sol output के दस dollar लेता है। Ergo तीन। ये सिर्फ list price है, quality अलग बात है।", "दस", "quality"),
    b("table", dict(title="Example: 1 महीना, 10M input + 2M output", cols=["Ergo", "GPT-6.2 Sol"], rows=[
        {"k": "USD", "v": ["$16", "$40"], "win": 0}, {"k": "₹ approx", "v": ["~₹1,360", "~₹3,400"], "win": 0}]),
      "Example: महीने में एक करोड़ input और बीस लाख output tokens। Ergo पर सोलह dollar, Sol पर चालीस। ये सिर्फ list price का हिसाब है।", "सोलह", "चालीस"),
    b("card", dict(icon="star", title="Bill बचाने का तरीका", rows=[["Cached input", "$0.03, normal से बहुत सस्ता"], ["Use", "बार बार वही codebase / prompt"]]),
      "Tip: एक ही codebase या prompt बार बार भेजते हो, तो cached input सिर्फ तीन cent है।", "cached", "cent"),

    b("versus", dict(bad="सस्ता देखकर सीधे production", good="पहले अपने 10-20 tasks पर test"),
      "पर सस्ता देखकर सीधे production में मत डालो। पहले अपने दस बीस असली tasks पर test करो।", "production", "test"),

    CH(4, "Speed", "Chapter चार: speed।", ["speed"], "speed"),
    b("stat", dict(value="400/s", label="Output tokens per second, Amazon Bedrock"),
      "Amazon के हिसाब से Bedrock पर Ergo चार सौ output tokens per second देता है।", "चार", "second"),
    b("stat", dict(value="2,200/s", label="Turbo mode (limited preview)"),
      "और Turbo mode में बाईस सौ tokens per second, पर ये अभी limited preview में है, सबको नहीं मिलता।", "Turbo", "preview"),
    b("versus", dict(bad="Agent हर step पर wait", good="Fast output = agent loop जल्दी"),
      "Agents के लिए speed ज़रूरी है, क्योंकि agent loop में model बार बार call होता है।", "loop", "speed"),

    CH(5, "License", "Chapter पाँच: license, जिसे लोग skip कर देते हैं।", ["license"], "license"),
    b("card", dict(icon="key", title="Amazon Ergo Open-Weights License", rows=[["Download", "Hugging Face, free"], ["Commercial use", "allowed, license + AUP के साथ"]]),
      "Weights Hugging Face पर free download हैं, और commercial use allowed है, license और acceptable use policy के साथ।", "Hugging", "commercial"),
    b("card", dict(icon="warning", title="$20M वाला rule", rows=[["कब", "आप Ergo को API service की तरह बेचो"], ["और", "revenue 12 महीने में $20M से ऊपर"], ["तब", "Amazon से अलग agreement"]]),
      "एक rule: अगर आप Ergo को model as a service बेचते हो, और revenue बीस million dollar से ऊपर है, तो अलग agreement चाहिए।", "agreement", "बीस"),
    b("card", dict(icon="users", title="ये rule किस पर लागू नहीं", rows=[["अपना app / agent", "Ergo अंदर use करो"], ["Rule", "सिर्फ model-as-a-service बेचने पर"]]),
      "यानी आप अपने app या agent के अंदर Ergo use करो, तो ये बीस million वाला rule लागू नहीं, वो सिर्फ model as a service बेचने पर है।", "app", "service"),
    b("versus", dict(bad="Safety rules हटाने के लिए fine-tune", good="Content moderation जैसे काम के लिए tune"),
      "Fine tuning SageMaker AI पर होती है, पर safety alignment जानबूझकर हटाना allowed नहीं है।", "SageMaker", "safety"),

    CH(6, "कैसे use करें", "Chapter छह: आप इसे कैसे use करो।", ["use"], "use"),
    b("flow", dict(nodes=["AWS account", "Amazon Bedrock", "Ergo चुनो", "API call", "Coding tool से जोड़ो"]),
      "सबसे आसान रास्ता: AWS account, फिर Amazon Bedrock, वहाँ Ergo चुनो, और API से अपने coding tool में जोड़ो।", "Bedrock", "API"),
    b("flow", dict(nodes=["Hugging Face", "amazon-fmr/ergo", "Weights download", "अपने server पर"]),
      "दूसरा रास्ता: Hugging Face पर amazon fmr slash ergo से weights download करके अपने server पर चलाओ।", "Hugging", "server"),
    b("versus", dict(bad="Laptop पर 1.1T model", good="बड़ा GPU server या Bedrock"),
      "पर सच बोलूँ तो एक point एक trillion parameters normal laptop के बस का नहीं। ज़्यादातर लोगों के लिए Bedrock आसान है।", "laptop", "Bedrock"),
    b("card", dict(icon="lock", title="Bedrock पर data", rows=[["Data retention", "zero"], ["Training", "आपका data use नहीं"], ["Outputs", "IP indemnification"]]),
      "Bedrock पर Amazon कहता है: zero data retention, आपका data training में नहीं, और output पर IP indemnification।", "zero", "training"),

    b("versus", dict(bad="सीधे पूरा codebase दे दो", good="छोटी repo से शुरू, फिर बढ़ाओ"),
      "मेरी सलाह: पहले एक छोटी repo पर try करो, results देखो, फिर बड़े codebase पर ले जाओ।", "छोटी", "results"),

    CH(7, "Benchmarks और limits", "Chapter सात: benchmarks और limits।", ["limits"], "limits"),
    b("card", dict(icon="chart", title="Amazon का claim", rows=[["US open weight models में", "7 coding benchmarks पर #1"], ["सभी compared open weight में", "7 में से 4 पर #1"]]),
      "Amazon का claim: US के open weight models में सातों coding benchmarks पर पहला, और सब open models में सात में से चार पर।", "claim", "सात"),
    b("versus", dict(bad="Company का benchmark = पक्का सच", good="अपने code पर खुद test करो"),
      "ये Amazon के अपने tests हैं। Decision से पहले अपने code पर खुद test करो।", "अपने", "test"),
    b("list", dict(items=["Hindi / languages: page पर नहीं लिखा", "Turbo mode: सिर्फ limited preview", "Local run: बहुत बड़ा hardware", "Focus: coding, chat नहीं"]),
      "Limits: languages या Hindi support page पर नहीं लिखा, Turbo अभी preview में, local चलाना भारी, और focus coding पर है।", "Hindi", "coding"),

    CH(8, "Verdict", "आखिरी chapter: किसके लिए क्या।", ["verdict"], "verdict"),
    b("verdict", dict(items=[dict(who="Student", when="Bedrock पर छोटा coding test, cost कम"), dict(who="Creator / dev", when="Coding agent का सस्ता backend"),
                             dict(who="Business", when="AWS पर हो तो data + IAM के साथ")]),
      "Student छोटे coding tests करो। Developer इसे सस्ता coding agent backend बनाओ। Business पहले से AWS पर है तो सबसे आसान।", "Student", "Business"),
    b("list", dict(items=["1.1T total, 55B active", "1M context", "$1 in / $3 out", "Weights free, license पढ़ो"]),
      "Recap: एक point एक trillion parameters, एक million context, एक और तीन dollar price, और weights free, पर license पढ़ो।", "Recap", "license"),
    B("CTA", "cta", dict(title="Comment करो", follow="Omilabs"),
      "आप Ergo को किस coding tool के साथ try करोगे? Comment करो, और AI tools Hinglish में समझने के लिए Omilabs subscribe करो।", ["Comment", "subscribe"], "Comment"),
    ],
    thumb=dict(a="Amazon Ergo", b="", top="AMAZON NEW", hook="FREE TO DOWNLOAD", accent=ACC, colorA="#111111"),
)

SHORTS = {}
SHORTS["er001"] = ("AMAZON ERGO", ACC, "Amazon Ergo Price: $1 Input, $3 Output", "Amazon Ergo", [
  b("hook", dict(problem="Coding AI bill zyada?", brand="Amazon Ergo", pill="API PRICE", stat="$3", sub="per 1M output"),
    "Coding AI का bill ज़्यादा आ रहा है? Amazon Ergo देखो।", "bill", "Ergo"),
  b("card", dict(icon="wallet", title="Bedrock, per 1M tokens", rows=[["Input", "$1"], ["Output", "$3"], ["Cached", "$0.03"]]),
    "Input एक dollar, output तीन dollar, cached तीन cent, per million।", "एक", "तीन"),
  b("stat", dict(value="~₹255", label="Output, 1M tokens (approx, ₹85/$)"),
    "रुपयों में output करीब ढाई सौ पचपन रुपये।", "रुपये", "ढाई"),
  b("card", dict(icon="chart", title="List price compare", rows=[["Ergo output", "$3"], ["GPT-6.2 Sol output", "$10"]]),
    "GPT छह point दो Sol का output दस dollar है, Ergo का तीन।", "दस", "तीन"),
  b("card", dict(icon="code", title="Ergo", rows=[["Focus", "coding + agents"], ["Context", "1M tokens"]]),
    "Focus coding और agents पर, context एक million tokens।", "coding", "million"),
  b("card", dict(icon="check", title="Source", rows=[["AWS", "aws.amazon.com/products/ergo"]]),
    "तो अगली बार coding AI का bill देखो, Ergo test किया?", "bill", "Ergo"),
])
SHORTS["er002"] = ("AMAZON ERGO", ACC, "Amazon Ergo License: Free for Business?", "Amazon Ergo", [
  b("hook", dict(problem="Free model, business allowed?", brand="Amazon Ergo", pill="LICENSE", stat="$20M", sub="rule"),
    "Amazon Ergo free download है, पर business में use कर सकते हो?", "free", "business"),
  b("card", dict(icon="key", title="Download", rows=[["Kahan", "Hugging Face"], ["Price", "weights free"]]),
    "हाँ, weights Hugging Face पर free download हैं।", "free", "Hugging"),
  b("card", dict(icon="check", title="Commercial use", rows=[["Allowed", "license + AUP के साथ"]]),
    "Commercial use allowed है, license और use policy के साथ।", "allowed", "license"),
  b("card", dict(icon="warning", title="एक rule", rows=[["अगर", "Ergo को API service बेचो"], ["और", "revenue $20M+ / 12 महीने"]]),
    "पर Ergo को API service बेचो और revenue बीस million dollar से ऊपर हो,", "service", "बीस"),
  b("versus", dict(bad="बिना बात किए बेचना", good="Amazon से अलग agreement"),
    "तो Amazon से अलग agreement चाहिए।", "agreement", "अलग"),
  b("card", dict(icon="lock", title="Safety", rows=[["Fine-tune", "allowed"], ["Safety हटाना", "allowed नहीं"]]),
    "Fine tune कर सकते हो, safety हटाना मना। तो free है या नहीं? Rules पढ़ो।", "safety", "Rules"),
])
SHORTS["ma001"] = ("CLAUDE AGENTS", CLA, "Claude Managed Agents on AWS: No Extra Fee", "Claude Managed Agents", [
  b("hook", dict(problem="Agent data bahar jaata hai?", brand="Claude Managed Agents", pill="AWS", stat="₹0", sub="extra fee"),
    "Company का AI agent data बाहर भेजेगा, ये डर है?", "data", "डर"),
  b("card", dict(icon="star", title="New: 2 Dec 2026", rows=[["Claude Managed Agents", "Amazon Bedrock पर"], ["Status", "public preview"]]),
    "अब Claude Managed Agents Amazon Bedrock पर public preview में है।", "Bedrock", "preview"),
  b("card", dict(icon="lock", title="Data कहाँ रहता है", rows=[["Prompts, memory, history", "AWS के अंदर"], ["Tools + code", "आपके AWS account में"]]),
    "Prompts, memory, history AWS में, और tools आपके अपने account में।", "AWS", "account"),
  b("card", dict(icon="key", title="Control", rows=[["Access", "IAM policies"], ["Logs", "CloudTrail"], ["Sandbox", "1 container per session"]]),
    "Access IAM से, logs CloudTrail में, हर session का अलग container।", "IAM", "container"),
  b("card", dict(icon="wallet", title="Price", rows=[["Managed Agents", "कोई extra charge नहीं"], ["आप देते हो", "Claude usage + AWS resources"]]),
    "Managed Agents का extra charge नहीं, बस model और AWS का bill।", "extra", "bill"),
  b("card", dict(icon="check", title="Source", rows=[["Anthropic", "claude.com, 2 Dec 2026"]]),
    "तो data बाहर जाने का डर? अब agent आपके AWS में चलता है।", "डर", "AWS"),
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
        spec = dict(id=vid, series=series, title=title, search_kw=kw, voice="hi-IN-MadhurNeural", rate="+8%",
                    accent=acc, watermark="omilabs", music="ELEVENLABS V4", rules="v3", beats=beats)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in beats) / Q.CHARS_PER_SEC
        print(vid, len(beats), "beats ~%.0f s" % est, "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return bad


if __name__ == "__main__":
    sys.exit(1 if write(os.path.dirname(os.path.abspath(__file__))) else 0)
