# BalloonOrder / 吹き出し読み順検査
2026-12-14 MVP。index.htmlをブラウザで開くだけ。登録・外部API・通信・永続保存なし。

## 対象・選定理由・差別化仮説
漫画家、同人作家、写植・翻訳担当、漫画教室。出版科学研究所によれば2024年の国内コミック市場は7千億円を突破したが2025年は減少。これは読者市場であり本ツールの市場規模ではない。国内外の制作ガイドは右→左／左→右の読み順と吹き出し配置を重視。CLIP STUDIO PAINTは写植・整列・Story Editor、LetterMyComic（2026-08-01公開）は配置・校正・共同レビュー、Comic Lifeは吹き出し編集を提供。原稿画像を送信せず、配置による読み順の変化を複数条件で比較する軽量な校正ツールとして検索流入・反復利用を狙う。既存競合の全機能・支払意思・利用者数は未確認。
- https://shuppankagaku.com/statistics/comic/
- https://memoriainc.com/blog/manga-fukidashi-haichi
- https://tips.clip-studio.com/en-us/articles/4811
- https://www.clipstudio.net/en/comics-manga/tool/text-balloons.html
- https://lettermycomic.com/blog/introducing-lettermycomic
- https://www.lettermycomic.com/guide
- https://plasq.com/

## 操作・モデル
1コマにつき1〜12枠、0〜100の整数座標。意図順に行を入力し、枠をドラッグして配置。PNG/JPEG/WebP（20MB以下）を背景にできる。最上部の未処理枠の縦中心を基準に差t以下を一段とし、横中心を指定方向にソート（同点は縦中心、行番号）。t=0〜指定上限50の整数を全検査。異なる順番の数、各組の安定・反転・常時逆順、意図順一致条件と順番を表示。JSONには背景画像を含まない。サンプルでは21条件中11一致、2種類の順序、反転1組、常時逆順0組。

## テスト・限界
node test.cjs：固定5アサーション、異常11件、別実装との25,500条件照合に合格。python test_browser.py：Chromiumで方向変更・ドラッグ・JSON実保存・不正入力時の無効化・枠追加・画像読込/解除・390px幅確認に合格。JS例外/HTTP要求0件（HTML直接ロード）。他ブラウザ・読者実験は未実施。縦中心差の範囲は確率ではなく、長方形と段モデルに限定。台詞・しっぽ・人物・吹き出し重なりの意味・コマ間・視線計測は扱わない。座標編集による原稿修正は自動ではない。

## 重複確認
専用ブランチの既存681項目の名称を確認。balloon/manga/吹き出し/comic/読み順のコミット検索はいずれも0件（検索範囲の制約あり）。全既存ソースの網羅比較は未実施。
