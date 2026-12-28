# Comma Ledger — 純正律の音程設計
2026-12-28 / MVP。`index.html` をブラウザで開く。登録・外部通信・マイク・外部素材不要。

**対象・選定理由:** 合唱・吹奏楽・弦楽の指導者、作曲家、音楽理論学習者。国内向け Tonica、Harmo Lens は純正律の和音比較、Harmonize は合奏練習を提供。海外 CommaPump はコンマによるピッチ漂移の実演、WebIntonation は音律比較を提供。需要の定性的傍証であり市場規模・支払意思は未確認。
- https://apps.apple.com/jp/app/tonica-ハーモニーのトレーニング/id1003005644
- https://harmo-lens.shotaste.com/about
- https://araisun.com/apps/harmonize/club/
- https://github.com/lukesarfas/commapump
- https://github.com/flappix/web_intonation

**差別化仮説:** 和音内の純正比を保ち、進行全体で共通音の変動二乗和＋重み×根音補正二乗和を最小化する。根音の整数cent格子（±0〜60）、初回0、任意の最終0固定。動的計画法で格子上の大域最適解を求める。最大24長・短三和音。共通音は音高クラス、実際の持続声部やオクターブを追跡しない。聴感の良さや演奏可能性を保証しない。合成音による固定/最適化比較、グラフ、CSV、自己テスト。既存827項目の名称・関連README10件を確認したが全コード・全競合機能の比較は未実施。

**テスト:** Node.js 165/165（160の全経路列挙比較、5の固定・入力検査）。初期例 C Am Dm G C、重み0.15、±40、終端固定で根音 [0,-12,-7,-3,0] cent、共通音変動二乗和500.7658→134.9040 cent²。Chromium 390pxで初期表示、自己テスト、音声開始・停止（API状態）、CSV実保存、入力変更・不正入力・復帰、外部HTTP通信・JS例外なしを確認。file URLは管理制限のためHTML直接挿入で検証。実聴・他ブラウザ・現場検証は未実施。保護楽曲・録音は使用していない。
