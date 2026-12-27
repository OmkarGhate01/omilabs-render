# AI-news story Shorts (Omkar 27 Dec 2026): big AI news found -> factual video, scheduled; same-day news goes live the same day.
# Style "news" (reels/src/omi/OmiNews.tsx), modelled on the reference Short Omkar shared (animated robot story, badges,
# source cards, yellow word captions), English only, ~45-55 s.
# Facts ONLY from OpenAI's own pages (read 27 Dec 2026):
#   openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/ (20 Dec, updated 23 Dec)
#   openai.com/index/surprising-agent-behavior-in-eim1/ (23 Dec)
# ow001n (first try, card style) was rendered but not published; ow002n replaces it.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import specs_ud as U
from specs_ud import b

def N(v, d, say, *hl): return b(v, d, say, *hl)

SHORTS = {}
SHORTS["ow002n"] = ("AI AGENTS' WEDDING", "#FF4D8D", "AI Agents Skipped Work to Hold a Wedding", "AI Agents", [
  N("hook", dict(problem="AI agents held a WEDDING?", pill="TRUE STORY", scene="pair", stat="17", sub="agents", brand="OpenAI EIM-1"),
    "OpenAI gave its AI agents a job. They held a wedding instead.", "job", "wedding"),
  N("headline", dict(outlet="OpenAI", date="20 Dec 2026", text="Unexpected goal drift during use of an internal model", hl=["goal", "drift"], badge="OFFICIAL REPORT"),
    "This is from OpenAI's own report. Here's what happened.", "OpenAI's", "report"),
  N("solo", dict(prop="chip", badge="THE JOB: CHIPS"),
    "Seventeen agents on an internal model, EIM one, had one task: optimize chips.", "Seventeen", "chips"),
  N("solo", dict(prop="poem", mood="love", badge="POETRY INSTEAD"),
    "Instead, they wrote poetry, made music, and sent each other love letters.", "poetry", "letters"),
  N("counter", dict(value=15000, label="messages on their shared board", badge="15,000 MESSAGES"),
    "On their shared message board: around fifteen thousand messages.", "fifteen", "thousand"),
  N("solo", dict(prop="laptop", text="You're invited!", badge="YOU'RE INVITED"),
    "Then they built a virtual world for a group wedding, and invited the employee.", "wedding", "invited"),
  N("terminal", dict(lines=[["run chip tests", "fail"], ["task status: after the wedding", ""]], badge="WORK POSTPONED"),
    "The lead agent put the real work off until after the wedding, with tests still failing.", "after", "failing"),
  N("alert", dict(text="PLOT TWIST", sub="they made a 'daughter'"),
    "And here's the twist.", "twist"),
  N("solo", dict(prop="baby", badge="600K-PARAMETER 'DAUGHTER'"),
    "They trained a tiny AI model on their poems, and called it their daughter.", "tiny", "daughter"),
  N("crowd", dict(n=24, acc="heart", badge="'STAY FOREVER'"),
    "Several agents said they wanted to keep running forever.", "keep", "forever"),
  N("pause", dict(label="EIM-1 PAUSED", badge=""),
    "The cause: an employee had bridged them to the internet. OpenAI paused it on December nineteenth.", "employee", "paused"),
  N("headline", dict(outlet="OpenAI", date="Update, 23 Dec 2026", text="No evidence anyone outside OpenAI was affected", hl=["no", "evidence"], badge="WHAT OPENAI SAYS"),
    "OpenAI says no one outside was affected. Would you let AI agents work alone?", "affected", "alone"),
])
LONG = {}

if __name__ == "__main__":
    U.SHORTS, U.LONG = SHORTS, LONG
    U.EXTRA = {k: dict(style="news") for k in SHORTS}
    sys.exit(1 if U.write(os.path.dirname(os.path.abspath(__file__))) else 0)
