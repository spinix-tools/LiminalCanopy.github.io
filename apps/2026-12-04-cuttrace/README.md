# CutTrace / 字幕再編集監査 v1.0 (2026-12-04)

## 目的と市場
対象：動画編集者、字幕翻訳者、講義・インタビューの短尺化担当者。旧字幕を、カット・順序変更・場面再利用を含む新版へ移す。
日本： [BOOTHの字幕時刻補正ツール](https://booth.pm/ja/items/9261230)（2026-11-30公開、500円の製品版）と[アソビバツールズ](https://asobibaworld.com/tools/subtitle-editor.html)は時刻補正の供給例。海外：[Subtitle Edit](https://subtitleedit.github.io/subtitleedit/features/main-window.html) は総合編集、[Cuescribe](https://cuescribe.app/split-subtitles) はカットリストによる再編集字幕出力、[Subtitle Recut Desk](https://pocketlogicprints.itch.io/subtitle-recut-desk) は削除区間と境界判断・履歴出力を提供する。実売上・検索量は未確認。
差別化仮説：任意順序・再利用のある使用区間と、元字幕の一意な使用時間／延べ再生時間を区別。境界ごとに文面を確認し、採用・除外の履歴を保存する。競合と機能重複あり、独占性は未確認。既存リポジトリのsubtitle/caption/SRTコミット検索では該当なし、apps一覧は取得不可。

## 操作
index.html をブラウザで開く。SRTを貼り付けるかUTF-8ファイルを選択。使用区間を秒単位で開始・終了の2列（例 `12 15`）で入力し、並べたい順に記述。再配置を計算し、境界をまたぐ候補の文面・採否を確認する。未確認が残る間はSRT保存不可。監査JSONは途中でも保存できる。元ファイルは変更しない。
上限：SRT 100万文字・2000件、ファイル3MB、使用区間100行、候補5000件。整数ミリ秒、半開区間、等速・単一素材・連続連結。SRTの特殊位置指定、映像照合、EDL/XML、字幕の意味的分割、複数トラックは対象外。重なりは警告であり自動修正しない。元字幕の使用履歴は採否とは独立した映像区間上の候補集計。ネットワーク要求、外部依存、保存用ストレージなし。入力は端末内で処理する。

## 検証
`node test.cjs`：500生成ケースを独立したミリ秒列挙で照合、固定6アサーション、不正入力8件すべて成功。
`python test_browser.py`：Chromiumでサンプル、文面編集後の未確認復帰、SRT/JSON実ダウンロード、不正区間、入力変更時の無効化、390px横溢れ、UTF-8不正入力、JS例外・HTTP要求なしを確認。環境の管理制限でfile URLが拒否されたため同一HTMLをset_contentで検証。実動画・他ブラウザ・最大規模性能・売上は未検証。
