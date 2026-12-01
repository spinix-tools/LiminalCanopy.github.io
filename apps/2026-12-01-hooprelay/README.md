# HoopRelay / 刺しゅう枠リレー
2026-12-01 | MVP | オフライン設計、無料APIなし

## 対象・選定理由
家庭用刺しゅうミシンの利用者、刺しゅう作家、小規模工房。長い帯状図案の枠移動計画を、機械データを編集する前に検討する。日本ではブラザーが複数サイズの枠を提供し、Embidiaが2026-10-27に約1,650図案の市場を公開したと発表。海外ではHatch、Wilcom、Embrizoが複数枠の配置・分割機能を提供。需要の存在を示す間接証拠であり、購入意向や市場規模は未検証。

## 差別化仮説
既存の高機能な刺しゅう編集・自動枠配置を置き換えず、寸法だけで長い帯状図案の分割不要な枠数の下限と具体配置を求める。余白・位置合わせの最小重なりを維持し、必要なら位置合わせ専用枠も表示。縫い順を入力順とし、横方向の1mm格子、単一の枠幅、単調な右移動を前提に動的計画法で枠数を最小化（同数時の専用枠数は最適化しない）。縦方向・布の伸縮・重なり内の印の配置可否・実機縫製は未検証。機械ファイルは生成しない。

## 利用法
index.html をブラウザで開き、作業幅、刺しゅう可能幅、左右余白、必要重なり、モチーフの左端と右端を整数mmで入力。最大1500mm、幅500mm、60件。結果は図・表・JSON・印刷で確認。データ送信や保存なし。登録不要。

## 検証
- `node test.cjs`：独立した幅優先全列挙600例一致、サンプル5枠（重なり20mm）対4枠（0mm）、成立不能2例、不正入力6例、60件/1500mmを合格。全例で得られた配置の制約を照合。
- `python test_browser.py`：Chromiumに実HTMLを読み込み、入力変更、旧結果無効化、JSONダウンロード、成立不能・不正入力、リセット、390px幅を合格。JS例外・HTTP要求0件。file URLは環境の管理制限で未確認。印刷実行は未検証。
- 重複調査：直近の制作履歴とGitHubコミット検索 embroidery / hoop / 刺繍 / registration marks（各0件）。全ソース照合は未実施。

## 参考（2026-12-01確認）
- Brother: https://www.brother.co.jp/product/pro-embroidery/option/index.aspx
- Embidia発表: https://prtimes.jp/main/html/rd/p/000000089.000041726.html
- Hatch: https://hatch.embroideryhelp.net/v4/en/OnlineHelp/References/quick_reference/Multi-Hooping_toolbox.htm
- Wilcom: https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Production/multihoops/multihoops-3.htm
- Embrizo: https://www.embrizo.com/tools/embroidery-design-splitter
