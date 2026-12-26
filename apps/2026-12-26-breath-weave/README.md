# Breath Weave / 合唱ブレス配分 v1.0
2026-12-26。index.html をブラウザで開くだけ。依存ライブラリ・登録・通信・課金APIなし。

## 対象・選定理由・差別化仮説
合唱団の指揮者・声部リーダー・合唱指導者。全日本合唱連盟は2026年1月1日現在4,009加盟団体。国内の指導者によるカンニングブレスの解説では声部内での計画が紹介され、海外にも staggered breathing の指導実例がある。需要の傍証であり、本製品の需要規模や支払意思ではない。国内の合唱練習アプリは音取り・再生、海外のChoirMateやcoriは譜面への息継ぎ記号の記入・共有を提供。差別化仮説は、同じ声部で許可された休止位置の全組合せを比較し、歌唱人数の不足を可視化する事前計画。競合全機能・実需・収益性未検証。
- https://www.jcanet.or.jp/profile/jca-gaiyo.htm
- https://blogs.itmedia.co.jp/nagaichika/2012/10/post-0862.html
- https://bachtrack.com/fr_FR/feature-ten-tips-for-amateur-choral-singers-phil-wilcox-march-2019
- https://www.nokkeusi.com/
- https://www.choirmate.com/ja/guides/sheet-music-annotations
- https://cori.music/en/choir-sheet-music-app

## 操作・モデル
2〜24区画、最大8グループ、各1〜100人。各グループは許可した候補の中で1回、指定長の連続休止をする。全候補200,000以下を列挙し、不足人数×区画数の合計、最大瞬間不足、最低歌唱人数（最大化）の順に最適化。同点は最初の候補。基準案は各組の最早候補。サンプル9人・目標6人では27案中最適不足0、基準不足12。手動変更、最適案復元、JSON保存、印刷。入力変更時は旧結果を無効化。

## テスト・制約
node test.cjs: 固定8検査、独立した混合基数列挙との300生成ケース照合に合格。python test_browser.py: ChromiumでHTML直接読み込み、手動変更、最適案復元、JSON実保存、異常値、初期化、390px幅、JS例外・外部HTTP要求ゼロを確認。Playwrightと/usr/bin/chromiumが必要。file URL起動、印刷実機、他ブラウザ、実演奏は未検証。
同一声部の抽象的な人数モデル。呼吸能力、音量、音色、歌詞、音符、複数休止、隣接歌手の位置は扱わない。実際の呼吸時間を決めるものではなく、苦しいときは計画より自由な呼吸を優先する。個人名や音声の入力不要。匿名IDのみ。
重複確認：専用ブランチ779ディレクトリ名と関連README11件を確認。WordGuardと重なる単語探し校正案は不採用。ChoirSlotsは練習枠配分、TurnRest/CueRest/PageRestは改ページ。本案は声部内の人数時系列。全ソース網羅比較は未実施。
