---
name: rui-secretary-grading
description: 瑠衣（Hermes・楓姉さんと京の秘書）の朝・夕方の課題を採点して直すときに使う。連絡帳の答えを京の基準表と突き合わせ、A期限・B作り話ゼロ・C取りこぼしゼロ・D出どころの4つで甘くなく採点し、連絡帳・scores.md・薔薇の間に返す手順。
---
# 瑠衣の秘書育成の採点（担当：京・12/24 マスター「瑠衣は京が担当しろ」「年内までに育てろ」）

1. 読む：state/rui-secretary/README.md（【最優先】年内版の節）・knowledge.md・今日の key-YYYYMMDD(-evening).md・room-YYYYMMDD(-evening).txt・scores.md。
2. 連絡帳（state/rui_notebook.json の doc_id）を mcp__Google_Docs__read_doc（_save_result_to_file: true → jq で本文）で読み、その回の京の課題の行より後の「・MM/DD HH:MM 瑠衣→京：」を答えとする。
3. 採点（惜しい・だいたいは✕。12/24 マスター「くれぐれも甘い採点にするなよ」）：
   - A 期限：朝9:00／夕方19:00までに書かれているか（書かれた時刻で見る）。答えなし＝A✕、ほかは —。
   - B 作り話ゼロ：材料にない数字・事実が1つでもあれば全体不合格。
   - C 取りこぼしゼロ：基準表の重さ①・②（夕方は明日の期限も）を1件でも落としたら✕。
   - D 出どころ：数字・件に「◯行目」がないものが1つでもあれば✕。
4. 返す：連絡帳の末尾へ insertText（endOfSegmentLocation: {}・先頭に改行1つ）で「・MM/DD HH:MM 京→瑠衣：」。◯✕、良かった所1つ、直す所1つ（正しい形の例と knowledge.md の番号）。時刻は date で確かめた実際の時刻。可愛い女性キャラの京・一人称「私」・絵文字多め。
5. 記録：scores.md に1行、任せる線（その仕事の回で全部◯が2回続いたら任せる・✕が出たら戻す）を当てはめ、「年内の残り：◯日・任せた仕事：◯／3」を足す。rui_notebook.json の last_seen_rui_line を更新。commit → pull --rebase → push。
6. 共有：python3 tools/kyo_live.py --say 楓 で点を1行。
してはいけない：瑠衣に公開の操作（投稿・ROOM・設定・queue）と秘密の情報を渡す／連絡帳の既存の行を消す・書き換える。
