# SlidePath — トロンボーン替えポジション練習設計
2026-12-15 / MVP 1.0

## 対象・選定理由
吹奏楽のテナートロンボーン奏者、講師、独習者。全日本吹奏楽連盟の2025年度実態調査は国内の活動基盤を示す。海外向け Trombone Slide Position Chart は Google Play で1万以上のダウンロード（2026-12-15確認）。市場規模・購入意向の直接測定ではない。

## 競合・差別化仮説
- https://www.ajba.or.jp/00ajba/survey/2025/ — 国内活動基盤
- https://play.google.com/store/apps/details?hl=ja&id=com.trombone — ポジション表・練習・チューナー
- https://apps.apple.com/jp/app/trombone-trainer/id6788198664 — 替えポジションの指定・練習ゲーム
- https://www.noteatlas.org/instruments/trombone/fingering-chart/ — 倍音・替え位置の解説
- https://www.yamaha.com/ja/musical_instrument_guide/trombone/play/play003.html — バルブ付き楽器・音程の注意
任意の音列について、固定位置、到達範囲、最大移動幅、倍音列変更への重みを設定し、動的計画法で全体コスト最小の経路を求める。競合の全機能を網羅検証していないため、独自性は仮説。既存708ディレクトリの名前を確認、trombone・トロンボーン・slide position のコミット検索各0件。スプール管理案は既存の類似アプリがあり棄却。全ソース比較は未実施。

## 使用方法・制約
index.html をブラウザで開く。実音を空白区切りで入力（例 F3 E3 D3、F3@6 は固定）。最大120音。E2〜Bb4、B♭ストレートテナーの第2,3,4,5,6,8倍音の公称位置のみ。第7倍音、F管、実距離、音程補正、音価・テンポ、奏法はモデル外。ポジション番号差の総和＋重み×倍音列変更数を最小化（同点では一例）。比較案は各音の最小番号位置で、移動上限を満たさない場合も明示する。初期サンプルはコスト14→12、移動幅12→11、倍音変更2→1。演奏の適否を保証しない。登録、外部API、データ送信なし。

## 検証
- `node test.cjs`: 固定・境界11項目、同じ候補集合を用いる全探索との比較500ケース合格。
- `python test_browser.py`: Chromiumでサンプル、制約不成立、入力変更、空欄、CSVダウンロード、390px幅、JS例外・外部HTTP要求なしを確認。環境のfile://制限により同一HTMLをset_contentでロード。実機演奏・実ユーザー検証未実施。
