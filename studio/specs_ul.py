# Update batch (31 Dec 2026, every-2-days Omilabs routine): ids ending in r.
# Update Short qi001r (Qwen-Image 3.5 transparent PNG) + long av27 (Qwen-Image 3.5 tutorial),
# news Shorts (style "news"): ge001r (Google: Gemini 4 model code copied from a test environment, 29 Dec),
#   fp001r (Anthropic removes a fraud prevention test from Claude Desktop, Dec 2026),
# fill: pf001r (Google Labs Pillowfort, sketch -> playable game; launched 3 Dec, not covered before).
# Rules v3/v4 + viral audit (4 Dec) + English only (9 Dec) + topic mix (12 Dec) + research->video (15 Dec) + news rule (27 Dec).
# Facts ONLY from these official pages (read 31 Dec 2026):
#   alibabacloud.com/help/en/model-studio/qwen-image-edit-guide (updated 30 Dec 2026): model "qwen-image-3.5", DashScope or OpenAI-compatible,
#     "For edits, 1-10 reference images with 3.5 and 2.1, or 1-3 with 3.0", force_rgba=true -> PNG with alpha, prompt says which areas,
#     consistent_edit off, alpha 0 transparent / 255 opaque; prompts in English or Chinese, up to 4,500 tokens; exact text in quotes;
#     multi-turn: "Send the previous RGB image and the new instruction in each request. Omit the message history." (day->night poster,
#     then stamp teal); combine 4 references -> widescreen stop-motion still 1728*1152; output 512x512 to 2048x2048 total pixels,
#     aspect 1:8 to 8:1; input 1-8,000 px per side, up to 10 MB; n 1-6; image URLs expire after 24 hours; charges may apply to input
#     images when editing; regions Singapore, US (Virginia), China (Beijing), Hong Kong (China), Germany (Frankfurt), Japan (Tokyo).
#     No prices or free quota on the page: scripts never state a price.
#   blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/ (29 Dec 2026)
#     The page says "copies of code"; it does not mention weights: scripts never say weights were stolen.
#   support.claude.com/en/articles/19289096 "Removing a fraud prevention test from Claude"
#   blog.google/innovation-and-ai/models-and-research/google-labs/try-pillowfort/ (3 Dec 2026; free/paid not stated: never claim free)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import specs_ud as U
from specs_ud import b, hook, vs, card, flow, lst, stat, web, GOO, CLA
from specs_long import B, CH

QW = "#8B5CF6"


def N(v, d, say, *hl): return b(v, d, say, *hl)


SHORTS = {}
SHORTS["ge001r"] = ("GEMINI BREACH", GOO, "Hacker Copied Gemini Model Code Over Christmas", "Gemini", [
  N("hook", dict(problem="Gemini code stolen?", pill="TRUE STORY", scene="solo", stat="2", sub="Gemini models' code copied", brand="Google"),
    "A hacker copied code from two Gemini models over Christmas, and Google confirmed it.", "copied", "Gemini"),
  N("headline", dict(outlet="Google", date="29 Dec 2026", text="Unauthorized exfiltration from a testing environment", hl=["Unauthorized", "exfiltration"], badge="OFFICIAL BLOG"),
    "This is from Google's own blog, December twenty ninth.", "Google's", "blog"),
  N("solo", dict(prop="laptop", text="Dec 24-25", badge="CHRISTMAS BREAK-IN"),
    "On December twenty fourth and fifth, an attacker broke into a standalone test environment.", "fourth", "test"),
  N("alert", dict(text="HOW?", sub="a flaw involving an employee credential"),
    "How? They exploited a vulnerability involving an employee credential.", "vulnerability", "credential"),
  N("terminal", dict(lines=[["Gemini 4 Hydrogen", "code copied"], ["Gemini 4 Carbon", "code copied"]], badge="WHAT WAS TAKEN"),
    "And copied code from versions of Gemini four Hydrogen and Gemini four Carbon.", "Hydrogen", "Carbon"),
  N("terminal", dict(lines=[["customer and user data", "no sign of access"], ["model tampering", "no signs"], ["unreleased models", "no indication"]], badge="GOOGLE SAYS"),
    "Google says no signs of user data access, model tampering, or unreleased models reached.", "user", "unreleased"),
  N("headline", dict(outlet="Google", date="29 Dec 2026", text="Our products and operations continue to operate normally", hl=["normally"], badge="STATUS"),
    "Google blocked the attacker and is working with law enforcement.", "blocked", "law"),
  N("alert", dict(text="YOUR TAKE?", sub="model code is now a target"),
    "Should AI labs guard model code like banks guard money?", "guard", "banks"),
])

SHORTS["fp001r"] = ("CLAUDE DESKTOP", CLA, "Claude App Checked Users' PCs. Now It's Removed", "Claude", [
  N("hook", dict(problem="Claude app scanned your PC?", pill="TRUE STORY", scene="solo", stat="<10%", sub="of accounts were in the test", brand="Anthropic"),
    "Anthropic just pulled a test from the Claude desktop app that checked people's devices.", "pulled", "devices"),
  N("headline", dict(outlet="Claude Help Center", date="Dec 2026", text="Removing a fraud prevention test from Claude", hl=["fraud", "prevention"], badge="OFFICIAL PAGE"),
    "This is from Anthropic's own help center page.", "Anthropic's", "help"),
  N("solo", dict(prop="laptop", text="Dec 15-27", badge="TEST DATES"),
    "The check ran December fifteenth to twenty seventh, on under ten percent of accounts.", "fifteenth", "ten"),
  N("terminal", dict(lines=[["hardware and OS", "collected"], ["VPN and proxy settings", "collected"], ["your chats and documents", "not read"]], badge="WHAT IT SAW"),
    "It collected hardware and VPN settings, but not chats or documents, Anthropic says.", "VPN", "chats"),
  N("alert", dict(text="ANTHROPIC ADMITS", sub="the code was broader than the test needed"),
    "And Anthropic admits the code was broader than the test required.", "admits", "broader"),
  N("terminal", dict(lines=[["the test", "turned off"], ["collected data", "being deleted"], ["your move", "update Claude Desktop"]], badge="WHAT NOW"),
    "The test is off, the data is being deleted, and you just update Claude Desktop.", "deleted", "update"),
  N("headline", dict(outlet="Claude Help Center", date="Dec 2026", text="We did not read your chats, your documents, or anything you typed", hl=["did", "not"], badge="ANTHROPIC SAYS"),
    "Free, Pro, Max and Ultra accounts could be in it. Would you have noticed the test?", "Free", "noticed"),
])

SHORTS["qi001r"] = ("QWEN IMAGE 3.5", QW, "Make a Transparent PNG with Qwen-Image 3.5", "Qwen-Image 3.5", [
  hook("Need a transparent PNG?", "Qwen-Image 3.5", "HOW TO", "1", "flag to set", "Need a product cutout? Qwen-Image three point five outputs a transparent PNG in one request.", "cutout", "transparent"),
  vs("Before: product on a busy background", "After: the same product, transparent PNG", "Before: a busy background. After: a clean cutout you can drop anywhere.", "Before", "After"),
  card("code", "Set one flag", [["Model", "qwen-image-3.5"], ["force_rgba", "true"]], "Call the model qwen image three point five, and set force RGBA to true.", "force", "true"),
  card("edit", "Say what to remove", [["Prompt", "make the background transparent"], ["Leave off", "consistent_edit"]], "In the prompt, say which areas should be transparent, and leave consistent edit off.", "transparent", "off"),
  card("check", "Check the alpha", [["Alpha 0", "fully transparent"], ["Alpha 255", "fully opaque"]], "Check the alpha channel. Zero is fully transparent, two fifty five is solid.", "Zero", "solid"),
  card("globe", "Where it runs", [["Alibaba Cloud", "Model Studio API"], ["Edits", "up to 10 reference images"]], "It runs on Alibaba Cloud Model Studio. So what would you cut out first?", "Model", "first"),
])

SHORTS["pf001r"] = ("PILLOWFORT", GOO, "Turn a Sketch into a Game with Google Pillowfort", "Pillowfort", [
  hook("Make a game with no code?", "Google Pillowfort", "HOW TO", "0", "lines of code", "Want your own game without code? Sketch it, and Google Pillowfort makes it playable.", "code", "playable"),
  vs("Before: a sketch on paper", "After: a playable 2D or 3D game", "From a hand drawn sketch to a playable two D or three D game.", "sketch", "playable"),
  web("labs.google/pillowfort", "Start", "Open labs dot google slash pillowfort. Start from an idea, a sketch, or remix another game.", "idea", "remix"),
  card("edit", "Fix it on screen", [["Pause", "circle, sketch or pin a comment"], ["Then", "ask for the change in chat"]], "Pause your game, circle the problem right on screen, and ask for the change.", "circle", "change"),
  card("star", "Share it", [["Hosted link", "friends play in a browser"], ["Or", "export the project as a ZIP"]], "Share a link so friends can play in a browser, or export the whole project.", "link", "export"),
  card("globe", "Where it works", [["First in", "US, India, Japan and more"], ["Age", "18+"]], "Rolling out first in the US, India and more, for eighteen plus. What game would you sketch?", "India", "sketch"),
])

LONG = {}
LONG["av27"] = dict(
    series="QWEN IMAGE 3.5", music="KLING 4.0", search_kw="Qwen-Image 3.5", lang="en",
    title="Qwen-Image 3.5 Tutorial: Posters, Edits, Cutouts",
    beats=[
    hook("Text in AI images comes out wrong?", "Qwen-Image 3.5", "TUTORIAL", "10", "reference images", "AI images still mess up poster text? With Qwen-Image three point five, you quote the exact words. Here's how.", "text", "quote"),
    card("star", "The result first", [["Poster", "your exact quoted text"], ["Edit", "day poster becomes night"], ["Cutout", "transparent PNG"]], "Here is the result first. A poster with your exact text, a day poster turned into a night edition, and a clean transparent cutout.", "poster", "cutout"),
    card("check", "One model, four jobs", [["Model", "qwen-image-3.5"], ["On", "Alibaba Cloud Model Studio"]], "All of it comes from one model, qwen image three point five, on Alibaba Cloud Model Studio.", "one", "Studio"),
    lst(["What it can do", "Posters with exact text", "Edit over several turns", "Sketches and combining images", "Transparent cutouts", "Limits and where it runs"], "In this video: what it can do, posters with exact text, multi turn edits, sketches and combining images, cutouts, and the limits.", "posters", "limits"),

    CH(1, "What it can do", "Chapter one. What Qwen-Image three point five can do.", ["What"], "What"),
    lst(["Generate posters", "Refine over several edits", "Combine reference images", "Make transparent PNGs"], "Alibaba's own guide lists four jobs: generate posters, refine an image over several edits, combine reference images, and create transparent PNGs.", "posters", "transparent"),
    card("code", "Two ways to call it", [["DashScope API", "Alibaba's own API"], ["OpenAI-compatible", "same request style"]], "You can call it through the DashScope API, or an OpenAI compatible endpoint, if your code already uses that style.", "DashScope", "compatible"),
    card("key", "You need", [["API key", "DASHSCOPE_API_KEY"], ["Workspace", "your workspace ID"]], "You need a DashScope API key and your workspace ID.", "key", "workspace"),
    vs("Version 3.0: 1-3 reference images", "Version 3.5: 1-10 reference images", "The big jump from version three: edits now take up to ten reference images instead of three.", "three", "ten"),
    card("users", "Who it's for", [["Developers", "calling it from code"], ["Teams", "posters and product shots"]], "It's built for developers calling it from code, and teams making posters and product shots at scale.", "developers", "posters"),

    CH(2, "Posters with exact text", "Chapter two. Posters with exact text.", ["exact"], "exact"),
    card("edit", "Quote the words", [["Rule", "put exact text in quotation marks"], ["End with", "Print only the quoted text"]], "The guide's trick: put the exact text in quotation marks, and end with: print only the quoted text, exactly as written.", "quotation", "exactly"),
    card("chat", "Example", [["Stamp", "\"DAY\""], ["Events", "each time paired with its event"]], "For an event poster, pair each time with its event, so the model knows which line goes where.", "pair", "event"),
    card("globe", "Prompt language", [["Use", "English or Chinese"], ["Length", "up to 4,500 tokens"]], "Write the prompt in English or Chinese. Alibaba recommends up to four thousand five hundred tokens.", "English", "tokens"),
    card("chart", "Example size", [["Poster", "1536 x 1920"], ["Images per call", "1 to 6"]], "The guide's poster uses fifteen thirty six by nineteen twenty, and one call can return up to six images.", "poster", "six"),
    card("warning", "Save your files", [["Image URLs", "expire after 24 hours"]], "One catch: generated image links expire after twenty four hours, so download them right away.", "expire", "download"),

    CH(3, "Edit over several turns", "Chapter three. Edit the same image over several turns.", ["Edit"], "Edit"),
    flow(["Day poster", "Edit 1: night edition", "Edit 2: teal stamp"], "The guide shows a day poster, then edit one makes a night edition, then edit two turns the stamp teal.", "night", "teal"),
    card("edit", "Edit 1 prompt", [["Ask", "night edition of the same poster"], ["Change", "\"DAY\" stamp to \"NIGHT\""]], "Edit one asks for a night edition of the same festival poster, and changes the day stamp to night.", "night", "stamp"),
    card("edit", "Edit 2 prompt", [["Ask", "change ONLY the stamp background"], ["To", "teal"]], "Edit two changes only the background color of the stamp to teal. Everything else stays.", "only", "teal"),
    card("bolt", "How to chain edits", [["Send", "the previous image + new instruction"], ["Skip", "the message history"]], "The key rule: send the previous image and the new instruction in each request. Don't send the message history.", "previous", "history"),
    card("check", "Say what to keep", [["Name", "the new text"], ["And", "which text and objects to keep"]], "In each edit, give the new text, describe the changes, and say which text and objects to keep.", "new", "keep"),
    card("warning", "Edits can cost more", [["Charges", "may also apply to input images"]], "Note: when you edit, charges may also apply to the input images you send.", "charges", "input"),

    CH(4, "Sketches and combining images", "Chapter four. Sketches, your own photos, and combining images.", ["Sketches"], "Sketches"),
    lst(["Use your own image", "Render a sketch", "Combine images"], "The guide also shows editing your own image, rendering a sketch, and combining several images into one.", "sketch", "combining"),
    card("edit", "Your own photo", [["Send", "your image + an instruction"], ["Say", "what to change and what to keep"]], "To edit your own photo, send it with an instruction, and say what to change and what to keep.", "photo", "keep"),
    card("star", "Combine example", [["Input", "4 reference images"], ["Output", "a widescreen stop-motion still"]], "In the combine example, four reference images become one widescreen still from a stop motion film.", "four", "stop"),
    card("chart", "Example size", [["Widescreen", "1728 x 1152"]], "That still is seventeen twenty eight by eleven fifty two.", "seventeen", "eleven"),
    card("check", "Input images", [["Each side", "up to 8,000 pixels"], ["File size", "up to 10 MB"]], "Each input image can be up to eight thousand pixels a side and ten megabytes. Alibaba recommends three eighty four to two thousand forty eight pixels.", "eight", "megabytes"),

    CH(5, "Transparent cutouts", "Chapter five. Transparent cutouts.", ["cutouts"], "cutouts"),
    card("code", "One flag", [["force_rgba", "true"], ["Output", "PNG with an alpha channel"]], "Set force RGBA to true, and you get a PNG with an alpha channel.", "force", "alpha"),
    card("edit", "In the prompt", [["Say", "which areas become transparent"], ["Leave off", "consistent_edit"]], "In the prompt, say which areas should be transparent, and leave consistent edit off.", "areas", "off"),
    card("check", "Check it", [["Alpha 0", "fully transparent"], ["Alpha 255", "fully opaque"]], "Then read the alpha channel, for example with Pillow in Python. Zero is fully transparent, two fifty five is fully opaque.", "Pillow", "opaque"),
    card("star", "Use cases", [["Product shots", "drop on any background"], ["Stickers and logos", "for thumbnails"]], "Cutouts are handy for product shots on any background, or stickers for your thumbnails.", "product", "stickers"),
    vs("Ask for transparency while refining", "Refine first, cut out last", "When you refine a normal image, leave force RGBA off and don't ask for a transparent background.", "refine", "off"),

    CH(6, "Limits and where it runs", "Last chapter. Limits, and where it runs.", ["Limits"], "Limits"),
    card("chart", "Output size", [["Total pixels", "512x512 to 2048x2048"], ["Aspect ratio", "1:8 to 8:1"]], "Output images range from five twelve by five twelve to two thousand forty eight square, in aspect ratios from one to eight up to eight to one.", "five", "eight"),
    card("globe", "Regions", [["Asia", "Singapore, Beijing, Hong Kong, Tokyo"], ["West", "US Virginia, Frankfurt"]], "It's deployed in Singapore, Beijing, Hong Kong, Tokyo, US Virginia and Frankfurt.", "Singapore", "Frankfurt"),
    card("wallet", "Price", [["Check", "the Qwen-Image 3.5 pricing page"]], "Prices are on Alibaba's pricing page, so check it before you run big batches.", "pricing", "batches"),
    card("code", "Quick checklist", [["Key + workspace", "set up first"], ["Model", "qwen-image-3.5"], ["Download", "within 24 hours"]], "Quick checklist: set up your key and workspace, call qwen image three point five, and download results within a day.", "checklist", "download"),
    b("verdict", dict(items=[dict(who="Student", when="try one quoted-text poster"), dict(who="Creator", when="chain edits for thumbnails and variants"),
                             dict(who="Business", when="batch product cutouts as PNGs")]),
      "Students: try one poster with quoted text. Creators: chain edits for thumbnails and variants. Businesses: batch product cutouts as transparent PNGs.", "Students", "Businesses"),
    lst(["Quote the exact text", "Send the previous image to edit", "force_rgba for cutouts"], "Recap: quote the exact text, send the previous image for each edit, and use force RGBA for cutouts.", "quote", "cutouts"),
    B("CTA", "cta", dict(title="Comment below", follow="Omilabs"), "What would you make first with it, a poster or a cutout? Tell me in the comments, and subscribe to Omilabs for AI tools explained simply.", ["comments", "subscribe"], "comments"),
    ],
    thumb=dict(a="Qwen-Image 3.5", b="", top="NEW", hook="QUOTE YOUR TEXT", accent="#FFD23F", colorA="#111111"),
)

if __name__ == "__main__":
    U.SHORTS, U.LONG = SHORTS, LONG
    U.EXTRA = {"ge001r": dict(style="news"), "fp001r": dict(style="news")}
    sys.exit(1 if U.write(os.path.dirname(os.path.abspath(__file__))) else 0)
