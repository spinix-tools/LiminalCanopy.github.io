# Branch Pair / 盆栽針金計画
2026-12-28 · MVP v1.0 · index.html をブラウザで開く。依存ライブラリ、登録、通信、自動保存なし。

## 対象・選定理由
盆栽愛好家、教室、小規模の盆栽工房。日本の全日本小品盆栽協会が針金かけを解説し、盆栽ガイドは長さの1.5倍の目安と二本字かけを紹介。海外のBonsai Empireも二本の枝への針金かけを解説し、Bonsai Outletは重量と長さの換算表を提供。国内のわがぼん、海外開発のNebariは手入れ記録を提供。用途の傍証であり、利用者数・市場規模・支払意思は未検証。
- https://shohin-bonsai.or.jp/column/%E5%88%9D%E5%A4%8F%E3%81%AE%E6%89%8B%E5%85%A5%E3%82%8C%E2%80%90%E8%91%89%E5%88%88%E3%82%8A-%E6%95%B4%E6%9E%9D%E3%83%BB-hagari-and-seisi-%E3%83%BB-maintenance-at-early-summer/ （協会の整枝解説）
- https://bonsai-guide.com/posts/bonsai-wire-thickness
- https://bon.wagabonsai.com/
- https://www.bonsaiempire.com/basics/styling/wiring
- https://www.bonsaioutlet.com/bonsai-wire-conversion-chart/
- https://apps.apple.com/jp/app/id6760012296

## 差別化仮説・操作
手入れ日誌や単純な長さ換算ではなく、作業者が許可した二本組から全枝を覆う新品針金の最短切断計画を作る。枝18本まで。枝ID,材質・太さコード,枝長mm,単独固定余長mm と、許可ペアの枝ID,枝ID,接続・固定余長mm を入力。各枝の巻き長は ceil(枝長×係数)。単独には固定余長、ペアには接続余長を加える。部分集合DPで総長最小、同値なら切断本数最小。候補別節約、採用組、太さ別総量、JSON出力。例では1510→1350mm、5→3本。物理的な安全性や太さ・方向・樹勢は評価しない。未使用針金のみ、個人情報不要。競合全機能は未確認。

## 検証
Node.js 737/737（4枝の729通りを独立した辺集合全探索と照合、固定・不正入力・18枝完全グラフ8件）。Chromium 390pxでHTML直接挿入による実操作、例の計算、JSON実ダウンロード、異材質ペア拒否、編集時結果無効化、自己テスト、横溢れなし、HTTP通信・JS例外なしを確認。file:// は管理ポリシーで拒否され、直接ファイル起動は未検証。現物検証、他ブラウザ、実際の削減効果は未検証。
重複監査：専用ブランチ824項目の名称と関連READMEを確認。望遠鏡携行案はFieldKit、非一意パズル案はHintSeal、交信ログ案はLogOffsetとの重複懸念で棄却。全既存コード比較は未実施。
