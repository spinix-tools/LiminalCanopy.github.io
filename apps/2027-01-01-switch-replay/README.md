# Switch Replay — 奏法の途中再生検査
2027-01-01 / MVP v1.0

**対象・選定理由:** 劇伴・オーケストラDTM制作者、MIDI編集者。途中再生で保持型キースイッチが復元されない場合の発音状態を検査する。日本語圏にも奏法管理の教育・ツールがあり、海外には実際に奏法チェイスを行う製品がある。市場規模・支払意思は未測定。

**競合と差別化仮説:** [Cubase日本語マニュアル](https://www.steinberg.help/r/cubase-pro/15.0/ja/cubase_nuendo/topics/expression_maps/expression_maps_c.html)、[Key Switch Sheet](https://2ndillness.github.io/key-switch-sheet-online-manual/index.html)、[Reaticulate](https://reaticulate.com/)（奏法チェイスに対応）。本MVPはDAWに依存しない複数開始点の事前監査と、既知の状態を復元する最少の補助Kを提示する。既存製品のチェイス機能を置き換えるのではなく検査に特化。調査日2027-01-01。

**使用法:** index.htmlをブラウザで開く。ヘッダーなしのCSV `tick,channel,K/N,MIDI番号` と開始tickを入力。Kは保持型キースイッチ、Nは発音開始。同tickは入力順。既定Kは全ch共通、空欄は不明。最大2000行、50開始点。結果一覧と発音別詳細、開始点を0に移した補助K付き独自CSV、集計CSVを出力する。各開始点は独立に扱う。外部通信・API・録音なし。サンプルは自作。

**モデル:** 通し再生と、開始点で既定状態へリセットするチェイスなし再生を比較。次のK以前に既知の不一致があるchだけに1個の補助Kが必要かつ十分。不明な参照状態は保証しない。発音中切替、ノート長、CC、複数奏法グループ、実機の応答時間、MIDIファイル入出力は非対応。CSVはDAWへの直接読み込みを保証しない。

**検証:** `node test.cjs` 306/306（300生成条件を履歴逆引きと比較、6境界・異常入力）。`python browser_test.py` Chromiumで初期表示、選択、両CSV実ダウンロード、入力更新、リセット、390px幅、例外・外部HTTPなしを確認。file://直接アクセスは検証環境の管理者設定により拒否されたためHTMLをset_contentで試験。実DAW・他ブラウザ未検証。初期例tick600は5発音中3不一致、2補助K。既存apps一覧取得失敗、直近案とdefault branch検索のみで重複監査は限定的。
