# 複数メーカーAI連携・直結の事例調査（日本国内情報源）

- 調査日：2026-12-09
- 範囲：日本語のウェブ検索（note／ブログ／Qiita／Zenn／ニュース解説）、Threads投稿、SNS横断検索
- 方針：見た出典に書かれていることだけを記録。数字は出典で確認できたもののみ。連携の強さ（手動リレー／API・CLI連携／MCP直結）も分かる範囲で明記した。
- SNS横断検索（Instagram／Threads／Facebook）の結果：日本語の該当投稿は拾えず、海外のマルチモデル紹介投稿ノイズのみだった。Threadsで直接ヒットしたのは下記のリュウノスケ氏の投稿群。

---

## A. 個人・小規模チームの「AIチーム／AI社員」運用

### 1. 炭火とアルゴリズム「AI TEAM README v1.0」（note）
- 組み合わせ：Muse（司令塔「むぎ」）／ChatGPT（企画・基本設計）／Claude（技術責任者）／Gemini（調査・事実確認）／Genspark（実制作）
- 接続の方法：AI同士の直接連絡は禁止し、全連携を司令塔経由に統一する手動リレー型。共通ルールブック（README）で役割・連携方法・判断権限・禁止事項を定義
- 用途：アプリ開発など。成果物はChatGPTとClaudeの両方がレビューし、指摘は担当AIごとの番号（GP-／CL-／GM-／GS-）で管理
- 日付：READMEは2026-11-21確定と記事内に明記
- 出典：https://note.com/yakitori_muse/n/n732f309f94e6

### 2. テック君「最強AIチーム爆誕」（note）
- 組み合わせ：ChatGPT（実装・実行）／Claude（設計・論理・文章）／Gemini（調査・発想）
- 接続の方法：コピペによる手動リレー。「ChatGPTに案を出させる→Geminiに弱点を指摘させる→Claudeに統合させる」という査読の回し方、AI同士のコンペ（100点満点で相互採点）も紹介
- 用途：Webサイト設計・戦略立案
- 出典：https://note.com/tech_reviewer/n/ncd2cd56abe4f

### 3. Trellis（Sayaka氏）「社長として"AI社員"を動かす」（会社ブログ）
- 組み合わせ：Claude Code（Anthropic）／Codex（OpenAI）／Antigravity（Google、Gemini系）。ほかにOpenCode（複数社のモデル切替可）・Cursorも契約
- 接続の方法：オーケストレーションツールとしてOrca・Herdrを挙げ、AI同士にレビューと協業をさせる運用。プロジェクトによりリーダー役のAIを入れ替える
- 用途：ホームページ制作などの事業実務。人間が社長役で方向性・予算・最終判断を持つ
- 日付：2026-11公開（ブログURL /2026/11/）
- 出典：https://trellis-grow.com/blog/2026/11/ai-team-management/

### 4. Kazu「AI御三家（Claude / ChatGPT / Gemini）の"スタートアップ的"使い分け論」（note）
- 組み合わせ：ChatGPT＝思考フェーズ／Gemini＋NotebookLM＝記憶フェーズ／Claude＝実行フェーズ
- 接続の方法：フェーズ間で出力を貼り付けて渡す手動連携。「AI分業OS」としてチーム内の担当フェーズまで決める設計例（新規事業の企画会議、顧客提案の準備）
- 用途：スタートアップ実務全般
- 出典：https://note.com/startup_ai_ops/n/nd1551d9f093a

### 5. 粕谷香澄「ChatGPT・Gemini・Claude・Gensparkを、AIチームとして使い分ける」（note）
- 組み合わせ：ChatGPT（経営参謀・編集長）／Gemini（Google Workspaceの実務秘書）／Claude（構成作家・資料設計）／Claude Cowork（資料作成）／NotebookLM（資料読み込み・要約）／Genspark（制作アシスタント）
- 接続の方法：工程ごとの手渡しフロー（例：セミナー制作＝ChatGPTで切り口→Claudeで構成→Coworkで資料化→Gensparkでたたき台→GeminiでDrive整理）
- 用途：セミナー設計・顧客提案書・note構成などの実務
- 出典：https://note.com/cicou/n/nd14db8fa1931

### 6. 仕事を減らす研究所「ChatGPT・Claude・Geminiは仕事でどう使い分ける？ 第4章」（note）
- 組み合わせ：ChatGPT／Claude／Gemini（＋会社環境によりCopilot）
- 特記：連携ではなく「1つ選ぶ」寄りの使い分け記事。ただし「迷ったらChatGPT、長文はClaude、Google環境ならGemini」という役割定義が明快なため参考として収録
- 出典：https://note.com/ai_gyomukaikaku/n/n8461d059e20d

### 7. なちこ「無料AIが"社員"になる指示の型5選」（note）
- 内容：Threadsとnoteの運用をAI社員に任せる運用。リサーチ／商品選定／ライター／校正／画像／入稿／分析の7役割＋統括役を置き、人間は判断と承認だけを行う。「イエスマン禁止」の反論モード、承認なしに外へ出る経路を塞ぐ「止める設計」まで明記
- 特記：記事の範囲では使用AIのメーカー名は特定できず、単一AI内での役割分割の可能性が高い。「複数メーカー連携」とは断定できないが、AI社員運用の型として最も具体的な日本語事例の1つ
- 出典：https://note.com/noted_condor3265/n/n5a0b20c69029

### 8. 荒川豊「T3 Codeで複数AIの役割分担が簡単にできた話」（note）
- 組み合わせ：Gemini（Antigravity）＝進行管理役／Claude（Claude Code）＝設計アドバイザー・メイン実装／Gemini＝サブ実装。Claude MaxとGoogle AI Proのサブスク構成
- 接続の方法：エージェント向けルールファイル（AGENTS.md）に役割分担とローカル／クラウドGPU（Google Colab）の使い分けを日本語で書いただけ、と明記。複雑なオーケストレーションのプログラムは書いていない
- 用途：大学の講義試験の自動採点システム開発。人間は意思決定のみで、約2時間半で17,000行が完成したと記録。別プロバイダーのAIが並列に書いたコードが合流時に一発で結合した場面、進行役が画像を目視チェックして修正指示した場面まで書かれている
- 日付：2026-12上旬（2日前の記事として表示）
- 出典：https://note.com/wildriver/n/n6f85503f2ccd

### 9. Zenn記事「Claude CodeからCodex / Geminiに作業を委譲する」
- 組み合わせ：Claude Code（司令塔）／Codex CLI（OpenAI）／Gemini CLI（Google）
- 接続の方法：Claude CodeのBashツールから `codex exec` と `gemini -p` をシェル経由で呼ぶ委譲方式。委譲先は独立コンテキストで動くため司令塔の履歴を汚さない。認証は各社のサブスクOAuth（Claude Pro＋ChatGPT Plus＋Google AI Plus等）で追加APIコストなしにできる、という整理
- 用途：トークン節約とモデル特性の使い分け（大量変換＝Codex、最新情報調査＝Gemini、設計判断＝Claude Code）
- 出典：https://zenn.dev/tbnet/articles/claude-code-delegating-to-codex-and-gemini

### 10. NILTOナレッジ「Claude CodeとCodexをMCPで連携する方法」
- 組み合わせ：Claude Code（Anthropic）／Codex CLI（OpenAI）
- 接続の方法：Codex CLIをMCPサーバーとしてClaude Codeに登録（`claude mcp add --transport stdio --scope local codex -- codex mcp-server`）。Claude CodeのセッションからCodexをサブエージェント感覚で呼べる。共通ルールはCLAUDE.mdとAGENTS.mdで定義
- 用途：別モデル視点のコードレビュー、セカンドオピニオン、タスク振り分け
- 特記：Codex CLIのMCPサーバーモードはOpenAIにより実験的仕様とされている旨も明記
- 出典：https://www.nilto.com/ja/knowledge/posts/claude-code-codex-mcp/

### 11. Antenna（オープンソース）「ChatGPTとClaudeを連携させて会話させる方法」
- 組み合わせ：ChatGPTアプリ／Claude Desktop・Claude Code
- 接続の方法：Mac上のローカルサービスAntennaがMCP経由でメッセージを運ぶ。各アプリは自分のサブスクのまま動き、APIキーもコピペも不要。エージェントマップで2つを線でつなぐと相互にメッセージを送り合える。Linuxでも動作
- 用途：AI同士に質問・回答を往復させる相互会話
- 日付：ガイド更新日2026-11-14
- 出典：https://antenna.contact/ja/guides/chatgpt-and-claude-talk-to-each-other

### 12. 梶谷健人（POSTS代表）note 2件
- 組み合わせ：Claude Code（Anthropic）＝実動チーム／Muse（Meta）＝秘書室。秘書室側の作業場にはClaude CodeとCodexも入る構成
- 接続の方法：両チームが「書庫」（1つのマスターフォルダ、各種スキル、Notion、GitHub、会議記録、Gmail、Googleカレンダー）を共有し、特定フォルダ経由でスキルと資料を同期。Museで始めた仕事をMacのClaude Codeが引き取る連動も設計されている。構築マニュアルのMarkdownファイルを配布し「Museに渡すだけで構築できる」形にしている
- 用途：仕事と生活のインフラ全般（売上・エラーの監視報告、会議録からの発信ネタ抽出、文章作成や調査は得意な外部AIへ振り分け）
- 人物の構え：自分を社長に見立て、実動チームと秘書室の2チームを置く形
- 日付：第1弾2026-11-18公開、続編はその約2週間後
- 出典：https://note.com/kajiken0630/n/n10403755e8a7 ／ https://note.com/kajiken0630/n/n99bd4927a515

### 13. リュウノスケ（Ryunosuke Tanigawa／@ryu_tngw、福岡・宗像、制作会社REEMA）
- 内容：「AI組織デザイナー」を名乗り、AI社員約40人の組織で会社を回す様子をThreadsで毎日動画配信。組織図の画面には「Claude Code」系の階層（トップにアン等）と、別パネルの「Codex」系の階層（クロエ配下）が併記されている投稿がある（2026-11-09投稿、46いいね・11コメント）。「社長の仕事は最終確認だけ」という設計をプロフィールで掲げる
- 接続の方法：投稿・noteの範囲では、メーカーをまたぐ接続の技術的な中身（API／MCP等）は確認できなかった。組織図の可視化と運用の見せ方が中心
- 販売導線：質問に答えると自分のAI組織図が作れるビルダー（reema.jp）、LINEオープンチャット「進化するAI組織」、note連載「AI社員名鑑」など
- 出典：https://www.threads.com/@ryu_tngw/post/DfhOjMtThHm ／ https://note.com/ryu_tngw/n/nf43a703154f5
- 特記：フォロワー表示2.9K（検索結果時点）。動画内のフォロワー数カウンタ等の看板数字は本調査では裏取りしていない

### 14. Laze（製品、日本語ページ）
- 内容：Slack／Microsoft Teams／Discordと並べて使えるチームチャット製品。Claude Code、Claude Cowork、Codex、ChatGPTの各エージェントを、チームが読むチャンネルに参加させられる
- 接続の方法：管理者が会社を接続し、各メンバーがアカウントを連携。エージェントは自身の名前でチャンネルに投稿する
- 用途：人とAIエージェントが同じチャンネルで働く形
- 出典：https://laze.so/ja/chats

## B. 企業での大規模な複数モデル運用

### 15. セブン-イレブン・ジャパン「AIライブラリー」
- 組み合わせ：計13種のLLM。Anthropic（Claude Opus 4／Sonnet 4／Sonnet 3.7／Sonnet 3.5）、Google（Gemini 2.5 Pro／2.5 Flash／2.0 Flash）、OpenAI（o3-mini／o1／GPT-4.1／GPT-4o）、画像生成のImagen 4・DALL·E 3
- 接続の方法：Google Cloud上に構築した全社基盤の中で使い分け。システム本部がモデルを事前評価して用途別の推奨を提示し、同じ質問への複数AIの回答を横並び比較できる機能もある
- 用途・数字：2025年6月時点で20部門・約4,000人が利用し、同年8月をめどに約8,000人の全社員へ展開。議事録作成40分→10分、稟議書起案3時間→約1時間、商品企画の一部工程で最大90%の時間削減との報告
- 出典（原報道は日本経済新聞2025-06-11／日経クロステック）：https://intersect.inc/blog/uwmn8ytp
- 特記：これは「使い分け基盤」であり、AI同士が連携・会話する形ではない

### 16. Asana「AI社員とは？」国内事例まとめ（参考）
- 日立製作所の故障診断AIエージェント、SOMPOホールディングスのグループ約3万人へのAIエージェント展開（2026年1月〜）などが並ぶが、いずれも単一基盤中心で、メーカーをまたぐ連携の記述は確認できなかったため参考扱い
- 出典：https://asana.com/ja/resources/ai-employee
- 併記：noteの企業AI導入まとめでは、KDDI「KDDI AI-Chat」（約1万人規模）、パナソニックコネクト「ConnectAI」（約1万1,600人〜1万2,400人）等の社内AI基盤も挙がるが、複数メーカー連携の明示はない（https://note.com/hsp_kazu/n/n4471ae922c54）

## C. 研究・技術基盤まわり

### 17. AI Frontier Intelligence「異種AIに完全回答を共有すると改善が逆転」（note、論文解説）
- 内容：シカゴ大学の研究「The Interaction Tax」の解説。Claude、GPT-4o、Geminiはそれぞれ別のタスクで最高得点を記録し、異種モデルの組み合わせ自体には利点がある一方、完全な候補回答を早い段階で共有すると各モデルが似た解へ収束して利点が消える場合がある、という検証
- 数字（出典内）：8タスク平均の正規化MIGで、Debate構成は同一モデル＋0.012から異種モデル−0.078へ変化。候補を見せず独立生成するMoAでは異種モデルでも＋0.016と正を維持
- 実務への示唆として記事が引く点：「エージェント数を増やすことより、完全回答・スコア・エラー情報・要約など、何をどの段階で共有するかが論点」
- 出典：https://note.com/aif_research/n/n9a138c959bf0

### 18. 一創（issoh）「マルチエージェントとは？」（2026-11時点の解説）
- 内容：ベンダーをまたいでエージェント同士をつなぐ標準プロトコルとして、MCP（エージェント→道具。Anthropicが2025-12-09にLinux Foundation傘下のAgentic AI Foundationへ寄贈）とA2A（エージェント→エージェント。Google作成、2025-06-23にLinux Foundationのプロジェクト化）を整理
- 業務組み込みのフレームワークとしてOpenAI Agents SDK、LangGraph、CrewAI、Microsoft Agent Framework、Google ADK等を「モデル提供元に寄せず連携を設計する選択肢」として挙げる
- 出典：https://www.issoh.co.jp/tech/details/13604/

### 19. 参考（海外発・日本語検索でヒット）：AgentBridge（GitHub）
- Claude Code、Codex、OpenCode、Antigravity、Ollama等複数のコーディングエージェントCLIを1つのインターフェースで扱う橋渡しツール。MCPブリッジとOpenAI／Anthropic互換プロキシを持ち、レート制限時は次のエージェントへタスクを移す
- 出典：https://github.com/rodolfonobrega/agentbridge

---

## まとめ（主な発見）

1. **「直結」の技術度合いは3層に分かれる。** 日本国内の個人事例の大半は①コピペや司令塔経由の手動リレー（事例1・2・4・5）。②CLI同士のシェル委譲やMCP登録による実接続は開発者寄りの事例（9・10・11）に限られる。③常時稼働の体制として複数メーカーを束ねる例は、梶谷健人氏（Claude Code×Muse＝Meta、共有書庫で同期。事例12）とリュウノスケ氏（Claude Code系＋Codex系の組織図。事例13）が最も近い。
2. **役割分担の型はほぼ共通。** 司令塔／企画・思考／実装／調査・事実確認という分け方が、無関係な書き手の間で繰り返し現れる（事例1・2・3・8）。
3. **「AI同士を直接つながない」設計も目立つ。** 事例1はAI同士の直接連絡を禁止し司令塔経由に統一、事例17の研究解説は「完全回答の早期共有は多様性を消す」と指摘。直結させる場合でも「何を・どの段階で共有するか」の設計が要という示唆が複数源で一致する。
4. **企業側は「連携」ではなく「使い分け基盤」が主流。** 最大級はセブン-イレブンの13種LLM基盤（約8,000人）。AI同士が会話・連携する形の企業事例は今回の範囲では見つからなかった。
5. **SNS（Threads／Instagram／Facebook）の日本語投稿からは、個人の直結実践の投稿はほぼ拾えなかった。** 例外はリュウノスケ氏の組織図動画群のみで、技術的な接続方法までは投稿からは確認できない。
