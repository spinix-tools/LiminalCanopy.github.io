# FrameCadence / コマ打ち変換監査
2026-12-05 · MVP v1.0

## 対象・選定理由
アニメーター、ストップモーション制作者、編集者。納品fpsが変わる場合、各露出の独立丸めは尺を変え、累積丸めは短い露出を消すことがある。日本では [TOONIQ](https://tooniq.co.jp/tools/) がフレーム換算や尺計算を提供し、[FTBC](https://ftbctools.com/tools/timesheet-anim/) はタイムシート編集を提供。海外では [Toon Boom](https://learn.toonboom.com/modules/basic-concepts/topic/exposure-sheet-timeline-and-timing) が露出と出力fpsの関係を解説、[virt.tools](https://virt.tools/tools/animation-exposure-calculator/) は露出計算、[Flipline Exposure Sheet](https://fliplineexposuresheet.usefulweb.site/) はGIF丸め誤差を表示。調査日2026-12-05。需要規模・課金意欲は未検証。

## 差別化仮説
露出の個別丸め、累積丸め、全露出を最低1フレーム保持する最小最大境界誤差案を比較。総尺は元の時間に最も近い変換先整数フレームに固定（同距離なら切上げ）。保持不能なら最小追加フレーム数を明示。探索は整数誤差の二分探索と単調境界の実行可能性判定。市場での唯一性は未確認。

## 使い方
index.html をブラウザで開く。元・先fps、露出長の列（最大500区間、各1〜10000）を入力し変換。CSV/JSONをローカル保存。23.976/29.97/59.94は正確な1000/1001系。ネット通信・外部API・登録なし。タイムラインは各方式の総長で正規化された模式図で共通時間軸ではない。実動画、音声同期、補間、ドロップフレーム番号、絵の重要度は対象外。保持は露出の存在のみで見た目の等価性を保証しない。

## テスト
`node test.cjs`：400生成標本の独立全探索照合（不能例も含む）、固定例、6不正入力、500区間上限 PASS。
`python test_browser.py`：Chromium（/usr/bin/chromium、Playwright）でHTML直接読込、初期・不能例、CSV/JSONダウンロード、変更時の旧結果無効化、不正入力、390px横溢れ、JS例外・外部HTTP要求0件 PASS。他ブラウザ・実ファイル起動・実制作は未検証。
初期例24→30fps、2f×12：個別丸め36f（200ms超過）、累積・保持30f（最大16.67ms）。60→24fps、1f×8：目標3f、全保持には最低5f追加。

## 重複確認
会話内の先行案と frame rate / stop motion / exposure sheet / cadence / FrameCadence のリポジトリ内コミット検索で直接重複なし。apps一覧取得はディレクトリ非対応、全ソース照合は未実施。
