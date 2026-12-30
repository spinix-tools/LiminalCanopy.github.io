# Chase Matrix — 奏法再開監査
2026-12-30 / MVP v1.0。index.html をブラウザで開く。通信・登録・依存ライブラリ不要。

## 対象・選定理由・差別化仮説
劇伴・ゲーム音楽・オーケストラDTM制作者。国内Dockpodは途中再生でキースイッチが反映されない問題を解説、SleepfreaksはStudio Oneの奏法管理を紹介。海外PreSonusは長いキースイッチによるチェイス運用、Avidはノート・コントローラーチェイス、Steinbergはラッチ式と保持式の違いを説明。需要の傍証であり、市場規模・支払意思は未検証。差別化仮説：再生開始点ごとの奏法不一致を独立した期待値と照合し、1回の初期化で全発音を修復できるか判定する。DAWを補完する事前監査。

## 操作・仕様
イベントは tick,S/N,奏法（S=切替、N=期待奏法）、既定奏法と開始tick群を入力。最大1000イベント・100開始点・32奏法。同tickではSが先、複数Sは拒否。通し再生、リセット、直前切替追跡、未知状態（入力に現れる全奏法）の最大・最小不一致数を比較。未知状態は各開始点につき一つ固定。最初の切替前の期待奏法が一意で、以後の不一致がなければ、その奏法への初期化で解消可能。JSONと発音別診断を出力。デモは通し再生0件、リセットで3/5開始点に不一致、追跡0/5。

## 検証・制約
node test.cjs：500生成時系列・3500開始条件を独立した最新切替検索と全初期状態探索で検算、デモ・固定/拒否10条件も合格。python test_browser.py：システムChromiumで同一HTMLを直接読み込み、初期例、詳細、JSON実ダウンロード、変更時無効化、競合、不正入力、リセット、390px幅、HTTP要求・JS例外0を確認。
専用ブランチ880項目名と関連README4件を確認。MIDI CutStateは切り出し境界の記録、Switch Windowは切替可能時刻、Switch Bridgeはマップ移行。本作は開始点別の奏法一致と修復可能性。全ソース比較は未実施。
単一ラッチ状態・発音時確定の抽象モデル。実MIDI読込/編集、保持式、切替先行時間、発音中変化、ノート追跡・実音源は対象外。実DAW、他ブラウザ、最大負荷、市場性は未検証。オリジナルの数値デモのみ。外部通信、個人情報収集、追加API課金なし。

## 調査資料（2026-12-30）
- https://dockpod.net/dtm-keyswitch/
- https://sleepfreaks-dtm.com/for-advance-studioone/studio-one-5-new-features/
- https://support.presonus.com/hc/en-us/articles/360024408312-Managing-Key-Switches-in-Studio-One
- https://apps.avid.com/ProToolsHelp/version2025.12/enu/Content/Pro%20Tools%20Reference%20Guide/Part6_MIDI/Note_and_Controller_Chasing.htm
- https://www.steinberg.help/r/cubase-pro/15.0/en/cubase_nuendo/topics/expression_maps/expression_maps_sound_slots_r.html
