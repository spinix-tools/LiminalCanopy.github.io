# Fret Constraint — ギター和音の制約監査
2026-12-30 / MVP v1.0。index.html をブラウザで開く。登録・通信・外部依存なし。構成音、最高・最低実音、固定弦/フレット、フレット上限、押弦幅、発音弦数を指定。条件解除の全組合せを比較、上位12フォームの指板表示・合成音試聴・JSON出力。

## 対象・選定理由・差別化仮説
ソロギター編曲者、コードメロディ学習者、講師。日本語圏では O-TO がギター図・絞込・試聴を提供（https://o-to.khufrudamonotes.com/）、ギターコードプレーヤーは Google Play で10万+ダウンロード（https://play.google.com/store/apps/details?hl=ja&id=com.nagisasoft.android.chordsplayer）。海外では Chord! が200万人超の利用者を公称（https://www.getchord.com/）、Chordistry は最高音・最低音・幅等の制約と進行最適化を提供（https://chordistry.gock.net/about）、Reytool はコードメロディの最高音固定探索を提供（https://reytool.com/chord-melody-guitar-arranger/）。2026-12-30確認。既存の探索機能と競合するため、解なしのとき何を諦めれば成立するか、包含関係で最小の解除集合を全件比較できる点を差別化仮説とした。市場規模・本作需要・競合の機能不在・支払意思は未検証。

## モデル・限界
標準調弦、12平均律、0〜15フレット、3〜4種類の全構成音を保持し3〜6弦発音。正のフレットの最大差0〜5。最高音・最低音は弦順でなく実音MIDI、固定弦は弦番号とフレット。最大8通りの解除集合ごとに条件適合フォームを厳密に数え、幅→フレット和→文字列順の上位12件を保存。最小解除集合はその真部分集合で成立しないもの（最少個数とは限らない）。初期例は全条件0、最高音解除14、最低音と固定弦の同時解除24、全解除143。指の本数、セーハ、ミュート、連続運指、実可奏性は評価外。入力は自作/利用権のある内容に限り、既存曲・録音は取得せず、例は一般的和音、音声は合成。個人情報不要。

## テスト・重複監査
- node test.cjs: 独立全列挙100ケース、固定10アサーション合格。
- python browser_test.py: Chromium HTML直接注入で候補選択、音声開始・停止操作、JSON実ダウンロード、入力変更後の無効化、異常入力、候補なし、リセット、390px幅、外部HTTP・JS例外0を確認。初回リセット不具合修正後再合格。実聴・実演奏・他ブラウザ・file URL未検証。PlaywrightとChromiumが必要。
- 専用ブランチapps一覧およびCapo Counterpart、CapoDuet、CapoRoute、FretRepeat、Genkumi、ChordADC、Key TruceのREADMEを確認。二人のカポ、音程測定、共通移調とは目的が異なる。全既存ソースの網羅比較は未実施。
