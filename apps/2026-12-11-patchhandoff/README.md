# PatchHandoff — DMX移行検算
2026-12-11 | MVP v1.0 | 単体HTML、日本語、通信不要。

## 対象・選定理由
舞台照明スタッフ、ライブハウス、機材レンタル、照明教育。日本の[サウンドハウス](https://www.soundhouse.co.jp/material/dmx/)は機器ごとの機能割付・開始アドレスの同期を解説。海外の[ETC Eos](https://www.etcconnect.com/WebDocs/Controls/EosFamilyOnlineHelp/en/Content/06_Patch/Patch_Patch.htm)はパッチ変更で出力値が変化しうると明示。競合は[Stack Online Tools](https://stackonlinetools.com/ja/calculators/dmx-universe-patch)（重複・空き枠）、[Babylon Labs](https://babylonlabs.tech/tools/dmx-address-calculator)（順次割付）、[nextDMX](https://nextdmx.com/docs/reference/panels/patch/)（モード変更と衝突警告）。2026-12-11調査。市場規模・利用数・支払意思は未検証。

## 差別化仮説
旧・新パッチの正常性だけでなく、変更途中の割付衝突、待ち関係、指定器具の仮退避で解消できるかを検査する。既存卓を置き換えず事前検算に絞る。競合の全機能は未調査で独占性は未証明。専用ブランチ608項目の名称、RFPatch・LuxSwap・StandCue等のREADMEを確認したが全ソースの比較は未実施。

## 使用方法・モデル
index.htmlをブラウザで開き、ID,旧U,旧開始,旧幅,新U,新開始,新幅を1行ずつ入力。1〜100器具、64ユニバースまで。新旧それぞれの重複を検出し、指定仮退避を先に解除、移行可能な器具を順に新範囲へ移す。新範囲同士が互いに重ならないため、移行済み器具は残る器具の新範囲を塞がず、可能な移行を選ぶ順番は成立可否を変えない。停止時は未移行器具と待ち関係を表示。サンプルは仮退避なしで2操作・2器具未移行、Aの仮退避で5操作・全4器具移行。JSON保存・印刷。

論理割付のみ。1器具の解除と配置を不可分の操作と仮定。意図的なアドレス共有、分割器具、追加・削除、最少仮退避探索、DMX値・機能マッピング・実機の安全性は対象外。仮退避は信号停止を保証しない。実機制御、外部API、通信、個人情報収集なし。

## テスト結果（実行済み）
- node test.cjs：単一スロットの300生成ケースを独立全順序探索と照合、8異常入力、6固定・境界ケース合格。各移行を再生して衝突と完了状態を照合。最大100器具。
- python test_browser.py：Chromiumでサンプル、仮退避、JSON実保存、不正入力・重複、旧結果無効化、リセット、390pxの横溢れ検査に合格。JS例外・外部HTTP要求0。file URLは管理者制限のためHTML直接読み込みで代替。実機・印刷結果・他ブラウザは未検証。
