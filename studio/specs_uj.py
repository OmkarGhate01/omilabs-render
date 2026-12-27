# Update batch (27 Dec 2026, every-2-days Omilabs routine): one Short per usable AI update of 25-27 Dec 2026 not covered yet,
# 2 evergreen ElevenAgents how-to fill Shorts, + long av25 (Vercel AI Gateway Auto Routing).
# Rules v3/v4 + viral audit (4 Dec) + English only (9 Dec) + topic mix (12 Dec) + research->video rule (15 Dec).
# Facts ONLY from these official pages (read 27 Dec 2026):
#   Vercel Auto Routing (public beta, docs lastUpdated 23 Dec): vercel.com/docs/ai-gateway/models-and-providers/auto-routing.
#   DeepSeek Search API image search (25 Dec): api-docs.deepseek.com/updates + api-docs.deepseek.com/guides/search.
#   Evergreen: elevenlabs.io/docs/eleven-agents/customization/agent-analysis/success-evaluation and .../customization/agent-testing.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import specs_ud as U
from specs_ud import b, hook, vs, card, flow, lst, web, stat, EL
from specs_long import B, CH

VER, DSK = "#0070F3", "#4D6BFE"
SHORTS = {}
SHORTS["ag001p"] = ("VERCEL AUTO ROUTING", VER, "Stop Picking AI Models: Let One Line Do It", "AI Models", [
  hook("Paying top price for easy prompts?", "Vercel AI Gateway", "BETA", "1", "model name to type", "Paying for your smartest AI model on easy prompts? Type one model name instead.", "easy", "one"),
  card("code", "The model name", [["model", "vercel/auto"]], "In Vercel AI Gateway, set the model to vercel slash auto.", "vercel", "auto"),
  lst(["Light: fix a typo", "Standard: one function", "Advanced: multi-file changes", "Frontier: architecture"], "It rates each prompt: light, standard, advanced or frontier.", "light", "frontier"),
  vs("Every prompt on the top model", "Easy prompts on cheaper models", "Easy prompts go to cheaper models. Hard ones go to the most capable.", "cheaper", "capable"),
  card("chat", "Change it in chat", [["Say", "use your smartest model for this"], ["Or", "switch to a cheaper model"]], "You can even say: use your smartest model for this.", "smartest", "this"),
  card("wallet", "Price", [["Routing fee", "none"], ["You pay", "a small rating call + the model"]], "No routing fee. You pay a small rating call, plus the model it picks.", "No", "picks"),
  card("warning", "Limits", [["Works with", "text requests"], ["Needs", "AI SDK 6+"]], "Text requests only, AI SDK six or later. Which prompts are you overpaying for?", "Text", "overpaying"),
])
SHORTS["di001p"] = ("DEEPSEEK SEARCH", DSK, "Find Where an Image Came From with DeepSeek", "DeepSeek", [
  hook("Where is this image from?", "DeepSeek Search API", "NEW", "50", "results per search", "Found an image and need its source? DeepSeek's search API now searches by image.", "source", "image"),
  vs("Text to image: describe it", "Image to image: upload it", "Two ways: describe the picture in text, or send the picture itself.", "describe", "picture"),
  card("code", "The call", [["POST", "/v1/tools/search"], ["type", "image_to_image"], ["image", "url or base64"]], "Post to the search tool with type image to image, and an image URL or base64.", "image", "base64"),
  card("image", "Just one part", [["image.region", "x_min, y_min, x_max, y_max"]], "Only care about one object? Add a region box, and it searches just that part.", "region", "part"),
  card("wallet", "Price", [["1,000 searches", "$0.75"], ["Same as", "text search"]], "It costs seventy five cents per thousand searches, same as text search.", "seventy", "thousand"),
  card("warning", "Heads up", [["Image links", "expire after 7 days"]], "Image links expire after seven days, so save what you need. What would you search first?", "seven", "first"),
])
SHORTS["ev001p"] = ("AI VOICE AGENTS", EL, "Know Which AI Calls Failed Without Listening", "AI Calls", [
  hook("Listening to every AI call?", "ElevenLabs Agents", "FIX", "30", "checks per agent", "Listening to every call to check your voice agent? Let it grade itself.", "every", "grade"),
  flow(["Open your agent", "Analysis tab", "Add evaluation"], "Open your agent, go to the Analysis tab, and click Add evaluation.", "Analysis", "evaluation"),
  card("edit", "Write one check", [["Name", "Booking done"], ["Prompt", "Successful if the customer completed the booking"]], "Give it a name, and a prompt, like: successful if the customer completed the booking.", "name", "booking"),
  lst(["Success", "Failure", "Unknown"], "After each call, AI marks it success, failure, or unknown, with a reason.", "success", "reason"),
  card("chart", "Where to see it", [["Conversation history", "result for every call"], ["Limit", "30 checks per agent"]], "Results show in conversation history. You can add up to thirty checks.", "history", "thirty"),
  card("check", "Start with", [["Check 1", "the customer was not upset"]], "Start with one: the customer was not upset. What would your first check be?", "upset", "first"),
])
SHORTS["at001p"] = ("AI VOICE AGENTS", EL, "Test Your Voice Agent Before Real Callers Do", "Voice Agent", [
  hook("Agent broke after one prompt change?", "ElevenLabs Agents", "FIX", "50", "turns per test", "Changed one prompt line and your voice agent broke? Test it first.", "broke", "test"),
  lst(["Simulation: a fake caller", "Next reply: one answer", "Tool call: right tool, right data"], "There are three test types: a full fake conversation, one next reply, or a tool call.", "three", "tool"),
  card("users", "Simulation example", [["Scenario", "tourist, not fluent in English, orders food"], ["Pass if", "order confirmed, no mix-ups"]], "Example: a tourist who isn't fluent in English orders food. It passes if the order is confirmed.", "tourist", "confirmed"),
  card("star", "Fastest way", [["Call history", "open a bad call"], ["Click", "Create test from this conversation"]], "Fastest way: open a bad call and click: create test from this conversation.", "bad", "conversation"),
  flow(["Tests tab", "Run All Tests", "See 4/5 passed"], "Then open the Tests tab, hit Run All Tests, and see your pass rate.", "Tests", "rate"),
  card("code", "Developers", [["CLI", "elevenlabs agents test <agent-id>"]], "Developers can run them from the command line. Which call would you test first?", "command", "first"),
])

LONG = {}
LONG["av25b"] = dict(   # av25 rendered at 3:29 (under the 4-6 min rule): extended and re-rendered as av25b
    series="VERCEL AUTO ROUTING", music="KLING 4.0", search_kw="AI Model Routing", lang="en",
    title="AI Model Routing: Let Vercel Pick the Model",
    beats=[
    hook("Paying top price for easy AI prompts?", "Vercel AI Gateway", "BETA", "4", "difficulty tiers", "Set one model name, vercel slash auto, and Vercel picks cheap models for easy prompts, strong ones for hard prompts.", "auto", "hard"),
    card("star", "The result first", [["You write", "model: vercel/auto"], ["Easy prompt", "lower-cost model"], ["Hard prompt", "most capable model"]], "Here is the result first. You write one model name. Easy prompts land on lower cost models, and hard ones on the most capable.", "one", "capable"),
    card("wallet", "And the fee", [["Subscription", "none"], ["Routing surcharge", "none"]], "There is no subscription and no routing surcharge. You pay normal model prices.", "no", "normal"),
    lst(["What it is", "How it picks", "Set it up", "Change it in chat", "Price", "Limits and who it's for"], "In this video: what it is, how it picks, setup, changing it in chat, price, and the limits.", "picks", "limits"),

    CH(1, "What it is", "Chapter one. What is Auto Routing?", ["What"], "What"),
    card("check", "Auto Routing", [["Part of", "Vercel AI Gateway"], ["Status", "public beta"]], "Auto Routing is part of Vercel's AI Gateway, and it is in public beta.", "Gateway", "beta"),
    card("bolt", "What it does", [["For each request", "picks a model"], ["Goal", "best fit for the price"]], "For every text request you send to vercel slash auto, it picks the model that best covers that difficulty for its price.", "every", "price"),
    vs("Hard-code one big model", "Let each prompt get its own model", "Instead of hard coding one expensive model, each prompt gets the model it needs.", "expensive", "needs"),
    card("globe", "Always current", [["Target models", "updated by Vercel"], ["See them", "Auto Routing page in your dashboard"]], "Vercel updates the target models as new ones launch. Your dashboard's Auto Routing page shows the current list.", "updates", "list"),

    CH(2, "How it picks", "Chapter two. How does it pick?", ["pick"], "pick"),
    card("bolt", "Step 1: a rating call", [["Decision model", "rates the request"], ["It does not", "answer your prompt"]], "First, a small decision model rates your request. It does not answer it.", "rates", "answer"),
    lst(["Light: fix a typo", "Standard: one function", "Advanced: multi-file changes", "Frontier: architecture"], "It rates it light, standard, advanced, or frontier. A typo is light. Architecture decisions are frontier.", "light", "frontier"),
    card("star", "Step 2: rank", [["Simple", "favors lower-cost models"], ["Hard", "prioritizes capability"]], "Then the gateway ranks the models. Simple requests favor cheaper ones. Hard requests favor capability.", "cheaper", "capability"),
    card("clock", "If rating is slow", [["Deadline", "1.5 seconds"], ["Fallback", "leans to Standard"]], "The rating call has one and a half seconds. If it runs out, it falls back to an estimate that leans to standard.", "half", "standard"),
    card("check", "If a model fails", [["Then", "tries the next one on the ranked list"]], "And if a model fails, it tries the next one down the ranked list.", "fails", "next"),
    card("star", "What the rater sees", [["Reads", "the latest message + recent context"], ["Returns", "a likelihood for each tier"]], "The rater reads your latest message plus recent context, and gives a likelihood for each of the four tiers.", "latest", "likelihood"),
    card("check", "No rating call when", [["Only", "a system prompt"], ["No", "user text"]], "If there is only a system prompt, or no user text at all, no rating call runs.", "system", "runs"),

    card("users", "Session affinity", [["Same chat", "stays on the same model"], ["Why", "reuses the warm prompt cache"]], "In one conversation, it stays on the same model, so the warm prompt cache can be reused.", "same", "cache"),
    card("code", "Give it a session", [["providerOptions.gateway", "sessionId"], ["Or header", "x-session-id"]], "Pass a session ID in the gateway options, or an x session id header.", "session", "header"),
    card("bolt", "Cache rules", [["Warm cache", "never moves to a weaker model"], ["Cold cache", "can move to any model, even cheaper"]], "A warm conversation never moves to a less capable model. Once the cache goes cold, it can move anywhere, even to a cheaper one.", "warm", "cheaper"),
    card("warning", "Opt out", [["sessionAffinity", "false"], ["Result", "every request is rated"]], "Want every message rated fresh? Set session affinity to false.", "affinity", "fresh"),

    CH(3, "Set it up", "Chapter three. Set it up.", ["Set"], "Set"),
    card("code", "AI SDK", [["generateText", "model: 'vercel/auto'"], ["Needs", "AI SDK 6 or later"]], "With the AI SDK, call generate text with model vercel slash auto. You need AI SDK six or later.", "vercel", "six"),
    card("code", "Plain HTTP", [["POST", "ai-gateway.vercel.sh/v1/chat/completions"], ["Body", "\"model\": \"vercel/auto\""]], "Without the SDK, post to the gateway's chat completions endpoint with the same model name.", "post", "name"),
    lst(["OpenAI Chat Completions", "OpenAI Responses", "Anthropic Messages"], "It also works with the OpenAI Responses and Anthropic Messages formats.", "OpenAI", "Anthropic"),
    card("search", "Which model answered?", [["AI SDK", "providerMetadata.gateway.routing"], ["Field", "canonicalSlug"]], "To see which model answered, read provider metadata, gateway, routing. The canonical slug is the model.", "metadata", "model"),
    card("chart", "In the logs", [["Router row", "vercel/auto"], ["Panel", "Routing Decision"]], "In the gateway logs, each request shows a Routing Decision panel: the order it tried, and why.", "logs", "why"),
    lst(["rated", "pin", "skipped", "timeout", "failed"], "The decision outcome tells you what happened: rated, pinned, skipped, timed out, or failed.", "rated", "failed"),
    card("globe", "Check it's there", [["GET", "ai-gateway.vercel.sh/v1/models"], ["Lists", "vercel/auto"]], "And the gateway's models list includes vercel slash auto, so your tools can find it.", "models", "auto"),

    CH(4, "Change it in chat", "Chapter four. Change the model just by asking.", ["asking"], "asking"),
    card("chat", "Say it in the chat", [["Up", "use your smartest model for this"], ["Down", "switch to a cheaper model"]], "Your users can just say: use your smartest model for this. Or: switch to a cheaper model.", "smartest", "cheaper"),
    card("chat", "And back", [["Say", "go back to picking the model automatically"]], "And: go back to picking the model automatically.", "back", "automatically"),
    card("warning", "One catch", [["Can't", "pick a model by name"], ["Can", "one step up, down, or the top"]], "One catch: you can't name a specific model. It moves one step up, one step down, or to the top.", "name", "top"),
    card("users", "Remembered?", [["With a session ID", "until you switch back"], ["Without", "this request only"]], "With a session ID, the choice is remembered. Without one, it applies only to that request.", "remembered", "request"),
    card("bolt", "Reasoning effort", [["More effort", "next more capable model"], ["Less effort", "next less capable model"]], "Asking for more or less reasoning effort also moves it one model up or down.", "effort", "down"),

    CH(5, "Price", "Chapter five. What does it cost?", ["cost"], "cost"),
    card("wallet", "Up to two charges", [["1", "the rating call, vercel/decision"], ["2", "the chosen model, normal rate"]], "Each request bills as up to two normal requests: the rating call, and the model it picked.", "two", "picked"),
    card("check", "No rating call when", [["Tool-result turns", "stay on the warm model"], ["Rating", "reused between tool steps"]], "Agent tool steps that stay on the warm model skip the rating call, so they cost less.", "skip", "less"),
    card("warning", "Still billed", [["Rating call", "even if the model stays the same"], ["Switch note", "about 100 input tokens"]], "But the rating call is billed even if the model doesn't change. A chat switch adds about a hundred input tokens.", "billed", "hundred"),
    vs("All prompts on the top model", "Only hard prompts on the top model", "So it saves money when most of your prompts are easy, and only a few are hard.", "easy", "hard"),

    CH(6, "Limits and who it's for", "Last chapter. Limits, and who should use it.", ["Limits"], "Limits"),
    card("warning", "Limits", [["Works with", "HTTP text requests"], ["Not with", "batch, WebSocket, BYOK"]], "It only handles HTTP text requests. No batch jobs, no WebSockets, and no bring your own key.", "text", "key"),
    card("lock", "Team controls still apply", [["Allowlists", "models and providers"], ["Privacy", "Zero Data Retention option"]], "Your team's model and provider allowlists still apply, and you can ask for zero data retention per request.", "allowlists", "retention"),
    card("warning", "You can't edit the list", [["Target models", "set by Vercel"], ["Narrow it", "with allowlists and routing rules"]], "You can't edit the target list directly. You narrow it with allowlists and routing rules.", "edit", "narrow"),
    card("globe", "Your dashboard", [["AI Gateway", "Auto Routing page"], ["Shows", "the current configuration"]], "To see which models it can use today, open the Auto Routing page in your AI Gateway dashboard.", "page", "today"),
    vs("Use a fixed model for evals", "Use vercel/auto for mixed prompts", "Use a fixed model for evals and reproducible output. Use auto when your prompts vary in difficulty.", "evals", "vary"),
    b("verdict", dict(items=[dict(who="Student", when="side projects: one name, cheaper easy calls"), dict(who="Creator", when="AI tools with mixed prompts"),
                             dict(who="Business", when="agents and chat apps at volume")]),
      "Students: side projects with one model name. Creators: AI tools with mixed prompts. Businesses: chat apps and agents at volume.", "Students", "Businesses"),
    lst(["Set model to vercel/auto", "Pass a session ID", "Check the Routing Decision panel"], "Recap: set the model to vercel slash auto, pass a session ID, and check the routing panel.", "auto", "panel"),
    B("CTA", "cta", dict(title="Comment below", follow="Omilabs"), "Which of your prompts are easy enough for a cheaper model? Tell me in the comments, and subscribe to Omilabs for AI tools explained simply.", ["comments", "subscribe"], "comments"),
    ],
    thumb=dict(a="Vercel Auto", b="", top="NEW", hook="STOP OVERPAYING", accent="#7C5CFF", colorA="#111111"),
)

if __name__ == "__main__":
    U.SHORTS, U.LONG = SHORTS, LONG
    sys.exit(1 if U.write(os.path.dirname(os.path.abspath(__file__))) else 0)
