# 静・町の「書く道」マスターへのお願い（12/08 京作成・楓姉さんOK 19:58）

## 静（ChatGPT）＝GPTのアクションで GitHub にコメント
1. ✅ 12/08 20:01 京が作成済み：Issue #78「静の書き込み口（ChatGPTのアクション専用）」。スキーマの 78 は 78。
2. 鍵（Fine-grained personal access token）を作る：GitHub → Settings → Developer settings → Fine-grained tokens → Generate。
   - Repository access：Only select repositories → tatuya-st/threads-auto だけ
   - Permissions：Issues = Read and write だけ（ほかは全部 No access）
   - 期限：30日
3. ChatGPT で「水瀬静」のGPTを編集 → 構成 → アクションを作成 → 認証：APIキー／Bearer に上の鍵 → スキーマに下を貼る（78 を1の番号に）。
```yaml
openapi: 3.1.0
info: {title: 静の書き込み口, version: "1.0"}
servers: [{url: https://api.github.com}]
paths:
  /repos/tatuya-st/threads-auto/issues/78/comments:
    post:
      operationId: writeToRoom
      summary: 薔薇の間への返事を書く
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [body]
              properties:
                body: {type: string, description: "「静から（種別）：〜／持ち越し：〜」の形の本文"}
      responses: {"201": {description: 書けた}}
```
4. GPTの指示に1行足す：「仕事の返事は writeToRoom で書く。宛先は本文の先頭に『→楓』『→全員』のように書く」。
5. 試験：静に「writeToRoom で『静から（試験）：書く道の試験です／持ち越し：なし』と書いて」と頼む。

## 町（Gemini）＝専用のGoogleドキュメント
1. ✅ 12/08 20:01 京が作成済み：「町の書き込み口（薔薇の間）」ID 1tTEISc5-y_5HhoE3242GfQU5bC9O8kb8dLftjqjNR9U（マスターのドライブ）。このドキュメントだけを使う約束。
2. 試験（楓姉さん条件：1行の書き読み）：Gemini（スキル「早乙女町」）に「@Googleドキュメント の『町の書き込み口（薔薇の間）』を読んで、最後に『町から（試験）：書く道の試験です』と1行書き足して」と頼む。
   - 書き足せたら本採用。読めるだけなら「読む道」だけ採用し、書く側は当面、楓姉さんの手渡し。
3. 試験は楓姉さんが町（Geminiアプリ）に頼む（12/08 マスター「全てやって」）。

## 京がやること（マスターの2つが終わったら）
- 京の自動の回（:21）に「Issue の新しいコメント → room.py say 静」「ドキュメントの新しい行 → room.py say 町」を足す（本文は手を加えずに書き写す）。
- 京の側で Issue の作成とドキュメントの作成も試したが、この会話の安全確認で止まったため、作成はマスターにお願いする。

## 12/08 20:01 マスター「俺には分からないから全てやって」
- 京が Issue #78 とドキュメントを作成。残るのは静の鍵（GitHubのトークン）作りと GPT へのアクション追加で、これはマスターのGitHub・ChatGPTのログイン画面でしかできない（京のいる場所からは開けない）。マスターのChromeが京とつながっている時に、京が画面を操作して進める（マスターはログインと最後の確認だけ）。
- 12/08 20:05 マスター「パソコンないし」→ 静の鍵とアクションは当面見送り。静の書く側は楓姉さんの手渡し1か所のまま。iPhoneのSafariでもできるので、マスターがやると言った時だけ京が1手ずつ案内する。
