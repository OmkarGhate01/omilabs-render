# English Shorts (Omkar, 8 Dec 2026: "english me hi shorts bana with english subtitle").
# English narration (Edge TTS en-US-AndrewNeural) + word-timed English captions burned in by the Shorts engine.
# er001e, er002e = Amazon Ergo; ma001e = Claude Managed Agents on Amazon Bedrock.
# Same facts as specs_er.py (sources listed there, read 7 Dec 2026). INR approx at Rs 85/$.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from specs_long import B

ACC = "#FF9900"
CLA = "#D97757"
VOICE = "en-US-AndrewNeural"


def b(v, d, say, *hl):
    return B(v.upper(), v, d, say, hl, hl[0] if hl else "")


SHORTS = {}
SHORTS["er001e"] = ("AMAZON ERGO", ACC, "Amazon Ergo Price: $1 Input, $3 Output", "Amazon Ergo", [
  b("hook", dict(problem="Coding AI bill too high?", brand="Amazon Ergo", pill="API PRICE", stat="$3", sub="per 1M output"),
    "Is your coding AI bill too high? Look at Amazon Ergo.", "bill", "Ergo"),
  b("card", dict(icon="wallet", title="Bedrock, per 1M tokens", rows=[["Input", "$1"], ["Output", "$3"], ["Cached", "$0.03"]]),
    "One dollar input, three dollars output, three cents cached, per million tokens.", "three", "cached"),
  b("stat", dict(value="~₹255", label="Output, 1M tokens (approx, ₹85/$)"),
    "In rupees, output is about two hundred fifty five.", "rupees", "output"),
  b("card", dict(icon="chart", title="List price compare", rows=[["Ergo output", "$3"], ["GPT-6.2 Sol output", "$10"]]),
    "GPT six point two Sol charges ten dollars for output. Ergo charges three.", "ten", "three"),
  b("card", dict(icon="code", title="Ergo", rows=[["Focus", "coding + agents"], ["Context", "1M tokens"]]),
    "It is built for coding and agents, with a one million token context.", "coding", "million"),
  b("card", dict(icon="check", title="Source", rows=[["AWS", "aws.amazon.com/products/ergo"]]),
    "So next time your coding AI bill is high, have you tested Ergo?", "bill", "Ergo"),
])
SHORTS["er002e"] = ("AMAZON ERGO", ACC, "Amazon Ergo License: Free for Business?", "Amazon Ergo", [
  b("hook", dict(problem="Free model, business use?", brand="Amazon Ergo", pill="LICENSE", stat="$20M", sub="rule"),
    "Amazon Ergo is free to download. But can your business use it?", "free", "business"),
  b("card", dict(icon="key", title="Download", rows=[["Where", "Hugging Face"], ["Price", "weights are free"]]),
    "Yes. The weights are free to download on Hugging Face.", "free", "Hugging"),
  b("card", dict(icon="check", title="Commercial use", rows=[["Allowed", "under the license + AUP"]]),
    "Commercial use is allowed, under the license and use policy.", "allowed", "license"),
  b("card", dict(icon="warning", title="One rule", rows=[["If", "you sell Ergo as an API service"], ["And", "revenue is over $20M / 12 months"]]),
    "But if you sell Ergo as an API service, with revenue over twenty million dollars,", "service", "twenty"),
  b("versus", dict(bad="Selling without asking", good="Separate agreement with Amazon"),
    "you need a separate agreement with Amazon.", "agreement", "separate"),
  b("card", dict(icon="lock", title="Safety", rows=[["Fine-tune", "allowed"], ["Removing safety", "not allowed"]]),
    "Fine tuning is fine, removing safety is not. So, is it free? Read the rules.", "safety", "rules"),
])
SHORTS["ma001e"] = ("CLAUDE AGENTS", CLA, "Claude Managed Agents on AWS: No Extra Fee", "Claude Managed Agents", [
  b("hook", dict(problem="Agent data leaving AWS?", brand="Claude Managed Agents", pill="AWS", stat="$0", sub="extra fee"),
    "Worried your company's AI agent will send data outside?", "data", "Worried"),
  b("card", dict(icon="star", title="New: 2 Dec 2026", rows=[["Claude Managed Agents", "on Amazon Bedrock"], ["Status", "public preview"]]),
    "Claude Managed Agents is now on Amazon Bedrock, in public preview.", "Bedrock", "preview"),
  b("card", dict(icon="lock", title="Where data stays", rows=[["Prompts, memory, history", "inside AWS"], ["Tools + code", "in your own AWS account"]]),
    "Prompts, memory and history stay in AWS. Tools run in your own account.", "AWS", "account"),
  b("card", dict(icon="key", title="Control", rows=[["Access", "IAM policies"], ["Logs", "CloudTrail"], ["Sandbox", "1 container per session"]]),
    "Access through IAM, logs in CloudTrail, one container per session.", "IAM", "container"),
  b("card", dict(icon="wallet", title="Price", rows=[["Managed Agents", "no extra charge"], ["You pay", "Claude usage + AWS resources"]]),
    "No extra charge for Managed Agents. You pay for the model and AWS.", "extra", "AWS"),
  b("card", dict(icon="check", title="Source", rows=[["Anthropic", "claude.com, 2 Dec 2026"]]),
    "So, worried about data leaving? Now the agent runs in your AWS.", "worried", "AWS"),
])


def write(root):
    sys.path.insert(0, os.path.join(root, "scripts"))
    import qa_rules as Q
    bad = 0
    for vid, (series, acc, title, kw, beats) in SHORTS.items():
        spec = dict(id=vid, series=series, title=title, search_kw=kw, voice=VOICE, rate="+8%", lang="en",
                    accent=acc, watermark="omilabs", music="ELEVENLABS V4", rules="v3", beats=beats)
        errs = Q.check(spec); est = sum(len(x["say"]) for x in beats) / Q.CHARS_PER_SEC
        print(vid, len(beats), "beats ~%.0f s" % est, "OK" if not errs else errs); bad += bool(errs)
        d = os.path.join(root, "edit", vid); os.makedirs(d, exist_ok=True)
        json.dump(spec, open(os.path.join(d, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return bad


if __name__ == "__main__":
    sys.exit(1 if write(os.path.dirname(os.path.abspath(__file__))) else 0)
