# SetupLedger — セットアップ数量監査
2026-12-04 / v1.0

## 対象・選定理由
ボードゲームの個人制作者、編集者、試作・製造担当者。人数別セットアップで箱の内容物が足りるかを出荷前に検査する。国内のゲーム制作書籍・イベントにはコンポーネントや人数別ルールが登場し、海外の制作チェックリストにも数量照合がある。需要の定量・支払意思は未調査。

## 競合・差別化仮説
- 国内: [自分だけのボードゲームを作ろう](https://www.oreilly.co.jp/books/9784814400164/)（制作書籍）、[ゲームマーケットの作品例](https://gamemarket.jp/game/185214)（人数別準備・内容物）、[Dleex](https://dleex.com/ja/services/board-game-rulebook)（ルールブック制作支援）。
- 海外: [Design Lint Checklist](https://github.com/kyle-ip/board-game-design/blob/main/lint/checklist.md)（数量照合チェックリスト）、[Game Design Toolkit](https://tkdev.dss.cloud/gamedesign/toolkit/paper-prototype-boardgame-checklist/)（試作チェックリスト）、[Carta](https://carta-tools.com/)（総合制作スタジオ、公開ページ上は参加登録案内）。
- 仮説: 最終残数だけでなく、途中の最大持出数と過剰返却を人数ごとに再現する軽量な専用検査に価値がある。同等機能が他製品にないことは未確認。

## 使い方・モデル
index.html をブラウザで開く。TSV の内容物は 名前・封入数・終了時予備数、手順は 説明・名前・最少人数・最多人数・固定数・人数×数。正の移動数は持出、負は返却。1〜12人、各100行まで。各人数で累積持出数 S を追跡し、必要封入数=max(0, max(S), 最終S+予備数)。S<0 は過剰返却で増刷では解決不能。初期例は2/3人数条件成立、4人用にカード3枚とコイン2枚追加で全条件成立。JSON出力可。

## テスト結果
- `node test.cjs`: 500生成例×4人数（2000シナリオ）を独立した累積和の参照計算と照合、途中不足の回復例1件、不正入力5件に合格。
- `python test_browser.py`: Chromiumで例・人数切替・JSON実ダウンロード・再検査・過剰返却・不正入力・390px幅を確認。JS例外・HTTP(S)要求0件。管理制限でfile URL起動不可のため同一HTMLをset_contentで検査。PlaywrightとChromiumが必要。

## 制限・プライバシー
入力は手動TSV、整数、人数に対する一次式、単一の共有在庫。分岐・ランダム性・プレイ中の動き・実際の部品の識別は対象外。実ユーザー、他ブラウザ、英語完全UI、売上・需要規模は未検証。通信・保存用サーバー・API・追跡・外部ライブラリなし。入力を永続保存しない。
既出のDeckNest（物理収納）、BoxMend（欠品補充）とは異なる準備手順の数量監査。コミット検索4語は該当なし、apps一覧取得は不成功のため全既存作品との照合は未完了。
