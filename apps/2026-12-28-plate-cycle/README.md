# Plate Cycle — 順次造形の分割計画
2026-12-28 / MVP v1.0 / 単体HTML

## 対象・選定理由
3Dプリント工房、試作担当、個人メーカー。国内向けPrusa資料は順次造形の利点と干渉回避を解説。海外のPrusaSlicer、QIDISlicer、Slic3rは順序・クリアランス管理を提供。実務課題の存在を示すが、需要量・支払意思は未検証。
- 国内向け: https://help.prusa3d.com/ja/article/シーケンシャルプリンティング_124589
- 海外: https://blog.prusa3d.com/prusaslicer-2-9-1-smarter-sequential-printing-stronger-multi-material-interlocking_111458/
- 海外: https://wiki.qidi3d.com/en/software/qidi-slicer/print-settings/sequential-printing
- 海外: https://manual.slic3r.org/advanced/sequential-printing

## 差別化仮説・操作
既存スライサーの配置・衝突判定を代替せず、既知の順序制約が循環して一枚に収まらない場合の最少プレート分割と各プレートの順序例を求める。index.htmlを開き、部品ID（最大12）、同一プレート内でAがBより先ならA>B、部品数上限を入力。両方向制約は同居禁止として扱う。部分集合のトポロジカル順序の存在をDPで判定し、集合分割DPでプレート数を厳密最小化する。容量のみの下限、分割により適用外となる制約、JSON出力。初期例は容量下限1、順序制約込み2プレート。競合全機能・市場規模・収益性は未確認。
重複: 専用ブランチ812項目名、関連READMEを確認。壁紙案はPhaseCut等と重複し棄却。PlateRiskは失敗確率・期待時間、Insert Pause Weaveは停止回数、PurgePathは材料消費。本作は順序グラフの循環を解消する最少分割。全ソース網羅比較は未実施。

## 検証・制限
node test.cjs: 211/211（独立全列挙200、固定・最大規模4、不正入力7）。Chromium/PlaywrightでHTML直接読み込み、初期例、JSON実保存と内容確認、入力変更時の旧結果無効化、非循環例、不正入力、リセット、390px横溢れなし、JS例外・HTTP要求ゼロを確認。他ブラウザ・実機未検証。
入力された制約が同居時のみ適用される抽象モデル。プレートの面積、形状、再配置、ヘッド・ガントリー・移動経路、G-code、機種条件、材料、実際の安全性は検査しない。出力を実機の安全判定に使わないこと。登録、外部依存、外部送信、永続保存、追加API課金なし。個人情報は不要。
