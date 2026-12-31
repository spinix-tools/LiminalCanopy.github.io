# Comp Path — テイク接続設計 / MVP 1.0
2026-12-31。index.html をブラウザで開く。外部依存なし。

## 対象・選定理由・差別化仮説
ボーカル・ギター等の録音編集者、宅録DTMユーザー、音楽講師。日本語圏のSleepfreaksのLogic教材（https://sleepfreaks-dtm.com/logic-pro-11/7-logic-pro/）、Ableton日本語マニュアル（https://www.ableton.com/ja/live-manual/12/comping/）、海外のApple公式（https://support.apple.com/en-mt/guide/logicpro/lgcp317d758e/10.7/mac/11.0）、Sound On Sound（https://www.soundonsound.com/techniques/vocal-comping-editing）は複数テイクを選択・編集する実務を示す。差別化仮説は編集そのものではなく、試聴評価を入力し、切替禁止・接続負担・切替回数の制約下で候補を比較すること。市場規模・支払意思・直接競合の網羅は未検証。

## 操作とモデル
1行1フレーズ、先頭列が直前からの切替ペナルティ（Xは切替禁止）、残り2〜8列がテイク評価（Xは使用不可）。0〜100の整数、最大40行。切替予算0〜39。評価合計−切替ペナルティを最大化する動的計画法（フレーズ・最終テイク・切替数）。同点なら少ない切替数を優先し、同一切替数で同点の経路は任意の1案。予算別比較、各行最高点案、CSV出力。接続費は境界ごとに一定でテイクの組合せに依存しない。実音声・聴感・自動編集・DAW連携は対象外。個人名・秘密情報を入力しない。ネット通信、保護音源、外部API、永続保存なし。

## テスト・重複確認
node test.cjs: 独立全列挙300ケース（全予算照合）、固定10検査合格。python browser-test.py: Chromium HTML直接読込、初期例、予算変更、CSV実ダウンロード、無効化、異常入力、復元、390px幅、JS例外・HTTP通信なしを確認。他ブラウザ・実録音・実制作効果未検証。専用ブランチappsの894項目名、関連3 READMEを確認。Take Marginは吹替尺監査、Take Gridは録音枠監査、Contrast Seamは曲間音量差監査。直近のTap Verdict等とも用途が異なる。全既存コードの比較は未実施。
