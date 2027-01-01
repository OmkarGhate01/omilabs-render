# Search-gap batch (1 Jan 2027, Omkar: "make these YouTube Studio top searches, same titles, post in the next 2-3 days"): ids ending in s.
# Titles = the searched phrases (Title Case, same words); the publisher entry carries the exact title, spec titles may be shortened for qa.
# Concept explainers use stable, textbook knowledge (no product prices or launch claims). Product facts reuse pages already checked:
#   Gemini Transcribe 1 (93 languages, files up to 8 hours: blog.google December 2026 recap, checked 31 Dec 2026),
#   Google blog 29 Dec 2026 (Gemini intrusion "involving an employee credential").
# Skipped: "the unlikely innovators podcast" (someone else's show name: a Short with that title would mislead searchers),
#   "practice transformation methods" (healthcare-practice term, off-niche; waiting for Omkar's meaning).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import specs_ud as U
from specs_ud import b, hook, vs, card, flow, lst, stat, web, EL, OAI, GOO, CLA

AI = "#22C55E"
SEC = "#EF4444"


def N(v, d, say, *hl): return b(v, d, say, *hl)


SHORTS = {}
SHORTS["ia001s"] = ("AI BASICS", AI, "Agents in Artificial Intelligence", "Artificial Intelligence", [
  hook("What is an AI agent?", "AI Basics", "EXPLAINED", "4", "parts of every agent", "An agent in artificial intelligence? Anything that senses, decides and acts by itself.", "agent", "acts"),
  flow(["Sense", "Think", "Act", "Repeat"], "Every agent runs one loop: sense the world, think, act, and repeat.", "sense", "repeat"),
  vs("Chatbot: answers and stops", "Agent: keeps acting toward a goal", "A chatbot answers and stops. An agent keeps acting until the goal is done.", "stops", "goal"),
  lst(["Simple reflex: if this, then that", "Model-based: remembers the world", "Goal-based: plans ahead", "Learning: gets better"], "The classic types: reflex, model based, goal based, and learning agents.", "reflex", "learning"),
  card("bolt", "Today's AI agents", [["Brain", "a language model"], ["Hands", "tools: search, email, code"]], "Today's agents use a language model as the brain, and tools as the hands.", "brain", "hands"),
  card("chat", "Example", [["Goal", "book a doctor's call"], ["Agent", "checks calendar, calls, confirms"]], "Like a voice agent that checks your calendar, calls, and confirms. So, is your app an agent yet?", "calendar", "agent"),
])

SHORTS["au001s"] = ("AI SECURITY", SEC, "Authentication Vulnerability", "Authentication", [
  N("hook", dict(problem="One password away from a breach?", pill="SECURITY", scene="solo", stat="1", sub="employee credential", brand="Authentication"),
    "One weak login can open everything. That's an authentication vulnerability.", "login", "vulnerability"),
  N("headline", dict(outlet="Google", date="29 Dec 2026", text="A vulnerability involving an employee credential", hl=["employee", "credential"], badge="REAL EXAMPLE"),
    "Google says a flaw involving one employee credential let an attacker copy Gemini code.", "credential", "Gemini"),
  N("terminal", dict(lines=[["weak or reused passwords", "risk"], ["no multi-factor login", "risk"], ["unlimited login attempts", "risk"]], badge="COMMON HOLES"),
    "The usual holes: weak or reused passwords, no second factor, and unlimited login attempts.", "reused", "unlimited"),
  N("terminal", dict(lines=[["turn on MFA or passkeys", "fix"], ["rate-limit logins", "fix"], ["hash passwords (bcrypt, Argon2)", "fix"]], badge="THE FIX"),
    "The fix: turn on multi factor or passkeys, limit login attempts, and hash stored passwords.", "passkeys", "hash"),
  N("terminal", dict(lines=[["new session ID after login", "fix"], ["keep API keys out of code", "fix"]], badge="FOR AI APPS"),
    "Building an AI app? Issue a new session after login, and never put API keys in your code.", "session", "keys"),
  N("alert", dict(text="YOUR TURN", sub="is MFA on for every account?"),
    "So which of your accounts still has no second factor?", "second", "factor"),
])

SHORTS["pa001s"] = ("PRODUCTIVITY APPS", OAI, "The Ultimate Productivity Apps You Need Right Now", "Productivity Apps", [
  hook("Still doing it all by hand?", "Productivity Apps", "TOP 5", "5", "AI apps, one job each", "Still doing everything by hand? Here are five AI productivity apps, one job each.", "hand", "five"),
  card("chat", "1. ChatGPT", [["Job", "draft emails and plans"]], "One, ChatGPT: paste a messy note, get a clean email or plan.", "ChatGPT", "email"),
  card("book", "2. Claude Projects", [["Job", "keep your files and context in one place"]], "Two, Claude Projects: keep your docs in one project, so every chat knows your context.", "Claude", "context"),
  card("star", "3. Gemini in Gmail", [["Job", "summarize long threads"]], "Three, Gemini in Gmail: summarize a long thread in one click.", "Gemini", "summarize"),
  card("wave", "4. ElevenLabs", [["Job", "turn text into voice"]], "Four, ElevenLabs: turn any script into a natural voice.", "ElevenLabs", "voice"),
  card("search", "5. NotebookLM", [["Job", "ask questions about your PDFs"]], "Five, NotebookLM: upload your PDFs and ask them questions. Which one do you use most?", "NotebookLM", "most"),
])

SHORTS["gi001s"] = ("AI BASICS", AI, "Artificial General Intelligence Podcast", "Artificial", [
  N("hook", dict(problem="Is AGI already here?", pill="AI PODCAST", scene="pair", stat="0", sub="agreed definitions", brand="AGI"),
    "The artificial general intelligence podcast: is AGI already here? Nobody agrees.", "AGI", "agrees"),
  N("pair", dict(text="Narrow AI vs AGI", badge="EPISODE 1"),
    "Today's AI is narrow. AGI means one system that learns almost any task a human can.", "narrow", "any"),
  N("terminal", dict(lines=[["writes code, passes exams", "yes"], ["learns any new job like a person", "not yet"]], badge="WHERE WE ARE"),
    "Models write code and pass exams, but learning any new job the way a person does is still open.", "exams", "open"),
  N("alert", dict(text="THE DEBATE", sub="no agreed test or date"),
    "Labs and researchers don't share one definition, one test, or one date for AGI.", "definition", "date"),
  N("pair", dict(text="Safety first?", badge="BIG QUESTION"),
    "That's why safety research matters now, before systems get more general.", "safety", "general"),
  N("alert", dict(text="YOUR TAKE?", sub="what would prove AGI to you?"),
    "So what would prove AGI to you?", "prove", "you"),
])

SHORTS["ab001s"] = ("A/B TESTING", "#F59E0B", "Trustworthy Online Controlled Experiments", "Online", [
  hook("Is your A/B test lying?", "A/B Testing", "EXPLAINED", "3", "checks before you trust it", "Your A B test says you won? Check these three things before you trust it.", "won", "trust"),
  card("book", "The idea", [["Online controlled experiment", "an A/B test"], ["From the book by", "Kohavi, Tang and Xu"]], "It's from Trustworthy Online Controlled Experiments, by Kohavi, Tang and Xu.", "Trustworthy", "book"),
  card("chart", "1. Sample ratio", [["Planned", "50 / 50 split"], ["Got", "52 / 48? Investigate"]], "One: sample ratio. Planned fifty fifty, got fifty two, forty eight? Something's broken.", "ratio", "broken"),
  card("check", "2. Run an A/A test", [["Same page", "both groups"], ["Expect", "no difference"]], "Two: an A A test, same page for both. A winner means your setup is lying.", "same", "lying"),
  card("warning", "3. Twyman's law", [["Rule", "too good to be true? It usually is"]], "Three: Twyman's law. If a result looks too good to be true, it usually is.", "Twyman's", "true"),
  card("star", "Pick one metric", [["Decide first", "your main success metric"]], "And pick your main metric before the test. What are you testing next?", "metric", "next"),
])

SHORTS["fs001s"] = ("AI VOICE MESSAGE", EL, "A Message from Your Future Self", "Message", [
  hook("Hear a message from future you?", "ElevenLabs", "HOW TO", "3", "steps", "Want a message from your future self, in your own voice? Here's how with ElevenLabs.", "future", "voice"),
  card("edit", "1. Write the letter", [["Start with", "Hey, it's you, ten years from now"]], "Step one: write the letter. Start with: hey, it's you, ten years from now.", "letter", "years"),
  card("users", "2. Clone YOUR voice", [["Tool", "Instant Voice Clone"], ["Only", "your own voice, with consent"]], "Step two: clone your own voice with Instant Voice Clone. Only ever clone your own voice.", "clone", "own"),
  flow(["Text to Speech", "Pick your clone", "Paste letter", "Generate"], "Step three: open Text to Speech, pick your clone, paste the letter, and generate.", "paste", "generate"),
  card("star", "Make it land", [["Add", "a pause before the big line"], ["Save", "the MP3 for next year"]], "Add a pause before the big line, and save the file for next year.", "pause", "save"),
  card("chat", "Your turn", [["First line", "what would future you say?"]], "So what would your future self say first?", "future", "first"),
])

SHORTS["ax001s"] = ("AI BASICS", AI, "Axiomatic System in Artificial Intelligence", "Artificial Intelligence", [
  hook("How does AI prove things?", "AI Basics", "EXPLAINED", "2", "ingredients", "How can artificial intelligence prove something is true? With an axiomatic system.", "prove", "axiomatic"),
  vs("Axioms: facts you accept", "Rules: how you combine them", "Two ingredients: axioms, facts you accept without proof, and rules to combine them.", "axioms", "rules"),
  flow(["Axioms", "Apply rules", "New theorems"], "Apply the rules to the axioms, and you get new true statements, called theorems.", "rules", "theorems"),
  card("code", "Tiny example", [["Axiom", "All humans are mortal. Omkar is human."], ["Theorem", "Omkar is mortal."]], "All humans are mortal. Omkar is human. So, Omkar is mortal.", "mortal", "Omkar"),
  lst(["Expert systems", "Prolog and logic programming", "Proof checkers like Lean"], "AI uses this in expert systems, logic programming, and proof checkers like Lean.", "expert", "Lean"),
  card("check", "Why it matters", [["Every step", "can be checked"], ["Unlike", "a guess from a chatbot"]], "Every step can be checked, unlike a chatbot's guess. So, should AI show its proofs?", "checked", "proofs"),
])

SHORTS["nn001s"] = ("AI BASICS", AI, "Connectionist Models in Artificial Intelligence", "Artificial Intelligence", [
  hook("How do neural networks learn?", "AI Basics", "EXPLAINED", "1", "idea behind ChatGPT", "Why does ChatGPT work? Because of connectionist models in artificial intelligence.", "ChatGPT", "connectionist"),
  vs("Symbolic AI: humans write rules", "Connectionist AI: it learns from examples", "Old AI followed rules humans wrote. Connectionist AI learns from examples instead.", "rules", "examples"),
  flow(["Inputs", "Connected nodes", "Weighted links", "Output"], "It's a network of simple nodes. Each link has a weight, a number for how strong it is.", "nodes", "weight"),
  card("bolt", "How it learns", [["Guess", "compare to the right answer"], ["Fix", "nudge the weights (backpropagation)"]], "It guesses, checks the error, and nudges the weights. That's backpropagation.", "error", "backpropagation"),
  card("book", "Where it started", [["1986", "Parallel Distributed Processing"], ["By", "Rumelhart and McClelland"]], "It took off with Rumelhart and McClelland's nineteen eighty six book.", "Rumelhart", "eighty"),
  card("star", "Today", [["Same idea", "in ChatGPT, Gemini and Claude"]], "Today's language models are giant connectionist networks. Rules or examples: which wins?", "giant", "wins"),
])

SHORTS["sr001s"] = ("SPEECH RECOGNITION", GOO, "Automatic Speech Recognition", "Speech Recognition", [
  hook("How does AI hear you?", "Speech Recognition", "EXPLAINED", "3", "steps from voice to text", "How does your phone turn voice into text? Automatic speech recognition, in three steps.", "voice", "three"),
  flow(["Sound wave", "Audio features", "Model", "Text"], "Your voice becomes a sound wave, then audio features, then a model predicts the words.", "wave", "words"),
  card("chart", "How it's scored", [["WER", "word error rate"], ["Lower", "is better"]], "Quality is scored with word error rate. Lower is better.", "error", "lower"),
  card("warning", "What breaks it", [["Noise", "traffic, music"], ["Accents + names", "rare words"]], "What breaks it? Background noise, strong accents, and rare names.", "noise", "names"),
  card("globe", "Try one", [["Gemini Transcribe 1", "93 languages, files up to 8 hours"], ["Also", "ElevenLabs Scribe, Whisper"]], "Try Gemini Transcribe one, ninety three languages, or ElevenLabs Scribe and Whisper.", "ninety", "Scribe"),
  card("star", "Used in", [["Voice agents", "calls and bookings"], ["Subtitles", "and meeting notes"]], "It powers voice agents, subtitles and meeting notes. What do you transcribe most?", "agents", "most"),
])

SHORTS["ir001s"] = ("AI BASICS", AI, "Inference Rules in Artificial Intelligence", "Artificial Intelligence", [
  hook("How does AI reason with logic?", "AI Basics", "EXPLAINED", "3", "rules to know", "How does artificial intelligence reason step by step? With inference rules.", "reason", "inference"),
  card("code", "1. Modus ponens", [["If", "it rains, the road is wet"], ["It rains", "so the road is wet"]], "One, modus ponens. If it rains, the road is wet. It rains, so the road is wet.", "ponens", "wet"),
  card("code", "2. Modus tollens", [["If", "it rains, the road is wet"], ["Road is dry", "so it did not rain"]], "Two, modus tollens. The road is dry, so it did not rain.", "tollens", "dry"),
  card("code", "3. Resolution", [["A or B", "and not A"], ["So", "B"]], "Three, resolution. A or B is true, A is false, so B is true.", "resolution", "B"),
  lst(["Expert systems", "Prolog", "Theorem provers"], "Expert systems, Prolog and theorem provers all run on these rules.", "Prolog", "rules"),
  vs("Language model: likely answer", "Inference rules: provable answer", "A language model gives a likely answer. Inference rules give a provable one. Which do you trust?", "likely", "trust"),
])

SHORTS["pj001s"] = ("CLAUDE PROJECTS", CLA, "Claude Projects 2.0", "Claude Projects", [
  hook("What is Claude Projects 2.0?", "Claude Projects", "NEW", "1", "coordinator, many threads", "Claude Projects two point oh? Projects now do the work, not just store files.", "Projects", "work"),
  vs("Old: a folder of files", "New: a goal Claude works on", "Before, a project was a folder. Now you give it a goal, and Claude directs the work.", "folder", "goal"),
  flow(["You brief the coordinator", "Threads do the work", "Shared memory"], "You brief a coordinator chat. It sends work to threads, and every thread shares one memory.", "coordinator", "memory"),
  card("code", "With a repo", [["Each thread", "its own branch + cloud session"], ["Threads", "open PRs, run tests"]], "Connect a repo, and each thread works on its own branch, opens pull requests and runs tests.", "branch", "tests"),
  card("check", "You stay in control", [["Pick", "model and effort"], ["Set", "how often it checks in"]], "You pick the model and effort, and how often it checks in with you.", "model", "checks"),
  card("key", "Who gets it", [["Beta", "select Pro and Max users in Claude Code"], ["Later", "all of Claude, Team, Enterprise"]], "It's a beta in Claude Code for select Pro and Max users first. What goal would you hand it?", "beta", "goal"),
])

SHORTS["gz001s"] = ("AI AGENTS", AI, "Agent Gateway", "Agent Gateway", [
  hook("AI agents running wild?", "Agent Gateway", "EXPLAINED", "1", "control point for all agents", "Your AI agents call tools and models with no one watching? You need an agent gateway.", "watching", "gateway"),
  flow(["AI agents", "Agent gateway", "Models, tools, other agents"], "An agent gateway sits between your agents and everything they use, as one control point.", "between", "control"),
  lst(["Checks who each agent is", "Enforces rules and budgets", "Routes to the right model", "Logs every tool call"], "It checks each agent, enforces rules and budgets, routes to the right model, and logs every call.", "rules", "logs"),
  card("warning", "Blocks bad tools", [["Example", "an agent connecting to an unvetted MCP server"]], "It can stop an agent from connecting to an unvetted MCP server.", "unvetted", "MCP"),
  vs("API gateway: routes app requests", "Agent gateway: governs agent traffic", "An API gateway routes app requests. An agent gateway governs what autonomous agents do.", "API", "autonomous"),
  card("book", "Source", [["Definition", "IBM Think: What is an agent gateway?"]], "That's IBM's definition. How many agents are you running without one?", "IBM", "without"),
])

SHORTS["tc001s"] = ("AI WORDS", "#F97316", "Thus Spoke Compute", "Compute", [
  hook("Why does AI say 'compute'?", "AI Words", "EXPLAINED", "1483", "first recorded as a noun", "Why does every AI boss say compute, like it's money? Thus spoke compute.", "compute", "money"),
  vs("Verb: to compute a sum", "Noun: computing power", "You know it as a verb. In AI, compute is a noun: computing power.", "verb", "power"),
  card("chat", "Sam Altman, 2024", [["Quote", "compute is going to be the currency of the future"]], "Sam Altman said compute is going to be the currency of the future.", "currency", "future"),
  stat("1483", "Oxford dates 'compute' as a noun to at least 1483", "It's not new. The Oxford English Dictionary dates the noun to at least fourteen eighty three.", "fourteen", "eighty"),
  card("globe", "The comeback", [["Around 2006", "Amazon's cloud (EC2)"], ["2026", "Merriam-Webster adds the noun"]], "It came back with Amazon's cloud around two thousand six, and Merriam Webster added it in twenty twenty six.", "Amazon", "Merriam"),
  card("bolt", "Every question", [["Each ChatGPT answer", "uses compute"]], "Every time you ask a chatbot something, you use compute. So, is compute the new oil?", "use", "oil"),
])

SHORTS["an001s"] = ("AI AGENTS", AI, "Agent Native", "Agent Native", [
  hook("Ready for AI agents?", "Agent Native", "EXPLAINED", "2", "kinds of users now", "Your app was built for humans. Agent native means it's built for AI agents too.", "humans", "agents"),
  vs("Human-first: buttons and screens", "Agent native: APIs and tools agents can call", "Human first apps have buttons. Agent native apps also give agents tools they can call.", "buttons", "tools"),
  lst(["Clear API or MCP server", "Readable docs and errors", "Safe permissions per agent", "Actions that can be undone"], "That means a clear API or MCP server, readable docs and errors, safe permissions, and undo.", "MCP", "undo"),
  card("chat", "Example", [["You say", "book my usual table for Friday"], ["Agent", "calls the app's booking tool"]], "You tell your agent: book my usual table. It calls the restaurant app's booking tool directly.", "book", "tool"),
  card("warning", "Not the same as", [["AI feature", "a chatbot inside the app"], ["Agent native", "the app is usable BY agents"]], "It's not a chatbot inside your app. It's your app being usable by agents.", "chatbot", "usable"),
  card("star", "Why now", [["2026", "personal agents in Gemini, Claude, ChatGPT"]], "With personal agents everywhere, agents are becoming users. Is your app agent native yet?", "users", "yet"),
])

if __name__ == "__main__":
    U.SHORTS, U.LONG = SHORTS, {}
    U.EXTRA = {"au001s": dict(style="news"), "gi001s": dict(style="news")}
    sys.exit(1 if U.write(os.path.dirname(os.path.abspath(__file__))) else 0)
