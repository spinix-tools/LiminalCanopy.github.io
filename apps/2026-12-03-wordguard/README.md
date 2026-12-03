# WordGuard — 単語探し校正 / Word search preflight
2026-12-03 / MVP. `index.html` をブラウザで開く。依存ライブラリ・アカウント・外部通信なし。

## 市場・ターゲット
語学教師、教材制作、パズル出版、家庭学習。日本の digtools は単語探しの生成・印刷・プレイを提供。海外の WordMint は日本語対応の教材生成を提供し、Starlight Tools は水平・垂直の不適切な語の低減を掲げる。Whirlwind は不要語除去と一意解を掲げている。競合があるため、独自性は語の排除そのものではなく、既存盤面の指定正解位置を固定し、変更セル数を最少化・証明できる校正工程に置く。実需要や収益性は未検証。
- https://tools.digrart.jp/word-search-maker/
- https://wordmint.com/word-search-maker
- https://starlighttools.org/games/word-search
- https://www.schwansongs.com/whirlwind/
- https://www.teacherspayteachers.com/Product/WordSearch-Studio-Customizable-Word-Search-Generator-for-Teachers-17760369

## 操作・仕様
1. 原稿の盤面、正解語、指定NG語、置換候補文字を入力して検査。2〜20行・列、計40語、各2〜20 Unicodeコードポイント。NFC・大文字化・空白除去。8方向完全一致、逆向き同一経路は同一出現。
2. 語ごとに保護する出現位置を選択。未配置は警告、全セル保護済みの違反は修復不可。
3. 修復を探索。検査語に含まれない置換文字のみを使うため新規違反は発生しない。未保護の違反経路に対する最小 hitting set を貪欲上界・互いに素な経路の下界・分枝限定で探索。上限100,000ノード（違反数に応じて縮小）に達したときは実行可能な案と最少未証明を表示。最小性は固定した正解位置と上記置換方式の範囲内。
4. 修復案反映、JSON保存、印刷。英語・日本語サンプル。英語例はCAT重複1件とBAD1件を2マス変更で解消。

## 検証（実行済み）
- `node test.cjs`: 独立した端点列挙・全置換部分集合による小盤面240例、境界8例、不正入力4例、全合格。
- `python test_browser.py`: ChromiumでHTMLを読み込み、英語・日本語サンプル、位置選択、修復、原稿反映、JSON実ダウンロード、不正入力、入力更新での無効化、390px幅を検査。ページ例外・HTTP(S)要求0件。file URL は管理制限で拒否されたので set_content を使用。
- 盤面全体の辞書検査、指定語以外の不適切表現、任意文字への置換による大域最小性、印刷実物、他ブラウザ、英語UI、実利用は未検証・対象外。
- 既存407ディレクトリ名と word search / wordsearch / 単語探し / ワードサーチ のコミット検索で直接重複なし（全ソース比較ではない）。
