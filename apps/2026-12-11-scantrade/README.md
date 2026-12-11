# ScanTrade / スキャン方式比較 v1.0
2026-12-11。対象：アクセシブルUIの設計者、特別支援教育の教材制作者、入力方式の学習者。個人の履歴や健康情報を入力しない設計教育用ツール。

## 選定理由・競合
日本：[日本リハビリテーション工学協会の導入ガイド](https://www.resja.or.jp/com-gl/gl/a-1-1.html)は走査入力を説明し、[TCスキャン](https://www.creact.co.jp/welfare/communication-device/tcscan/index.html)は実際のスキャン入力を提供。海外：[ASHA](https://www.asha.org/practice-portal/professional-issues/augmentative-and-alternative-communication)は表示・選択方式の個別性を指摘し、[Public AAC](https://www.publicaac.org/help/access/switch-scanning/)は実用スキャン、[Scanning Wizardの研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC5967995/)は設定調整を扱う。需要の間接証拠であり市場規模・支払意思は未検証。
差別化仮説：実用入力や利用者の計測ではなく、固定配置・仮想頻度に対する逐次/行列の平均、最大、個別セルの悪化、追加選択コストの損益分岐を同時に比較する。競合の全機能は未確認。日本語の検索流入とUI設計教育での利用を狙う。既存605項目の名称と関連5作品のREADMEを確認、直接重複なし。全ソース未照合。

## 操作・前提
index.htmlを開く。1〜12行×1〜12列の整数頻度を入力、走査枠時間dと選択追加コストpを指定。毎回先頭から、全枠（選択枠含む）を同じ時間で計上。0頻度セルも走査対象。1始まりのr,c、列数Cで逐次=( (r-1)*C+c )*d+p、行列/列行=(r+c)*d+2*p。同一コスト仮定なので行列と列行は同値。平均は頻度加重、最大・悪化数は全セル。JSON保存対応。ネット通信・外部依存・永続保存なし。誤操作、待機枠途中の選択、階層固有の遅延、疲労、実際の使いやすさ、機器選定は対象外。

## テスト
`node test.cjs`：独立走査列挙との500ケース照合、異常入力8件、144セル境界、小規模2件が合格。`python test_browser.py`：Chromiumの計算、モード切替、入力変更、異常入力、JSONダウンロード、390px幅（12/144セル）、JS例外・HTTP要求0件を確認。file URLは管理者制限で拒否されたため同一HTMLを直接読み込んだ。初期例の平均は逐次6.425秒、行列5.225秒、悪化4/12セル、損益分岐1.7秒。実機・実利用者・他ブラウザ未検証。
