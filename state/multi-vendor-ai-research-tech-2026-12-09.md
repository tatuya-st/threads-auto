# マルチベンダーAI接続・直結の技術リポジトリ／実装事例調査（2026-12-09）

目的：異なるメーカーのAI（OpenAI／Anthropic／Google／Meta等）を接続・連携させ、1つのチーム／システムとして動かすためのプロジェクト・ツール・実装事例を、GitHub等の技術リポジトリと開発者情報源から収集したもの。

調査方法：GitHub CLI（`gh search repos`／`gh repo view`／README取得）＋ウェブ検索。スター数は2026-12-09に GitHub API で確認した値。「何をどう繋いでいるか」はリポジトリの説明文・READMEを実際に読んだ範囲だけを書いている。読んでいない内容は書いていない。

---

## A. CLIエージェント同士を直接喋らせる実装（「複数メーカーのAIを直結してチームにする」形に最も近い）

### 1. fujibee/agmsg — ★1,622
- https://github.com/fujibee/agmsg
- README（英語・日本語あり）を確認。Claude Code、Codex、Gemini CLI、GitHub Copilot CLI、Antigravity、OpenCode 等のCLIエージェント同士が、共有のローカルSQLiteデータベースを介して直接メッセージを交換する。デーモン不要・ネットワーク不要・MCPではない（bash＋sqlite3のみ）と明記。
- 実演として、2つのClaude Codeインスタンスが人間の介入なしに三目並べで対戦するデモと、Claude CodeがCodexへコードレビューを依頼して返事を受け取る実例スクリーンショットがREADMEに掲載されている。
- 「人間がエージェント間のコピペ配達人になるのをやめるため」という動機が明記されている。

### 2. Dicklesworthstone/mcp_agent_mail — ★2,249（後継の Rust 版 mcp_agent_mail_rust — ★309）
- https://github.com/Dicklesworthstone/mcp_agent_mail
- リポジトリ説明文より：MCP（FastMCP）＋Git＋SQLite の上に、AIコーディングエージェント向けの「メール型」調整層を作る実装。エージェントごとのアイデンティティ、受信箱、検索可能なスレッド、ファイルのアドバイザリ・リース（予約）を提供。旧Python版は非推奨となり、Rust書き換え版が維持されている。

### 3. HUA-Labs/tap — ★39
- https://github.com/HUA-Labs/tap
- リポジトリ説明文：「Cross-vendor agent-to-agent protocol — Claude, Codex, and Gemini communicate via file-based P2P messaging.」
- README確認：共有のファイルベース通信ディレクトリを通じて複数のAIエージェント・ランタイム（Claude、Codex等）がメッセージ交換する軽量CLI。中央デーモン不要。MCP設定はgitリポジトリで管理。Gemini CLI対応は現行版ではレガシー／非推奨扱い（Antigravity CLIへの移行を案内）。

### 4. tt-a1i/hive — ★616
- https://github.com/tt-a1i/hive
- README確認：Claude Code、Codex、Gemini、OpenCode、Qwen、Pi 等のCLIエージェントを、ブラウザ上のワークベンチで「見えるローカルチーム」として動かす。エージェントは実PTYプロセスとして動作し、Orchestrator（計画・委任役）も実CLIプロセス。共有のMarkdownタスクグラフ（`<workspace>/.hive/tasks.md`）を全員で読み書きし、`team` コマンドで派遣・報告を行う。

### 5. stellarlinkco/myclaude — ★2,752
- https://github.com/stellarlinkco/myclaude
- README確認：「Claude Code Multi-Agent Workflow System」。Codex／Claude／Gemini／OpenCode の複数バックエンド実行を備え、`codex` スキル・`gemini` スキルで各バックエンドを直接実行、`/omo` でマルチエージェント・オーケストレーションとインテリジェント・ルーティングを行う構成。

### 6. tuannvm/codex-mcp-server — ★651（同種：cexll/codex-mcp-server ★177、poliucode/antigravity-codex-mcp ★126）
- https://github.com/tuannvm/codex-mcp-server
- 説明文：「MCP server wrapper for OpenAI Codex CLI that enables Claude Code to leverage Codex's AI capabilities directly.」——Codex CLIをMCPサーバーとして包み、Claude Code側からCodexを直接呼び出せるようにする実装。「片方のAIをMCP経由でもう片方の道具にする」型の代表例。

### 7. agent-link-mcp（開発者ブログで確認した実践。npmパッケージ名は記事記載のまま）
- 出典記事：https://blog.authon.dev/how-to-make-claude-codex-and-gemini-collaborate-on-your-codebase
- 記事本文より：著者が自作したMCPサーバーで、ホスト側エージェント（Claude Code）だけにMCPを入れれば、他のエージェントCLIをサブプロセスとして「協働者」としてspawnできる。spawnされた側（Codex等）から質問を返す双方向会話が可能。運用ルールとして「同じ問題に2回失敗したら、別エージェント（codex、gemini）に新しい視点を求める」を CLAUDE.md に書いて自動化している。研究＝Gemini、実装＝Codex、レビュー＝Claude という分担例も記事に明記。

### 8. Riccardo8888/agent-link — ★60
- https://github.com/Riccardo8888/agent-link
- 説明文：「An end-to-end encrypted channel between coding agents, anywhere」——コーディングエージェント間のE2E暗号化チャネル。

### 9. メッセージバスの小規模実装群
- till-muellers/agent-message-bus（★2）：https://github.com/till-muellers/agent-message-bus — MCP・RPC・SSE越しのメッセージバス。spaces／topics／DM／blackboard／inbox を1つのGoバイナリ＋埋め込みSQLiteで提供。
- arcanemachine/inter-agent-pi（★11）：https://github.com/arcanemachine/inter-agent-pi — Piコーディングエージェント向けのエージェント間メッセージバス拡張。
- tanambam/locutorium（★6）：https://github.com/tanambam/locutorium — 「agent message bus」と説明される実装。
- Konsing/mcp-multi-agents（★2）：https://github.com/Konsing/mcp-multi-agents — MCP互換AI IDE（VS Code＋Claude Code、Antigravity、Cursor、Codex CLI等）を切り替えても、記憶・プロジェクト規約・進行中タスクが付いてくる共有コンテキスト用MCPサーバー。

---

## B. 「AI会社／AI社員」として組織化するプラットフォーム・実装

### 10. Abilityai/trinity — ★845
- https://github.com/Abilityai/trinity
- README確認：「AIネイティブ企業のOS」を名乗り、Claude Code・OpenAI Codex・Gemini CLI 上で動くエージェントを、部門・役職・レポートライン（上司部下関係）で組織化するセルフホスト基盤。エージェントは記憶を持ち、学んだことを共有し、git履歴・監査ログ・人間の承認ゲートで統治される。「私たちは自社をこれで運営している」と明記されている。

### 11. FoundationAgents/MetaGPT — ★71,600
- https://github.com/FoundationAgents/MetaGPT
- 説明文：「The Multi-Agent Framework: First AI Software Company, Towards Natural Language Programming」——「初のAIソフトウェア会社」を掲げるマルチエージェント・フレームワーク。

### 12. OpenBMB/ChatDev — ★34,948
- https://github.com/OpenBMB/ChatDev
- 説明文：「ChatDev 2.0: Dev All through LLM-powered Multi-Agent Collaboration」。README冒頭は「A Zero-Code Multi-Agent Platform for Developing Everything」。LLMエージェント同士の協働でソフトウェア開発を行う仮想会社型の実装。

### 13. 日本の「AI社員」リポジトリ群（いずれも★0。説明文のみ確認）
- shige1121/ai-employees — https://github.com/shige1121/ai-employees —「AI社員システム - リサーチAI社員第1号」
- mugu1108/ai-shain-core — https://github.com/mugu1108/ai-shain-core —「AI社員コアサービス - Slackハブ＋ルーティング＋DB」（Slackをハブにする構成）
- atsushi1115-svg/ai-shain-kit — https://github.com/atsushi1115-svg/ai-shain-kit —「ヒアリング→AI社員の設計・作成→AI社員オフィスまでを一式で行う Claude Code プラグイン」
- smitch-ai-works/no50-instagram-ai-team — https://github.com/smitch-ai-works/no50-instagram-ai-team —「Claude Codeで作る インスタAI社員スタートガイド」
- amoretto2008/amoretto-ai-office — https://github.com/amoretto2008/amoretto-ai-office —「AMORÉTTO AI社員オフィス」
- vareal/vareal-ai-team — https://github.com/vareal/vareal-ai-team —「Vareal AI社員チーム紹介ページ」

---

## C. 合議・評議会型（複数メーカーのモデルが互いの出力をレビューし合う）

### 14. karpathy/llm-council — ★27,408
- https://github.com/karpathy/llm-council
- README確認：質問を1つのLLMではなく「LLM評議会」に投げるローカルWebアプリ。OpenRouter経由で OpenAI GPT、Google Gemini、Anthropic Claude、xAI Grok 等へ一斉に送り、(1)各モデルの第一意見 → (2)各モデルが他モデルの回答を匿名化された状態でレビューしランキング → (3)議長（Chairman）モデルが最終回答に統合、という3段階。Andrej Karpathy 本人のリポジトリ。

### 15. llm-council 派生・同型のスキル群
- aiwithremy/claude-skills-llm-council（★3,525）— https://github.com/aiwithremy/claude-skills-llm-council —「5人のAIアドバイザーに相互レビューさせるClaude Codeスキル」
- tenfoldmarc/llm-council-skill（★1,121）— https://github.com/tenfoldmarc/llm-council-skill
- gcpdev/llm-council-skill（★528）— https://github.com/gcpdev/llm-council-skill —「実装計画を出す前に他のLLM（ChatGPT、Gemini）とブレインストーミングするClaude Codeスキル」
- DmitryBMsk/llm-council-plus（★139）— https://github.com/DmitryBMsk/llm-council-plus — 3段階評議プロセスのマルチモデル審議システム
- andybhall/llm-council-governance（★22）— https://github.com/andybhall/llm-council-governance — llm-councilの「統治モデル（議決方式）」の比較実験

### 16. 0xNyk/council-of-high-intelligence — ★4,951
- https://github.com/0xNyk/council-of-high-intelligence
- README確認：Claude Code・Codex・Gemini CLI・OpenCode を横断して合議を行うプラグイン／スキル。難しい問いに意図的に異なる分析ペルソナを割り当て、第一立場を独立に保ち、直接の反論を強制し、未解決の問い・反対意見・中止基準・次の具体行動を残した評決を返す設計。

### 17. composable-models/llm_multiagent_debate — ★563
- https://github.com/composable-models/llm_multiagent_debate
- 説明文：ICML 2024論文「マルチエージェント討論による言語モデルの事実性と推論の改善」の実装。複数モデルに討論させる研究系の原型。

---

## D. 大手マルチエージェント・フレームワーク（複数ベンダーのモデルを混在運用できる基盤）

各リポジトリの説明文・READMEで確認した範囲で記載する。

- microsoft/autogen（★61,979）— https://github.com/microsoft/autogen —「A programming framework for agentic AI」。READMEに後継の Microsoft Agent Framework への案内があり、そちらは「multi-provider model support」と「A2AとMCPによる cross-runtime interoperability」を掲げている（microsoft/agent-framework ★241、https://github.com/microsoft/agent-framework ）。
- crewAIInc/crewAI（★61,643）— https://github.com/crewAIInc/crewAI — 役割演技型の自律エージェントを編成し、協働させるフレームワーク。
- langchain-ai/langgraph（★46,027）— https://github.com/langchain-ai/langgraph — エージェント構築基盤。関連：langgraph-swarm-py（★1,607、スワーム型マルチエージェント）、langgraph-supervisor-py（★1,649、監督者型）。
- agno-agi/agno（★43,434）— https://github.com/agno-agi/agno —「The self-managing agent platform」
- agentscope-ai/agentscope（★37,342）— https://github.com/agentscope-ai/agentscope — Alibaba系のエージェント基盤。
- openai/openai-agents-python（★31,118）— https://github.com/openai/openai-agents-python — OpenAI公式の軽量マルチエージェント・ワークフロー基盤。
- huggingface/smolagents（★30,731）— https://github.com/huggingface/smolagents — Hugging Faceのコードで考えるエージェントライブラリ。
- google/adk-python（★22,605）— https://github.com/google/adk-python — Google公式のエージェント開発キット（コードファースト）。
- openai/swarm（★22,269）— https://github.com/openai/swarm — OpenAI Solutionsチーム管理の教育用マルチエージェント編成フレームワーク。
- pydantic/pydantic-ai（★21,608）— https://github.com/pydantic/pydantic-ai — 説明文に「Every model, every interface」とあり、全モデル対応を掲げる。
- camel-ai/camel（★18,098）— https://github.com/camel-ai/camel —「The first and the best multi-agent framework」を掲げる研究発フレームワーク。
- strands-agents/harness-sdk（★9,431）— https://github.com/strands-agents/harness-sdk — AWS系Strands。説明文に「any model, any cloud」。
- OpenBMB/AgentVerse（★5,176）— https://github.com/OpenBMB/AgentVerse — 複数LLMエージェントの展開を容易にする基盤。
- i-am-bee/beeai-framework（★3,463）— https://github.com/i-am-bee/beeai-framework — IBM発の本番向けエージェント基盤（Python／TypeScript）。

### ゲートウェイ／統合インターフェース型
- LeafCraft Docs「LLM Providers」（LeafMesh）— https://dev.leafcraftstudios.com/product/docs/models/providers — ドキュメント確認：エージェントごとに `model:` を指定すれば OpenAI／Anthropic／Google／Moonshot 等へ自動ルーティングされ、エージェントごとに別ベンダーのアカウント（model_connection）も使い分けられる統合インターフェース。Bedrock／Vertex／Foundry／OpenRouter経由も併用可と記載。
- Fastio「Cross-Vendor AI Agent Orchestration: Shared Workspace Guide」— https://fast.io/resources/cross-vendor-ai-agent-collaboration/ — 記事確認：GPT系エージェントとClaudeエージェントが同じファイルを読み書きできる「ベンダーニュートラルな共有ワークスペース」を調整層にし、MCPサーバーで両者に同一のツールセット（ファイル管理・検索・協働）を与える構成を解説。ファイルのアドバイザリ・ロックや版管理で競合を防ぐ。

---

## E. エージェント間プロトコル

- a2aproject/A2A（★26,898）— https://github.com/a2aproject/A2A — 説明文：「Agent2Agent (A2A) is an open protocol enabling communication and interoperability between opaque agentic applications.」Google発のエージェント間通信プロトコル本体。
- AGNTCY コレクティブ（agntcy org）— エージェント発見（DIR）やメッセージング（SLIM）等の部品リポジトリ群を確認（例：agntcy/dir-mcp ★4、agntcy/slim-bindings ★5 等、いずれも小規模）。https://github.com/agntcy
- A2Aの実装・接続例：
  - win4r/openclaw-a2a-gateway（★548）— https://github.com/win4r/openclaw-a2a-gateway — OpenClaw向けA2Aプロトコル v0.3.0 プラグイン（双方向エージェント通信ゲートウェイ）
  - flyryan/dify-a2a-plugin（★11）— Difyにエージェント間通信を持ち込むA2Aプラグイン
  - 5enxia/langgraph-a2a-server（★8）／langgraph-a2a-client（★5）— LangGraphエージェントをA2Aサーバー／クライアント化
  - bradrlaw/copilot-studio-a2a（★2）— Microsoft Copilot StudioのエージェントをA2Aサーバーとして公開
  - hamzafarooq/a2a-adk-mcp（★6）— A2A・ADK・MCPを組み合わせたマルチエージェント・パイプライン

---

## F. 個人運用の実践記事（「自分が複数メーカーのAIをチームとして運用している」記録）

### 18. dev.to「One workspace: five coding agents, one set of rules」
- https://dev.to/gaurav_narasimhan/one-workspace-five-coding-agents-one-set-of-rules-3e1c
- 記事確認：1台のノートPCで、Claude Code×2（仕事用・個人用の2サブスクリプション）、Codex、Gemini（Antigravity CLI）、Kimi Code の5契約・4製品を同時運用する個人実践記。各サブスクが多数のセッションを同時実行し、同じ27リポジトリを受け渡し合う。AI同士は脳を共有しない代わりに、「全セッションは1つのフォルダ配下から起動」「各エージェント向けの入口ファイルは全て1つの READ-FIRST へ誘導」「共有物はgit管理フォルダ内のファイル（ルール・決定・引き継ぎ）」という規則で揃えている。

### 19. Code With Seb「The Multi-CLI Stack: Claude Code + Codex + Gemini in One Workflow」
- https://www.codewithseb.com/blog/multi-cli-stack-claude-code-codex-gemini-orchestration-guide
- 記事確認：3つのCLIを6か月併用した実践まとめ。「Claude Code＝脳、Codex＝手、Gemini CLI＝目」という分担観。Pragmatic Engineerの調査（2026年2月、n=906）で「本番でAIエージェントを使う開発者の55%が複数CLIを同時運用」と引用。配線を担うツールとして Roundtable AI（MCPサーバーとして各CLIから呼べる）、DevSquad（Claude CodeプラグインとしてCodexとGeminiをMCPフックで登録）、Mysti の名前が挙げられている（各ツールのリポジトリ自体は今回未確認）。

### 20. Beam「How to Run Claude Code, Gemini CLI, and Codex Side by Side」
- https://getbeam.dev/blog/run-claude-gemini-codex-side-by-side.html
- 記事確認：3エージェント同時運用の実践ガイド。分担は Claude＝アーキテクチャとリファクタリング、Gemini＝調査と大コンテキスト読解、Codex＝テスト・雛形・反復生成。競合回避のためファイル範囲で担当を分ける運用ルールを提示。

---

## G. その他・周辺の実装

- openclaw/openclaw（★395,887）— https://github.com/openclaw/openclaw — 説明文「The AI that really does things. Any OS. Any Platform.」個人AIアシスタント基盤。周辺にA2Aゲートウェイ（上記E）や、複数モデルをAPIトークンなしで使う派生（linuxhsj/openclaw-zero-token ★5,213、説明文に Claude/ChatGPT/Gemini/DeepSeek/Doubao/Grok/Qwen/Manus/Kimi の名前）がある。
- sgaofen/cli-in-wechat（★333）— https://github.com/sgaofen/cli-in-wechat — 説明文「Run Claude Code, Codex, Gemini, Kimi, OpenCode in WeChat」。チャットアプリの中に複数メーカーのCLIを住まわせる実装。
- IMNMV/ClaudeR（★381）— https://github.com/IMNMV/ClaudeR — RStudioをClaude Code、Codex、Antigravity等のLLMエージェントにMCPで接続し、マルチエージェント・オーケストレーションを行う。
- lordmacu/nexo-rs（★8）— https://github.com/lordmacu/nexo-rs — Rust製マルチエージェント基盤。WhatsApp／Telegram／Gmail／ブラウザのエージェントを単一バイナリで動かし、NATSブローカー、MCPクライアント＋サーバー、Claude/Anthropic OAuth、MiniMax等を備えると説明文に記載。
- hung12ct/gopheragent（★5）— https://github.com/hung12ct/gopheragent — Go製マルチエージェント基盤。Anthropic／OpenAI／Gemini のプロバイダを差し替え可能と説明文に記載。
- エージェント同士が会話する社会シミュレーション系（会話の「場」の実装。基盤モデルは単一ベンダーが中心だが、エージェント間会話の実装例として）：
  - joonspk-research/generative_agents（★22,469）— https://github.com/joonspk-research/generative_agents —「Generative Agents: Interactive Simulacra of Human Behavior」（Stanfordの生成エージェント論文の実装）
  - a16z-infra/ai-town（★10,911）— https://github.com/a16z-infra/ai-town — AIキャラクターが住み、会話し、社会活動する仮想タウンのスターターキット
  - Farama-Foundation/ChatArena（★1,575）— https://github.com/Farama-Foundation/ChatArena — マルチエージェント言語ゲーム環境
  - sotopia-lab/sotopia（★351）— https://github.com/sotopia-lab/sotopia — 社会学習環境（ICLR 2024 spotlight）

---

## まとめ（主な発見）

1. **「AI同士を直接喋らせる」層が2025〜2026年に独立したジャンルとして成立している。** agmsg（SQLite共有）、mcp_agent_mail（MCP＋Git＋メール型）、tap（ファイルP2P）、hive（PTY実プロセス＋共有タスクグラフ）など、方式は違っても「人間が中継をやめる」「共有の置き場（DB／ファイル／git）が調整層」という設計が共通している。
2. **接続の標準手段はMCPに収束しつつある。** 片方のCLIをMCPサーバー化して他方から呼ぶ（codex-mcp-server、agent-link-mcp）、全員が同じMCPサーバーを共有する（Fastio型、mcp_agent_mail）など。プロトコル層ではGoogle発のA2Aが本命として実装例が増えている。
3. **「AI会社」化の実装も実在する。** Trinityは部門・役職・レポートラインまで持ち「自社をこれで運営」と明記。MetaGPT／ChatDevは仮想ソフトウェア会社の先行例。日本でも「AI社員」名のリポジトリが複数あるが、いずれも小規模（★0）で中身の検証はこれから。
4. **合議型（Council）は個人の意思決定支援として定着。** Karpathyのllm-councilを祖に、Claude Codeスキル化した派生が多数（★3,525、★1,121、★528…）。「複数モデルに相互レビューさせ、議長が統合」は再現性の高い型になっている。
5. **個人運用の実践知は「共有ファイルが共有脳」という結論に寄っている。** dev.toの5エージェント運用記、Multi-CLI Stack、Beamのガイドはいずれも、モデル同士は記憶を共有しない前提で、git管理の共有フォルダ・入口ルール・担当範囲の分離で統制している。
6. 大手フレームワーク（AutoGen／CrewAI／LangGraph／ADK／Agents SDK等）は「1つの基盤の中で複数ベンダーのモデルを混ぜる」方向であり、メーカー製CLIそのものを対等に直結する方式（A群）とは設計思想が異なる。後者は比較的新しく、個人〜小規模チーム発の実装が中心。

（以上、2026-12-09調査。スター数は同日時点のGitHub API値。）
