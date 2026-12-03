# FlossRoute — 刺繍糸の代用配分
2026-12-03 / MVP / 静的HTML、外部依存なし。

**対象・選定理由:** クロスステッチ愛好家、手芸教室、図案制作者。日本向けDMC公式の図案一覧は706件を表示（調査時点）し、必要糸の注文機能もある。海外の有料Thread OrganizerはGoogle Playで1万以上のダウンロード表示。糸の在庫・代用・購入計画に既存需要の兆候があるが、市場規模・支払意思は未検証。

**競合・差別化仮説:** Needleplyは色の近似検索、JoyStitchは在庫と図案の照合、StitchStashは近似色・数量・買い物リストを提供する。本作は個別の近似色検索ではなく、利用者が許可した代用候補の有限在庫を図案全体で取り合わないよう同時配分する。異なる記号への同色割当を禁止できる。これらの競合に同等の内部最適化がないことまでは確認できていない。

**使用法:** index.html をブラウザで開く。在庫と図案必要量を入力し計算。架空サンプルは指定色のみ240cmの不足を20cmに削減し、A→coral、B→rose とする。各記号は単一の糸コードに固定。代用分は在庫のみ、指定色不足分だけ購入可能。買い足し実効cm、評価点×必要cm、代用記号数の順で辞書式に最小化する。最大24色・8記号・各3代用候補、整数cm。全探索のためこのモデル内で厳密。JSON出力、印刷、入力変更時の結果無効化。外部送信・永続保存・APIなし。

**検証:** `node test.cjs` — サンプル、独立混合基数列挙320比較（160ケース×同色許可/禁止）、不正入力8件、最大65,536候補の境界検査に合格。`python test_browser.py` — Chromiumでサンプル、JSON実ダウンロード、エラー、旧結果無効化、同色許可切替、390px幅、JS例外・外部HTTPゼロを確認。ブラウザテストはHTMLの読み込み方式（set_content）。実際の刺繍、色差・糸量推定、実印刷、他ブラウザ、英語UI、販売かせ数・価格は未検証/対象外。指定色コードは記号間で重複不可。同一コードの区別のみで視覚的コントラストは保証しない。評価点は利用者判断。

**重複調査:** 会話内の先行案とGitHubコミット検索（floss / cross stitch / 刺繍）では直接の重複なし。apps一覧の公開API取得は失敗し、全既存作品との照合は未完了。

**調査資料（2026-12-03確認）**
- DMC日本: https://www.dmc.com/JP/ja/patterns/free-patterns-by-craft/cross-stitch
- Needleply: https://apps.apple.com/jp/app/id1523300974
- JoyStitch: https://joystitch.app/ja
- StitchStash: https://stitchstash.sakustudio.nl/
- Thread Organizer: https://play.google.com/store/apps/details?id=de.isegrim.threadorganizer
