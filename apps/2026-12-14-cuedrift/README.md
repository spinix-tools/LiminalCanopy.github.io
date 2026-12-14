# CueDrift / 字幕ずれ診断
2026-12-14 | 無料・外部API不要・日本語UI

## 対象と選定理由
動画編集者、翻訳字幕制作者、教育動画の担当者。国内では一括補正・2点補正の無料ツールに加え、BOOTHで500円の2点補正製品（2026-11-30公開）が出ている。海外のSubtitle Editは2点同期、多点同期、音声認識によるジャンプ補正も備える。実需の間接的な兆候であり、売上や支払意思は未確認。
- 国内: https://www.ixam.net/tools/srt-time-shift/ （一定シフト）
- 国内: https://booth.pm/ja/items/9261230 （有料2点補正）
- 海外: https://subtitleedit.github.io/subtitleedit/features/visual-sync.html （2点同期）
- 海外: https://github.com/SubtitleEdit/subtitleedit/blob/main/docs/features/point-sync.md （多点同期）
- 海外: https://github.com/SubtitleEdit/subtitleedit/blob/main/docs/features/improve-time-codes.md （ずれの種類と補正）

差別化仮説: 自動同期の精度競争ではなく、同じ人手基準点で一定シフト・線形補正・指定境界前後の一定シフトを比較し、残差と1点除外予測誤差からモデルの選択を支援する軽量監査ツール。競合に類似機能はあり、世界初とは主張しない。会話内の過去10案と機能は異なる。GitHubのapps一覧取得は失敗、subtitle/caption/retime/字幕のコミット検索は各0件（全作品との重複は未確認）。

## 使用法
index.htmlをブラウザーで開く。サンプルは最初から入力済み。UTF-8 SRTを読み込み、映像で確認した字幕の通し順と正しい開始秒を4〜100点入力する。編集境界を元字幕の秒数で指定すると、前後2点以上ある場合に第3モデルも比較する。モデルを明示選択し、補正前後を確認してSRT保存。最大5000字幕、ファイル2 MiB。入力変更時に結果は無効化。外部通信・保存領域・API課金なし。

## 検証と限界
サンプル（6点、35秒境界）: 1点除外RMSは一定2400 ms、線形1310.4 ms、境界0 ms。架空の真の境界を事前に与えた例。
- `node test.cjs`: 312検査合格（3モデル×100の既知真値、境界/不正入力等12）。
- `python test_browser.py`: Chromiumでサンプル、モデル選択、実ダウンロード、入力変更無効化、不正入力、390px幅、ファイル入力、JS例外・外部HTTP要求0件を確認。Playwrightと /usr/bin/chromium が必要。HTML直接読込で試験。

設計判断: 通常SRTのみ、最小二乗、整数ms丸め、1点除外は境界を固定した条件付き評価。自動境界探索・実動画同期・音声認識・外れ値耐性・実利用試験なし。境界をまたぐ字幕や不正時刻は出力を停止、重なりは警告のみ。本文のHTMLは画面では文字として表示、元ファイルの空白/改行形式の完全保存は保証しない。基準点が誤っている場合や未観測区間での精度は保証しない。実際の動画で必ず確認すること。
