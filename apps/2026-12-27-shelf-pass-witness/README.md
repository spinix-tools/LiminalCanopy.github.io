# Shelf Pass Witness — 二重読取監査
2026-12-27 / MVP。index.html をブラウザで開く。日本語UI、通信・登録・有料APIなし。個人情報は入力しない。

## 対象・選定理由・競合
学校図書室、小規模資料室、図書館の点検担当者。国内の三島市立図書館は蔵書点検で読取漏れの確認を行い、ナカバヤシはスマート蔵点を提供。海外のKoha Solutionsは2026-12-01に棚順検査ツールを公開し、最少移動を計算する。点検需要の間接証拠であり、市場規模・支払意思は未検証。
- https://tosyokan.city.mishima.shizuoka.jp/libguidecontents.html?3=&pid=1099
- https://nakabayashi-library.site/n-class/smart-zouten.html
- https://kohasolutions.com/koha-tools/shelf-reading
- https://koha-community.org/manual/22.05/en/html/tools.html

差別化仮説：台帳との照合や配架順修正ではなく、同じ棚を独立に2回読み取り、共通IDを境界として片方だけで観測されたIDを再確認区間にまとめる。逆方向にも対応。共通IDの順序が矛盾すれば区間推定を停止する。専用ブランチ805項目名と関連README（ShelfRelay、ShelfShift、ShelfStage、ShelfSlack等）を確認し、最少移動案は重複のため棄却。全コード・競合全機能は未照合。

## 操作と限界
1行1個体ID、各5,000件・50万文字まで。空行無視、前後空白除去、大小文字区別。第1回は左→右、第2回の方向を指定して比較。重複IDは拒否。共通IDなしは棚全体の再確認。JSON保存・印刷用表示。サンプルは共通5件、第1回のみ1件、第2回のみ2件、差異区間2つ。差異区間は一致する共通ID間の観測差であり、物理距離ではない。両回の読み落とし・誤読・棚の移動・実際の欠品は判定できない。棚が変化しないことを前提とする。カメラ、台帳連携、再確認の実行記録は対象外。

## 検証
node test.cjs：6個体の全非空和集合の部分列ペア×2方向、8,190ケースの独立参照区間・共通ID・状態の照合、および固定6チェック合格。python test_browser.py：ChromiumにHTMLを直接挿入し、サンプル、JSON実ダウンロード、重複拒否、順序矛盾、方向変更、旧結果無効化、文字列の非HTML実行、390px幅、クリア、JS例外とHTTP(S)要求0件を確認。実棚、他ブラウザ、file URL直接起動、実印刷、現場での時間短縮は未検証。
