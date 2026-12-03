# RollHandoff — ロールラベル発注照合 (2026-12-04)

## 対象・選定理由
小規模食品・化粧品メーカー、包装担当、ラベル印刷会社、ラベラー導入担当。国内外とも巻き面・先出し辺・紙管・台紙幅・最大外径の指定が実務に存在する。誤発注を減らす無料の発注前照合ツールとして検索流入を狙う。市場規模、支払意欲、導入効果は未検証。

## 市場・差別化仮説
- 日本: [TOPPAN](https://www.tim.toppan.com/print/print27/) の発注条件ガイド、[ラベルマスター](https://www.labelmaster.jp/technical_guide/shiage_about-roll) の巻き仕様説明、[ニコー](https://nicoh.jp/tools/index.html) の枚数・外径計算機。
- 海外: [InkyValley](https://inkyvalley.com/labels-packaging/label-unwind-direction) の方向図作成、[Avery Dennison](https://label.averydennison.com/na/en/home/customer-tools-na/roll-calculators.html) の巻径計算、[Lit-Off](https://www.litoffsl.com/en/recursos/sentido-de-bobinado-etiquetas/) の番号体系の注意。
- 本作は機械仕様と発注仕様を並べて7条件を照合し、方向変更による台紙横幅・送りピッチ・外径への波及も一緒に表示する。競合全機能の網羅調査・独占的新規性の証明はしていない。
- 先行10作品とは用途が異なる。GitHubのunwind、roll label、ラベルのコミット検索は0件。apps一覧は取得不可で全件比較は未実施。

## 使い方・モデル
index.htmlをブラウザで開き、機械側と発注側を入力して照合。JSON保存・印刷が可能。外部ライブラリ・通信・登録なし。すべてmm、1列ラベル、一定ピッチ。台紙長L=枚数×(送り寸法+間隔)+余長。推定外径D=sqrt(紙管外径²+4×実効厚×L/π)。上限枚数は外径条件だけの概算。紙管内径は装着条件、外径は巻径計算に別々に使う。方向図は印刷面から見た模式図（実寸ではない）。実効厚は空隙を含む実測相当値を推奨。製造公差、センサー、粘着剤、巻き締まり、機種固有条件、実機適合は未検証。安全・適合保証ではない。

## テスト（実行済み）
- `node test.cjs`: 96生成ケース、固定2ケース、不正6ケース合格。環状面積で独立照合。
- `python test_browser.py`: ChromiumにHTMLを読み込み、4/7→7/7、JSONダウンロードと内容、入力変更時の無効化、エラー、リセット、390px幅を検証。JS例外・HTTP要求0件。file URLは環境の管理制限で拒否されたためset_contentで検証。実印刷・他ブラウザ未検証。
- 依存: アプリはなし。テストのみNode.jsとPython Playwright/Chromium。
