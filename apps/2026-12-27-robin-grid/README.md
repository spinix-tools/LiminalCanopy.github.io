# Robin Grid — ラウンドロビン割当監査
2026-12-27 / MVP v1.0

**対象・選定理由:** DTM音源・ゲーム音源の制作者、SFZ等のマルチサンプル設計者。日本語のSFZ制作記事とQiitaはラウンドロビンの具体的用途を示し、海外SFZ資料は異なるvelocity境界で無音が起こり得ることを明記。専用監査への需要は仮説で、市場規模・支払意思は未検証。
- 国内: https://timelessberry.com/ja/column/linux_dtm/sfz1_edit.html
- 国内: https://qiita.com/aike%40github/items/0d478e47de44a570dd8e
- 海外: https://sfzlab.github.io/sfz-website/documentation/syntax/opcodes/seq_position/
- 競合: https://www.digital-notes.de/mildon-sfz-designer/ （割当編集・可視化） / https://dynamix-audio.com/keyboard/sfz-studio/ （編集・再生）

**差別化:** 生成・音声再生ではなく、位相×velocityの全セルを検査し、欠落・複数割当・境界差と二種類の仮想時計による選択差を提示。既存807項目の名称、関連4 READMEの冒頭を比較。スリーブ案は既存との重複により不採用。全ソース比較・世界初の確認は未実施。

**操作:** index.html をブラウザで開き、問題例または1行「位相, min, max, サンプル名」の表を入力し監査。周期1〜100、500リージョン、200打鍵。全セル・連続異常区間・試奏列・JSON保存。外部依存・通信・永続保存なし。個人情報や秘密は入力しない。共通時計は全打鍵で進み、範囲別時計は同一min/maxのグループで該当打鍵ごとに進む。両方とも抽象モデルで実機挙動ではない。SFZ直接解析、複数周期、CC、ランダム、音声、クロスフェード等は対象外。複数割当は意図的なこともある。

**テスト:** `node test.cjs` 160/160（独立参照計算150、固定・最大規模2、不正8）。Chromiumで例の切替、セル照会、試奏比較、JSONダウンロード、旧結果無効化、文字列の非HTML実行、不正入力、390px幅、JS例外・HTTP通信ゼロを確認。file URLは環境ポリシーにより拒否されたためHTML直接挿入方式で検証。他ブラウザ・実サンプラーは未検証。
