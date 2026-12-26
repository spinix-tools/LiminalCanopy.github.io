# Parallel Cell / 点字楽譜の整列幅
2026-12-26 · MVP v1.0。index.html をブラウザで開く。登録・通信・API・有料依存・自動保存なし。

## 対象・選定理由・差別化仮説
楽譜点訳者、点字楽譜制作団体、音楽教育担当者。日本点字図書館は32マス・22行の点字楽譜データを提供し、点字楽譜利用連絡会は楽譜不足と点訳の必要を説明。海外BrailleOrchは40マスの楽譜を多数公開し、声部の並行配置や改行設定を扱う。日本のBrailleMUSEはMusicXML点訳、海外Sao Mai Brailleは点訳・用紙設定・組版、BrailleOrchは小節配置・改行を提供する。直接競合との重なりはあり、独自性は保証しない。本作は点訳済み小節の長さだけで異なる用紙幅の整列コストと独立配置の差を即時比較する、制作前の無料補助ツールという仮説。利用者数・支払意思・検索需要は未測定。
- https://www.nittento.or.jp/service/tenji_print/index.html
- https://www.tenpuren.jp/tenputoha
- https://www.braillemuse.net/jp/index.html
- https://www.brailleorch.org/en/how-to/
- https://www.brailleorch.org/en/framework/
- https://saomaicenter.org/en/smsoft/smb

## 使い方と制約
1行1小節、2〜4声部の確認済みマス数（整数1〜200、最大120小節）。幅A/B（10〜200）、行頭予約（0〜20）、小節間隔（0〜5）を指定。小節の最大長を全声部に予約し、順序を保持して左から最大限詰める。正の固定幅・小節内分割なしの条件では行数最小。各声部の独立配置は比較基準であり点字楽譜としての代替案ではない。橙の予約余白は行末小節の分も含む。初期例：32マスで整列6行・独立4行、40マスで整列4行・独立4行、予約差は両方32マス。JSON出力。行頭記号の再生成、実際の点訳、規格適合、印刷、触読性、音楽的区切り、当事者評価は対象外。個人情報入力不要。

## 検証・重複
node test.cjs：小規模全分割の500条件比較と固定・不正入力15アサーションに合格。python test_browser.py：Chromium/Playwrightで同じHTMLを直接挿入し、初期表示、JSON実ダウンロード、入力変更、配置不能、不正入力、初期化、390px幅、HTTP要求・JS例外0件を確認。file URL・他ブラウザ・スクリーンリーダー・実機点字出力は未検証。専用ブランチ784項目の名称と関連README8件を確認。TurnRest/PageRestは譜めくり、TactileGapは触図間隔、WrapRadarはWeb組版差であり、本作は声部間小節整列の容量差を扱う。全ソースの網羅照合は未実施。
