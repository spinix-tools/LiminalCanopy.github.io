# Part Witness — 実音照合 / MVP v1.0
2026-12-30。吹奏楽・室内楽の指揮者、編曲者、パートリーダー向け。index.htmlをブラウザで開く。登録・外部依存・通信・録音なし。架空の音列のみ同梱。

## 市場・差別化仮説
- 日本: [トランスノート](https://apps.apple.com/jp/app/id6763399152) は楽器間の移調計算、[Harmo Lens](https://harmo-lens.shotaste.com/about) は複数パートの実音・和音確認、[ToneDrill](https://tonedrill.app/pricing) は管楽器練習支援（月額300円のProあり）。
- 海外: [MuseScore](https://musescore.org/en/handbook/4/transposition) は記譜音・実音の切替、[Transpose Perfector](https://apps.apple.com/us/app/id6835366166) は単音の読み替え練習（日本版もあり）。
- 本案は参照実音列と配布パートの照合、設定移調差と整合する他の差の比較、位置ごとの期待記譜音を一括提示する事前監査。競合全機能、市場規模、支払意思は未検証。専用ブランチ871項目名と関連5 READMEを確認。RangeAccord/Key Truceは音域と移調の最適化、Score Routeは演奏順、Capo Counterpartはギター同音回避、Tuning Relayは持ち替え計画。全ソース比較なし。

## 操作・モデル
参照実音列と `楽器名 | 実音−記譜音の半音差 | 記譜音列` を入力（最大16パート×200位置）。C4=MIDI60、-は休符、異名同音は同一視。位置が揃っている前提。設定差で実音を計算し、音高・オクターブ・休符・範囲外を分類。−24〜+12の整数半音差を全探索し、有音ペアで一致数最大の候補を同点含め提示。ゼロ一致や有音ペアなしでは候補なし。候補は原因の確定ではない。期待記譜音・JSON出力。意図的な和声・オクターブ重複、調号・リズム、実音録音、MusicXML取込は対象外。

## テスト（実行済み）
`node test.cjs`: 437件合格（128 MIDI往復、固定9件、300生成条件の差分ヒストグラムとの比較）。初期例は4パート中1完全一致、延べ11不一致。`python browser_test.py`: Chromium HTML直接注入、入力変更、旧結果無効化、JSON実ダウンロード、異常入力、初期化、同点候補、HTMLエスケープ、390px幅、HTTP通信・JS例外なし。実譜面、他ブラウザ、最大負荷、教育効果は未検証。
