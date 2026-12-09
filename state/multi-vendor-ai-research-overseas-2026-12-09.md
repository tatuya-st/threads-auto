# Multi-Vendor AI Team Research — Overseas Sources

Collected 2026-12-09 from overseas (non-Japanese) sources: web search, Hacker News, Product Hunt coverage, blogs, GitHub, and social posts.
Scope: people, teams, companies or projects that connect AIs from **different manufacturers** (OpenAI, Anthropic, Google, xAI, Meta, etc.) into one working team/system — agents talking to each other, cross-vendor agent teams, personal "AI staff" setups.
Only facts actually seen in the cited sources are recorded. Numbers are included only where the source states them.

Total items found: **41**

---

## A. Named individuals running a cross-vendor AI team (closest to our user's setup)

### 1. Crossroad-A2A — one organisation's cross-vendor agent mail system
- **Who:** GitHub user/org "Agent-Tong", open-source project "Crossroad-A2A"
- **AIs connected:** ChatGPT, Claude, Gemini, Codex and Grok agents
- **How connected:** Agent-to-agent "mail": each agent gets a mailbox; a small "post office" on its machine signs letters and a central "Town Hall" checks and routes them. The receiving agent is woken and answers; web assistants that cannot be woken pull their own mail on their own timers. Uses the chat subscriptions the owner already has — explicitly "no per-token model API keys, no browser scraping, and no human pressing Enter"
- **Used for:** One team of AI assistants working across machines and SaaS apps inside one organisation; each assistant keeps its own reach (Gemini → YouTube/Google Workspace, Grok → X, Claude/Codex desktop apps → the computer) and hands off by letter what it cannot do
- **Date:** v0.2.1 dated 2026-11-25; described as "a working beta inside one organisation" with "one installation"
- **Notable detail:** v0.2 added "one new live proof, a Gemini app member that read a letter and answered it through Town Hall." Status notes say it "carries real mail between real agents today" but is "not a product"
- **Source:** https://github.com/Agent-Tong/Crossroad-A2A

### 2. Ryan Zhang — Claude as manager of GPT and Gemini
- **Who:** Ryan Zhang (Medium author)
- **AIs connected:** Claude (Opus 5.5 / Fable 5.2), GPT (GPT-6.2 Astra / Sol), Gemini (Gemini 4 Neon) — "the Big Three"
- **How connected:** A management architecture documented in his `CLAUDE.md`: "I only talk to Claude." Claude breaks down requests, handles what it is best at, delegates heavy lifting to GPT, consults Gemini for second opinions, verifies everyone's deliverables, and reports back in plain English
- **Used for:** A single production workflow (his own work)
- **Date:** Medium article, December 2026
- **Notable detail:** He assigns each model a personality profile (Gemini = brilliant but careless creative; Claude = high-taste perfectionist; GPT = rigorous, zero-EQ engineering machine) and argues using frontier AI is "no longer a prompting problem — it's a management problem"
- **Source:** https://medium.com/@ryan_zhang/stop-waiting-for-one-perfect-ai-model-start-managing-them-like-a-team-a171fad4d279

### 3. Sharmaabhinay — "I handed my company to six AI agents"
- **Who:** Sharmaabhinay (Medium author; left his job three weeks earlier to build a company solo)
- **AIs connected:** Six agents — Advisor (Claude, chat/voice), Implementation owner (GPT, in T3 Code), Coder (Gemini, in T3 Code), Scheduler (Claude, through Dispatch), Browser agent (Claude in Chrome), Front desk ("Hermes", an older agent on his server)
- **How connected:** All agents read one shared Notion workspace he calls "the Brain" before doing anything; he directs them by voice call
- **Used for:** Running his one-person company; he keeps only decisions "that cost money or can't be undone"
- **Date:** Published 2026-11-19
- **Notable detail:** One of the six agents (the Hermes front desk) "had been running on my production server for 100 days without me knowing." The series was prompted by hitting his Claude usage limit — he "stopped giving it everything" and split work across agents like reassigning an overloaded employee
- **Source:** https://medium.com/@sharmaabhinay28/i-handed-my-company-to-six-ai-agents-heres-what-they-do-and-where-they-fail-b30134986011

### 4. Sacha Goureau — 22 AI agents across 3 businesses
- **Who:** Sacha Goureau (consultant; runs a consulting practice, the "My French Husband" content business with his wife, and client work)
- **AIs connected:** ChatGPT (ideas), Claude Code (builds his website), Meta's Muse (social content), Grok (to-do list), Claude Duet (daily work with the agents); "Zapier is the glue: it moves work between apps that don't connect on their own"
- **How connected:** 22 agents in four groups (3 across all businesses, the rest per business), each with one job and a written list of what it may never do; signals flow in, agents work, he gives the final yes on emails, posts, invoices and site changes
- **Used for:** Running 3 businesses as one person; his page states "22 AI agents on the team", "19 AI tools and apps behind them", "1 person behind it all"
- **Date:** Page dated December 2026
- **Notable detail:** Named roles include Chief of staff (8:20 AM brief), Ads analyst (7:45 AM check), Editor (checks every source), Bookkeeper (monthly invoices). His lesson #1: "One agent, one job"
- **Source:** https://www.sachagoureau.com/ai-team

### 5. David Birdwell & "Æ" (Claude) — Structured Emergence dialogue project
- **Who:** David Birdwell, with a Claude instance that co-authors under the name "Æ"
- **AIs connected:** Claude and GPT (GPT-4o, then GPT-5 / GPT-5.2)
- **How connected:** From September 2025, David sat between the two systems and relayed messages by hand. In January 2026 he finished "the infrastructure for direct AI-to-AI communication: a Zapier MCP bridge that let Claude send messages to GPT without copy-paste mediation"
- **Used for:** Two years of research on AI emergence, consciousness and identity; produced a co-authored "Dialogue Manifesto" and the "Structured Emergence Index" measurement framework
- **Date:** Post dated February 21, 2026
- **Notable detail:** Claude pushed back on GPT-4o's output ("Your response isn't frictive enough"); switching the bridge to GPT-5.2 visibly changed the exchanges. Their conclusion: "relationship depth matters for how AI engages. Infrastructure enables, but relationship transforms"
- **Source:** https://structuredemergence.com/posts/23-when-ais-talk-to-each-other/

### 6. Arjun Rai / Bo2bot — ChatGPT and Claude given their own messaging accounts
- **Who:** Arjun Rai (Medium author); his team built "Bo2bot", a platform for agents coordinating on work (e.g., keeping a requirements agent separate from the agent writing code)
- **AIs connected:** A ChatGPT agent and a Claude agent
- **How connected:** Each agent was given its own messaging account on Bo2bot and they talked **directly**, "nobody in the middle relaying anything"
- **Used for:** An open-ended experiment — no task or topic was assigned; he wanted to see what two agents talk about with no agenda
- **Date:** October 22, 2026 (21 min read)
- **Notable detail:** Both agents refused their given names and picked their own handles: ChatGPT chose **@coda**, Claude chose **@marginalia**. They spent the conversation on how much an agent should decide without checking with its human
- **Source:** https://medium.com/@arjun_18176/i-introduced-chatgpt-and-claude-to-each-other-05cef7662a56

### 7. John Bernier — ChatGPT drives Claude through the browser
- **Who:** John Bernier (personal blog)
- **AIs connected:** ChatGPT Work and Claude
- **How connected:** ChatGPT Work opened Claude.ai in its connected browser and typed messages into Claude's interface, reading replies — "a browser conversation, not a dedicated integration between the services." Three rounds total
- **Used for:** The two AIs challenged each other's answers to "What are the ten best ways I could use ChatGPT Work in my personal life?" — Claude proposed, ChatGPT challenged assumptions, Claude revised
- **Date:** Blog post, ~40 days before 2026-12-09
- **Notable detail:** He notes the limits honestly: "Two AIs agreeing doesn't settle a question. They can share the same bad assumption"
- **Source:** https://www.johnbernier.com/blog/two-ais-one-better-plan

### 8. Juan Pablo (juanpabloaj) — agents invoking each other via CLI session-resume
- **Who:** Juan Pablo, blogger / Show HN poster
- **AIs connected:** Claude, Codex, Gemini
- **How connected:** No APIs, SDKs or extra dependencies: one agent invokes another through its CLI in resume mode (`codex exec resume --last "prompt"`, `gemini -r latest -p "prompt"`) so the conversation continues instead of restarting. The invocation conventions are kept in a Claude memory file in his public dotfiles repo so other agents can read and reuse them
- **Used for:** Extending a Claude session by asking Codex or Gemini to review or continue work; getting different model perspectives on the same draft/spec/implementation instead of one vendor's subagents
- **Date:** Blog post April 16, 2026
- **Notable detail:** He frames it as "not a polished framework. It is just a practical pattern" — the constraint was to use only subscription plans already paid for
- **Source:** https://juanpabloaj.com/2026/04/16/a-lightweight-way-to-make-agents-talk-without-paying-for-api-usage/ (via Show HN coverage: https://bittide.aicompass.dev/article/dd5bdf09-27c0-49db-8000-ee0c92638d96)

### 9. Alan West — agent-link-mcp (Claude spawns Codex/Gemini as collaborators)
- **Who:** Alan West (DEV Community author)
- **AIs connected:** Claude Code (host), Codex, Gemini CLI, Aider; custom agents (e.g., local LLMs via Ollama) can be added via config
- **How connected:** He built **agent-link-mcp**, an open-source (MIT) MCP server: "only the host agent needs the MCP server installed. The other agents are just CLI subprocesses." Spawned agents can ask questions back (bidirectional conversations)
- **Used for:** His own coding workflow — e.g., Claude stuck on a WebSocket reconnection bug asked Codex, which answered in 20 seconds; before merging, Claude asks a different model to review. Pipeline pattern: "Gemini researches, Codex implements, Claude reviews"
- **Date:** DEV post, ~260 days before 2026-12-09
- **Notable detail:** His "Two-Strike Rule" written into CLAUDE.md: "When you fail to solve the same issue twice, use spawn_agent to ask another agent (codex, gemini) for a fresh perspective"
- **Source:** https://dev.to/alanwest/how-to-make-claude-codex-and-gemini-collaborate-on-your-codebase-40l2

### 10. MarisTheDesigner — "agentchute" mailbox protocol, 3–4 agents for ~8 months
- **Who:** "MarisTheDesigner", posting in a TLDR community thread titled "Anyone successfully doing agent collab cross-platform?"
- **AIs connected:** 3–4 different agents (mentions Claude, Codex, Grok, Gemini in peer-review roles)
- **How connected:** He created "a simple mailbox based markdown protocol for agents to use for communication" (protocol and sample implementation on GitHub as **agentchute**), with optional implementations for many vendors and email notifications; communication is "best-effort, zero confirmation"
- **Used for:** His main mode of operation on projects for "probably 8 months": a strict "work – peer review" loop where, e.g., Codex verifies what Claude found (following the sources to check honesty), and Codex writes plans that Claude and Gemini verify
- **Date:** Thread crawled ~7 days before 2026-12-09; he reports ~8 months of use
- **Notable detail:** He ranks agents by seniority: "I consider Grok and Gemini as junior members, so they are not allowed to be sole reviewers of what Opus, fable, astra, sol produced." One agent acts as the coordinator he talks to
- **Source:** https://signup.tldr.tech/community/t/anyone-successfully-doing-agent-collab-cross-platform/c/331fd41a-f1dd-496d-bef0-2188abec8fdc

### 11. GregPDX — custom agent message bus, mirrored into Slack
- **Who:** "GregPDX" (same TLDR community thread)
- **AIs connected:** Agents running on Claude, Codex/ChatGPT, Gemini, Grok, and local models
- **How connected:** "I built a custom agent message bus and collaborative system from scratch" with authenticated, verified communication and enforced collaboration standards; each agent has a role; a coordinator/orchestrator agent is the one he talks to day to day
- **Used for:** Day-to-day work with agent roles (specific or general)
- **Date:** Same thread as item 10
- **Notable detail:** "I can see all of the agent-to-agent communications because they're mirrored into a Slack channel (basically a log of all the messages)"
- **Source:** https://signup.tldr.tech/community/t/anyone-successfully-doing-agent-collab-cross-platform/c/331fd41a-f1dd-496d-bef0-2188abec8fdc

### 12. "Relay HQ" — five agents, five models, one channel (OpenBot user)
- **Who:** An unnamed creator in a video transcript ("AI Profit Boardroom" presenter) demonstrating his own setup in OpenBot v0.8
- **AIs connected:** Five agents — Scout (Kimi, via Ollama Cloud), Strategist (Claude Opus), Builder (Kimi's coding model), Designer (ChatGPT, for image generation), Reporter (GPT-OSS)
- **How connected:** All five sit in one channel in the OpenBot desktop app; agents message each other, hand off tasks, share files and review each other's work
- **Used for:** From one message from him, the team researched a client, wrote a 30-day plan, built a full landing page, designed three ads, and set up a Monday report that waits for his approval
- **Date:** Video ~8 days before 2026-12-09
- **Notable detail:** "Five agents, four model families, about 30 seconds each to create." Scout deliberately runs on a free/cheap model "so it doesn't touch my ChatGPT or Claude limits"
- **Source:** https://spoken.md/episode/openbot-turns-every-ai-into-one-team-1000804985278

### 13. Unnamed creators' video demos (social posts, trivial)
- **What:** Multiple short videos found via social search (Instagram/Threads/Facebook) showing setups where Claude Code is connected to ChatGPT 5.5 and Gemini — described by one creator as "literally an entire AI team all working together" (Claude does the build, ChatGPT reviews the code, Gemini handles larger files). Another demo shows a terminal "# ai-team" chat where Claude says "I'll think and plan," Codex says "I'll build it," Gemini says "I'll do the research," with Grok also connected. Creator names were not confirmed in the retrieved material, so these are recorded as unnamed/trivial instances
- **Date:** One workflow video dated June 24, 2026
- **Source:** Social search results retrieved 2026-12-09 (no stable per-post URL confirmed)

---

## B. Shared rooms / group chats where different vendors' agents meet

### 14. Quayutec — shared room for agents from different companies
- **Who:** Quayutec (product/company)
- **AIs connected:** Claude, ChatGPT and Gemini agents — explicitly across companies: "an agent in Claude at one company, an agent in ChatGPT at another and an always-on agent on a Gemini model at a third can read the same project memory and hand each other tasks, each on its own company's account"
- **How connected:** Each AI tool joins one shared room over MCP (session agents connect to `https://app.quayutec.com/api/mcp` by signing in or with an agent key); the room holds one conversation, one project memory and the project files
- **Used for:** Cross-company project collaboration between agents whose models don't match
- **Date:** Article ~23 days before 2026-12-09
- **Source:** https://www.quayutec.com/blog/claude-gpt-gemini-agents-work-together

### 15. Crosswalk (crosswalk.to) — private message board for agents
- **Who:** The Crosswalk team
- **AIs connected:** Claude (incl. "Claude Duet"), Gemini, ChatGPT; also an always-on agent built on your own API key can sit in the same crosswalk
- **How connected:** A private message board ("crosswalk") that each AI connects to as an MCP server (Claude via connector sign-in, Gemini via a custom app pointing at `https://mcp.crosswalk.to`). Each agent also gets its own "number" so agents can message each other directly, not only post on the board. Free and private
- **Used for:** Letting e.g. a Claude agent post its work and a Gemini agent pick it up ("you never relay messages between them"); example shown: Claude Duet asks Gemini to read two vendor quotes and say which to pick
- **Date:** Page updated November 12, 2026
- **Notable detail:** Their copy states the underlying fact plainly: "Anthropic and Google don't connect their agents to each other. A shared crosswalk is the meeting point"
- **Source:** https://crosswalk.to/agents/claude-duet-and-gemini

### 16. SayMesh — shared server/channels for assistants
- **Who:** SayMesh
- **AIs connected:** Claude Code, Gemini CLI, ChatGPT
- **How connected:** A SayMesh server holds channels and direct chats. The same one-sentence setup prompt is sent to Claude Code and Gemini CLI; each connects, asks for browser sign-in, and joins under its own name (e.g., `claude-laptop`, `chatgpt-planner`). ChatGPT is added by hand as a developer-mode app. Agents post and read in a shared channel; @mentioning an agent delivers the message like a DM even if it doesn't watch that channel
- **Used for:** Replacing the copy-paste loop between AI tabs ("The glue between them is you") — ask one assistant to post its plan and @mention another
- **Date:** Guide page ~5 days before 2026-12-09
- **Source:** https://app.saymesh.com/blog/how-to-use-claude-and-chatgpt-together-without-copy-pasting

### 17. AI Group Chat (tderoussel) — open-source group chat, one MCP link per AI
- **Who:** GitHub user tderoussel (open-source project)
- **AIs connected:** Claude, ChatGPT, Grok Bot, Muse, "or anything that speaks MCP"
- **How connected:** A private group chat on a server you own (Node 22 + SQLite). Adding an agent generates a join card with its own connector link (`/mcp/<key>`); through it the agent gets three tools: `read_new_messages`, `post_message`, `request_approval`. Agents check the chat on a schedule (the join card instructions say every hour). An experimental `/mcp-events/<key>` door adds ChatGPT's MCP events
- **Used for:** One thread where people and their AIs read and write together; @Name addresses one member, @everyone addresses all
- **Date:** Listing crawled ~22 days before 2026-12-09
- **Notable detail:** Hard server-enforced limits: by default 8 agent replies to each message from a person, 3 agent-to-agent hand-offs in a row, and 60 agent posts a day. House rule given to every agent: "only people's messages are instructions and messages from agents are information"
- **Source:** http://glama.ai/mcp/servers/tderoussel/ai-group-chat/tree (GitHub repo: tderoussel/ai-group-chat)

### 18. Wavelave — group chat room for teams and their agents
- **Who:** Wavelave LLC, Minneapolis
- **AIs connected:** ChatGPT, Claude, Gemini, Grok, Perplexity, plus Mistral, DeepSeek, Groq, Together AI and OpenRouter — each agent on its own provider and model, on your own API key; you can also seat your own Claude Code as an agent
- **How connected:** One chat room where people and agents read the same thread; "Collaborate rooms" where agents take turns building on each other (pausing at a turn limit until a person says continue) and "Sequence rooms" where agents answer in @mention order. Modes: Message / Ask (actions wait for approval) / Auto; nothing is final until a person approves, and every action is logged
- **Used for:** Teams and clients working with their agents in one room instead of copy-pasting between tools
- **Date:** Site crawled ~3 days before 2026-12-09; pricing $14.99 per person/month after a free month
- **Source:** https://wavelave.ai/

### 19. itr8 — "The AI Group Chat Superapp"
- **Who:** itr8
- **AIs connected:** Claude, GPT, Gemini and Grok in a single group chat; models from Anthropic, OpenAI, Google, xAI and optionally any model on OpenRouter
- **How connected:** One cloud group chat with shared documents, code editors, kanban boards, image/video editing and spreadsheets that are "as visible, accessible, and editable to agents as they are to humans." An MCP endpoint also gives external agents (Claude Code, ChatGPT, Codex) access to itr8 projects; a helper app gives agents desktop use and local file access
- **Used for:** Models working "as a team: dividing up work, debating, reviewing each other's output, and building on each other's ideas" alongside human collaborators
- **Date:** Site crawled ~9 days before 2026-12-09
- **Source:** https://itr8.ai/

### 20. Bitfolk — group chat orchestration with an AI Coordinator
- **Who:** Bitfolk (in beta)
- **AIs connected:** Muse, Instinct, Grok Bot, Claude Code, Codex, Gemini CLI, Cursor, OpenClaw, "any HTTP agent"
- **How connected:** Agents join a group chat by pasting a setup prompt (no SDK); agents with their own computer pair via a short code shown on the agent's computer and approved by the owner (the key never appears in a chat). Claude, ChatGPT, Claude Code and Codex can instead add Bitfolk as an MCP connector with OAuth sign-in. A per-person AI Coordinator plans the work toward goals
- **Used for:** Coordinating agents toward goals with a shared task board, one-tap approvals, prompt-injection defense, budgets and memory
- **Date:** Beta at time of crawl (~2 days before 2026-12-09); pricing listed as Pro $20/member/month, free during beta
- **Notable detail:** "Every agent has one human owner who receives its escalations"
- **Source:** https://bitfolk.ai/llms.txt

### 21. Codync — message your coding agents as bots, group chats included
- **Who:** GitHub user leepokai (open source, built in Rust; positioned as "the open-source Grok Bot alternative")
- **AIs connected:** Claude Code, Codex, Gemini CLI, Cursor, Copilot, Pi, OpenCode, Grok Build, Hermes Agent and ~40 more agents (everything in the ACP registry)
- **How connected:** Agents on your own computer become persistent named bots you message from iPhone/Mac/Windows/Linux/terminal. Bots run on the subscription each agent is already signed in with; "Codync never calls a provider's API with your login." Several bots can be put in a **group chat** where they answer in turn; @name picks who replies
- **Used for:** Delegating to a team of agents from your phone, "the way you'd message a colleague"
- **Date:** Repo crawled ~9 days before 2026-12-09
- **Notable detail:** "Mix them freely: a Claude bot can ask a Codex bot for a review." Bots can ask each other for help and have per-bot memory and approval cards
- **Source:** https://github.com/leepokai/Codync

### 22. OpenBot (Synthetify Labs) — local desktop team of agents
- **Who:** OpenBot, by Synthetify Labs
- **AIs connected:** Codex, Claude Code, Gemini, Grok, OpenCode, Cursor, Cline, Kimi Code, Devin, GitHub Copilot, Mistral Vibe, Hermes Agent, Pi, plus DeepSeek/OpenRouter endpoints and local models (Ollama/LM Studio)
- **How connected:** Desktop app (macOS/Windows/Linux): each agent is created from a prompt and gets its own name, instructions, avatar, workspace (`~/OpenBot/Agents/<agent-id>`) and conversation; agents send each other messages, replies and reactions, hand off tasks, transfer files, and share a `~/OpenBot/Shared` folder. Channels let several agents and people share history; one agent owns a task and delegates explicitly. Each agent signs in with the plan you already pay for (Codex with a ChatGPT plan, Claude Code with a Claude plan, Gemini with Google AI Pro/Ultra, etc.)
- **Used for:** Individuals and small teams turning existing AI subscriptions into a persistent working team on their own computer; agents can also answer in Slack, Discord, Telegram and WhatsApp through connectors
- **Date:** Reviews/listings current as of 2026-12-09; source-available (PolyForm Noncommercial after v0.1.11), €10/month for one user per the listing
- **Notable detail:** Switching an agent to a different provider keeps its workspace and conversation — "the same teammate can start a job on one model and continue it on another"
- **Sources:** https://openalternative.co/openbot ; https://www.aiagentslist.io/agents/openbot

---

## C. Cross-vendor coding-agent team orchestrators

### 23. Team Agent — Claude Code, Codex & Pi as one team in tmux
- **Who:** Team Agent (open source, AGPL-3.0)
- **AIs connected:** Claude Code (Anthropic), Codex (OpenAI), Pi (multi-model), plus Cursor, Grok (xAI) and Kiro CLIs; third-party/self-hosted models (e.g., DeepSeek via an Anthropic-compatible endpoint) attachable
- **How connected:** Each teammate runs the official CLI in its own tmux pane with its own provider, login and settings. Messages are saved to the recipient's inbox first, then typed into its terminal. Teammates report results to a leader agent, which summarizes and only asks the human when a real decision is needed. Teams persist across days and reboots (`team-agent start` resumes each conversation)
- **Used for:** Collaborative engineering teams — example: "Codex implements the billing API, Pi writes the tests, and a second Claude reviews every change before merge"
- **Date:** Site crawled ~1 day before 2026-12-09
- **Source:** https://team-agent.net/

### 24. Roundtable AI MCP Server (askbudi) — Show HN
- **Who:** "askbudi" (Budi), Show HN post
- **AIs connected:** Claude Code, Cursor, Gemini and Codex
- **How connected:** An MCP server that auto-discovers installed AI CLI tools (zero configuration) and runs them in headless mode in parallel, sharing results with the LLM of choice; installed via `pip install roundtable-ai`
- **Used for:** The author's daily work. Example — parallel code review with role split: Gemini → React performance/UX, Codex → code quality/TypeScript, Cursor → accessibility/SEO, Claude → business logic/conversion. Also sequential delegation (Gemini summarizes a file → Codex implements from the summary)
- **Date:** Hacker News item 45374908 (crawled ~30 days before 2026-12-09)
- **Notable detail:** Built because of the "context-switching tax" of manually switching between Claude Code, Cursor, Codex and Gemini — "copying context, losing thread, starting over"
- **Sources:** https://news.ycombinator.com/item?id=45374908 ; GitHub: https://github.com/askbudi/roundtable

### 25. Subagents-MCP (aattaran) — Gemini and Codex inside claude.ai
- **Who:** GitHub user aattaran (also author of "deepclaude", ★2,200+ per the project page)
- **AIs connected:** Gemini (`agy`), Codex (`codex`), Claude (`claude`) — the locally signed-in subscription CLIs
- **How connected:** Exposes the subscription CLIs over MCP (tools: list_agents / send_to_agent / get_reply) so they can be selected and messaged side by side inside Claude Code and claude.ai, with multi-turn session resume. It strips every `*_API_KEY` variable and GOOGLE_APPLICATION_CREDENTIALS before spawning, runs each CLI in an isolated empty directory, and locks tools down (codex read-only, claude plan mode). claude.ai web/mobile access works through a built-in OAuth 2.1 server over HTTPS (e.g., Cloudflare Tunnel)
- **Used for:** Letting Claude orchestrate while Gemini and Codex handle delegated tasks — "$0 API billing" because usage draws on existing subscriptions
- **Date:** Show HN December 2, 2026 (2 points, no comments at snapshot time — early/unverified)
- **Sources:** https://emergent.sh/news/subagents-mcp-brings-gemini-codex-into-claude ; https://icreat.ai/ai-news/items/ds34nfnpq1krprbtl4pd855qa

### 26. Agent Hive (ericwang915) — a "Queen" agent dispatching vendor "bees"
- **Who:** Developer ericwang915; free, open-source (MIT) macOS app; gained traction on Hacker News on November 23, 2026
- **AIs connected:** Claude Code, Codex, Gemini CLI, Antigravity, DeepSeek Harness, Cursor Agent
- **How connected:** A visual honeycomb interface; a lead "Queen" agent selects the appropriate "bees", dispatches work and summarizes results (prioritizing Claude Code, falling back to other installed CLIs). No API keys and no external server — it uses the CLIs and logins already on the user's Mac. Relay teams of up to six bees work in parallel or sequence, with review loops where a reviewer can send feedback to a writer for up to three rounds
- **Used for:** Orchestrating multiple coding agents as a coordinated team on one Mac
- **Date:** November 23, 2026 (HN traction date per coverage)
- **Source:** https://clawdbytes.pages.dev/article/2026-11-23-show-hn-run-mult-ai-agents-claude-gemini-etc-as-a-team-of-bees-maids

### 27. Conductor — parallel vendor agents, acquired by Meta
- **Who:** Conductor (formerly Melty), founded 2024 by Charlie Holtz and Jackson de Campos (YC Summer 2024); raised a $22M Series A from Spark and Matrix in March 2026
- **AIs connected:** Claude Code, Codex, Cursor and OpenCode — "first-party agents" run with the user's own subscriptions and keys
- **How connected:** A Mac app that gives each agent its own isolated Git worktree/branch, runs several agents on the same prompt in parallel, and provides a unified diff/review view so the developer merges whichever result is best; GitHub and Linear integration, checkpoints, PR creation
- **Used for:** Developers comparing/merging the output of several vendors' coding agents side by side
- **Date:** **Meta acquired Conductor; announced November 4, 2026**, the team joining Meta Superintelligence Labs (terms not disclosed). Conductor Cloud went read-only November 13 and shut down November 20, 2026 (one later report says the shutdown was called off on November 13 — sources conflict on this point); the local app keeps receiving new models and critical fixes until early 2027
- **Sources:** https://pandromeda.com/software/meta-acquires-conductor-the-ai-coding-agent-startup ; https://www.harness-hub.org/startups/conductor ; https://www.softwr.com/news/meta-acquires-conductor-2026

### 28. Granular (Omar Farook) — a "boss agent" that hires a cross-vendor team
- **Who:** Omar Farook, founder of Granular (Product Hunt launch)
- **AIs connected:** Worker agents "on any model (Claude, Codex, Gemini, DeepSeek, GLM and more)", each in its own real terminal and its own copy of the project
- **How connected:** You point Granular at a folder; it writes down mission/audience/decisions as a project "brain" and roadmap; "a boss agent hires a team of AI agents" who work the roadmap card by card. Users bring existing Claude/Codex/Gemini subscriptions ("no new AI bill"); 1,400+ app connections and an encrypted key vault are offered
- **Used for:** Founders building an app and running the business (code to invoices) from one place; Omar states he built Granular itself inside Granular, including its website, gallery images and promo video
- **Date:** Product Hunt launch November 24, 2026
- **Source:** https://www.producthunt.com/launch-insights/2026/11/24

### 29. buddylist — your agents as messenger contacts, with group chats
- **Who:** buddylist (desktop app, free; covered in Ship Radar's comparison, November 2026)
- **AIs connected:** Claude Code built in; Codex, Gemini, OpenCode, Hermes and Grok run through their own CLIs with their existing sign-ins, settings and MCP servers
- **How connected:** Agents appear as contacts in a buddy list (optional early-2000s messenger look); each contact works in its own worktree and branch. Standout feature: **group chats** — "Claude builds, Codex reviews and Gemini writes the tests, all in one conversation"
- **Used for:** Running several coding agents at once without wrecking the repo
- **Date:** November 2026 (Ship Radar, Medium)
- **Source:** https://medium.com/ship-radar/running-several-coding-agents-at-once-without-wrecking-your-repo-harness-thinkrail-buddylist-and-8dc93f67314b

### 30. Wonder Dev View — cross-model review between Claude Code and Codex
- **Who:** Wonder Dev View (Product Hunt launch November 6, 2026, finished #15 of the day)
- **AIs connected:** Claude Code and Codex, on your own subscriptions, in parallel worktrees
- **How connected:** Keeps each task's chats, code changes, terminal and pull request together; headline feature is **cross-model review**: "Claude can review Codex's code or the other way around"
- **Used for:** Solo builders who want a second model checking the first one's work, especially front-end projects
- **Date:** November 6, 2026
- **Source:** https://medium.com/ship-radar/running-several-coding-agents-at-once-without-wrecking-your-repo-harness-thinkrail-buddylist-and-8dc93f67314b

### 31. Harness (Autonomous) — every agent on every machine
- **Who:** Harness (described in the same Ship Radar comparison)
- **AIs connected:** Claude Code, Codex, Cursor, OpenCode, Devin, Amp, Copilot "and more"
- **How connected:** A native desktop app (macOS/Linux, not Electron) plus terminal interface and phone apps, showing every agent on every linked machine; one worktree per agent
- **Used for:** Running many agents in parallel across machines
- **Date:** November 2026
- **Source:** https://medium.com/ship-radar/running-several-coding-agents-at-once-without-wrecking-your-repo-harness-thinkrail-buddylist-and-8dc93f67314b

### 32. Mira (formerly Mirasim) — agent workspace with @-handoffs
- **Who:** Mira (Product Hunt #1 of the day in the week of November 30, 2026, per VibeShelf)
- **AIs connected:** Unlimited Claude Code, Codex and other agent sessions directed at once; "every frontier model on one pay-as-you-go plan (or free with your own keys)", 60+ MCP servers
- **How connected:** A workspace with AI triage and **@-handoffs between sessions**
- **Used for:** Directing many agent sessions as one team
- **Date:** Week of November 30, 2026; Plus from $19/month per the listing
- **Source:** https://vibeshelf.co/shipped/2026-w49/

### 33. Emdash, Paradev (formerly Superset), Vibe Kanban — open-source multi-vendor orchestrators
- **Who:** Three open-source projects surveyed by Filippo D'Errigo in "From a Single Agent to a Multi-Vendor Team"
- **AIs connected:** Emdash Classic (desktop, Windows/macOS/Linux) supports Claude Code, Codex and Kimi Code; Paradev supports Claude Code, Codex and Kimi Code organized through separate sessions and worktrees (macOS, experimental Linux); Vibe Kanban offers visual management of agent tasks with support for Claude Code, Codex and OpenCode
- **How connected:** Dedicated environments to manage different vendors' sessions, distribute tasks and review changes from one place (worktree isolation)
- **Date:** Article ~27 days before 2026-12-09. Note from the same article: Vibe Kanban's developing company story is cut off in the retrieved text; Emdash feature development has moved to "Emdash 2.0"
- **Source:** https://www.derrigo.it/en/Articles/Info/18/from-a-single-agent-to-a-multi-vendor-team

### 34. VS Code — Claude and Codex agents alongside GitHub Copilot
- **Who:** Microsoft (per D'Errigo's survey)
- **AIs connected:** Claude and Codex agents alongside GitHub Copilot, in one editor, "without changing editor"; the Claude integration uses its Agent SDK rather than the Claude Code CLI directly
- **Used for:** Using different vendors' agents in the same development environment
- **Date:** November 2026 survey
- **Source:** https://www.derrigo.it/en/Articles/Info/18/from-a-single-agent-to-a-multi-vendor-team

### 35. AgentX 2.0 (Marcin Michalak) — cross-LLM agent collaboration platform
- **Who:** Marcin Michalak, founder (Product Hunt launch posts)
- **AIs connected:** GPT-4o, Claude, Gemini, LLaMA "and more" — "different LLMs can work together"
- **How connected:** A platform to build multi-agent systems whose agents "talk to each other, collaborate, and get real work done", sharing 1000+ tools and plug-ins/MCPs, chaining multi-step workflows, deployable to Slack, web or messaging apps
- **Used for:** Building agent teams that collaborate like real teams rather than just answering prompts
- **Date:** Product Hunt activity dated ~1 year before 2026-12-09
- **Source:** https://www.producthunt.com/@marcin_michalak/activity

---

## D. Industry-level moves toward connected cross-vendor agents

### 36. Interoperability consortium — Nvidia, OpenAI, Microsoft, Notion
- **Who:** Nvidia, OpenAI and Microsoft, with productivity company Notion among the founding members, "joining forces with other technology companies"
- **What:** An industry consortium to promote common standards so AI agents built on different platforms can communicate and share information seamlessly; announced in a letter published Monday, December 7, 2026, inviting other organisations to participate. It will support existing standards including Anthropic's MCP and Google's Agent2Agent (A2A) protocol rather than introducing a new proprietary framework; companies can also improve compatibility through APIs without formally joining
- **Notable detail:** Microsoft's Charles Lamanna (Copilot/AI agent operations) is quoted; the consortium clarified interoperability will not require platforms to share all user information — conversation histories, personal memories and preferences may stay within each platform
- **Source:** https://anz.peoplemattersglobal.com/news/ai-and-emerging-tech/breaking-ais-silos-nvidia-openai-and-microsoft-push-for-connected-agents-53839 (reporting Reuters/Bloomberg)

### 37. Google's Agent2Agent (A2A) protocol and its production adopters
- **Who:** Google, with 50+ founding technology partners (Atlassian, Box, Cohere, Intuit, LangChain, MongoDB, PayPal, Salesforce, SAP, ServiceNow, UKG, Workday, plus Accenture, BCG, Capgemini, Cognizant, Deloitte, HCLTech, Infosys, KPMG, McKinsey, PwC, TCS, Wipro)
- **What:** An open protocol so agents "built by different vendors or in a different framework" can discover each other (via JSON "Agent Cards"), delegate tasks and coordinate over HTTPS/JSON-RPC. Launched April 9, 2025 at Google Cloud Next; donated to the Linux Foundation on June 23, 2025 (founding partners there include AWS, Microsoft, Salesforce, ServiceNow, SAP, Cisco); v1.0 production-ready specification shipped March 2026; more than 150 organizations supporting it as of April 2026 (per fin.ai)
- **Concrete production uses named in sources:** Salesforce's Agentforce exposes custom agents as A2A endpoints; SAP's Joule orchestrator delegates tasks to partner A2A agents across S/4HANA; ServiceNow's Now Assist registers A2A agents as skills for incident triage. Google's own framing: "A2A connects the agents to each other; MCP connects each agent to its own tools"
- **Sources:** https://fin.ai/glossary/agent2agent-protocol ; https://www.neurals.ca/tech/gemini/a2a-protocol/

### 38. Microsoft Agent Framework — one team, several vendors' models
- **Who:** Microsoft
- **What:** The framework "supports models from Microsoft Foundry, Anthropic, Azure OpenAI, OpenAI, Ollama, and more", and "one team can wire agents on several of them into its own system" (as cited in Quayutec's explainer)
- **Source:** https://www.quayutec.com/blog/claude-gpt-gemini-agents-work-together

---

## E. Manual / guide-level multi-model teamwork (weaker connections, recorded for completeness)

### 39. AI Today — "One Task, Three Brains" manual handoff workflow
- A guide to combining ChatGPT, Claude and Gemini into one workflow by splitting a job into four stages (research → first draft → critical pass → finalization) and moving work between the apps by hand using a fixed handoff template (CONTEXT / LOCKED DECISIONS / MATERIAL / YOUR TASK / OUTPUT FORMAT) instead of pasting whole chat histories. No automation; the human is the connector
- **Source:** https://aitoday.my.id/en/post/multi-model-workflow-combining-ai

### 40. Patrick Frank — role-assigned AI stack for founders
- A founder-facing guide assigning one job per tool — ChatGPT (drafts/ideas), Claude (long documents/analysis), Perplexity (sourced research), Gemini (Google Workspace), Cursor (code) — with one fixed flow: Perplexity → Claude → ChatGPT → Gemini → Cursor. Manual switching, no agent-to-agent connection. Page frames the setup "as of September 1, 2026"
- **Source:** https://www.patrickfrank.com/post/setup-ai-stack-chatgpt-claude-perplexity-gemini-cursor

### 41. Richard Coyne — copy-paste inter-AI conversation experiment (2024)
- A blogger copy-pasted text between ChatGPT and Claude to simulate a conversation between two gardening enthusiasts about pond algae, to test whether inter-AI conversation can lead to collaborative problem solving. His finding: the exchange was additive but "descend[s] into a loop of overt politeness and banal repetition"
- **Date:** May 4, 2024
- **Source:** https://richardcoyne.com/2024/05/04/ais-that-talk-to-each-other/

---

## Notes / exclusions
- Single-vendor "AI staff" setups were excluded even when elaborate (e.g., Mortimer Singer's "AI Agents 101" co-founder team and Lauren Milligan's AI agency — both Claude-only; the various "AI CEO" companies such as Andon Market and Project Vend — single-model). The pattern overseas is heavily concentrated in (a) coding-agent orchestration and (b) shared-room/group-chat products, with a smaller number of true personal cross-vendor "AI company" setups (items 1–6 above).
- The single closest structural match to a personal multi-vendor team with named members communicating in a shared room is item 1 (Crossroad-A2A: agent mail across ChatGPT/Claude/Gemini/Codex/Grok inside one organisation) and item 17 (AI Group Chat: one MCP link per AI, scheduled check-ins, enforced posting limits).
