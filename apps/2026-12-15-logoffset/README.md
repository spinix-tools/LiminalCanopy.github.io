# LogOffset / 交信ログ時差照合 v1.0
2026-12-15。index.html をブラウザで開く。登録・通信・外部APIなし。

## ターゲットと選定理由
アマチュア無線のログ移行・照合を行う人、無線クラブ。JARLによれば国内35.9万局（2024年2月末。減少傾向）。ARRLは2025-06-20にLoTWへの累積21億件超のQSO登録を公表。局数・累積記録数は本製品の市場規模や支払意思ではない。
- JARL: https://www.jarl.org/Japanese/4_jarl/4-1_Soshiki/SD_kaigi.html
- ARRL: https://www.arrl.org/news/view/arrl-announces-logbook-of-the-world-systems-upgrade
- LoTWの照合条件（開始時刻30分以内等）: https://lotw.arrl.org/lotw-help/frequently-asked-questions/

## 競合と差別化仮説
国内 AirHamLog はCSV/ADIF入出力とクラウド記録（https://air-hamlog.com/）。海外 LogBench は重複除去・確認差分（https://hambench.net/log）、HB9HIT Log Converter は手動時差補正（https://hb9hit.com/log-converter/en/）。LogOffsetは補正値を決める前に全時差の最大一対一対応件数を比較し、同点を残す。既存ログソフトの補助を想定。市場独占性・検索需要・実務需要は未検証。

## 仕様
匿名ID P1等、バンド、モード、共通基準からの整数分をカンマ区切りで入力。各100行、探索幅±1440分、許容差0〜30分。Bへの加算値を1分刻みで探索する。キー別に時刻順の二ポインタ法で最大対応数を算出。早い時刻が許容外ならその行を飛ばし、許容内なら両方を使う（順序交換により最大数を保存）。対応例・未対応件数・全候補CSVを表示。サンプルは補正前0件、-540分で4件。許容差1分では-541/-540/-539の3候補が同点。
実コールサイン・氏名・位置は入力不要。ADIF直接取り込み、秒単位、時計ドリフト、モードグループ、衛星、実際のQSO認定は対象外。時差候補や対応例は真の交信を証明しない。補正ログを生成せず原本を変更しない。

## テスト
- `node test.cjs`: 500ケース・5500時差の全探索比較、境界・異常入力・重複・同点に合格。
- `python test_browser.py`: Chromiumで操作、CSV実ダウンロード、390px幅、JS例外・外部HTTP要求0件。file:// は環境制限で拒否されたため同一HTML直接ロードで代替。PlaywrightとChromiumが必要。
- 既存の会話内制作物と照合。リポジトリのQSO/ADIF/アマチュア無線/LogOffset/radioのコミット検索は各0件。apps一覧取得に失敗し、全ソース照合は未実施。
