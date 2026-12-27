# Capture Contract / 置換移植の標本監査
2026-12-27 · MVP 1.0。index.html をブラウザで開く。外部依存・外部通信・登録不要。非個人データの標本を使用。

## 対象・選定理由
開発者、QA、テキスト処理・データ移行担当者。国内の[Qiita](https://qiita.com/manjuu_eater/items/627056815da21ee0e185)は置換時のグループ番号と直後の数字の曖昧性を具体的に報告。海外の[regex101](https://regex101.com/substitution?lang=en)は複数方言の置換・変換・テスト、[RegexShelf](https://regexshelf.com/regex-replace-tester/)はJS置換の展開検査を提供。需要の間接根拠であり、利用規模・支払意思は未検証。
差別化仮説: 同一キャプチャ標本を固定し、JSとPythonの置換テンプレートを比較。値が偶然一致して差を隠すケースに、区別可能な合成マーカーを追加する。検索式の方言差と置換式の差を混同しない。競合全機能は未比較。
仕様: [MDN replace](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Global_Objects/String/replace)、[Python re](https://docs.python.org/3.13/library/re.html)。専用ブランチ803項目名と関連READMEを確認。ArgRelay/ArgWeaveはprintf引数、RenameRelayは改名順序。照度・キーキャップ・フォント埋め込み案は既存作との重複により不採用。全コード未比較。

## 操作と限界
2つの置換文字列と共通JSON標本を入力。names はASCII名→1始まりの番号、cases は match/groups（必須）、before/after/label/expected（任意）。未参加はnull。最大30標本・99グループ・テンプレート各256文字。JSはネイティブ置換に合成execを渡し、Pythonはstr置換規則の限定モデル（ASCII名、数字参照、8進、標準エスケープ）。非ASCIIの名前・非標準の数値表記は非対応。検索式、ホスト言語のリテラル解釈、複数一致、bytesは未評価。合成マーカーは独立変数の仮定で、検索式で実現できる反例や一般同値の証明ではない。期待値は置換部分のみ。JSON出力。追加課金なし。

## テスト
`node test.cjs`（Node.jsとPython 3が必要）: 1,290件合格、固定・境界10、実JS置換640、実Python Match.expand 640。Chromium HTML直接挿入: サンプル2/2一致・マーカー不一致、修正、結果無効化、リセット、JSONダウンロード照合、不正JSON拒否、390px横溢れなし、JS例外・通信なし。実案件、他ブラウザ、最大負荷、ファイルURL起動は未検証。
