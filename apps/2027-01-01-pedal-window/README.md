# Pedal Window — ハープ踏み替え時間監査
2027-01-01 / MVP v1.0。index.htmlをブラウザで開く。単体HTML、外部依存なし。

## 対象・選定理由・差別化仮説
コンサートハープの作編曲家、奏者、管弦楽法の学生。国内のHandy Harp IIはペダル設定の学習、青山ハープは記譜・消音の必要性を解説。海外のDoricoは自動ペダリング、MuseScoreはペダル図と不可能音表示、Graphical Harp Toolはペダル図やグリッサンドの作成を支援する。今回は固定された音名・響きの保持終了・テンポに対して、左右の足の操作時間窓を検査し、成立する最高整数BPMと操作計画を提示する。ハープ譜の事前確認用として専門検索からの流入を想定。市場規模・支払意思・競合全機能は未確認。
- https://www.procyon-studio.co.jp/handyharp2/manual.html
- https://www.aoyama-harp.co.jp/faq/pg255.html
- https://blog.dorico.com/2019/09/tip-automatically-calculate-harp-pedaling/
- https://musescore.org/ja/print/book/export/html/351078
- https://scoringworld.com/harp-tool
- https://lilypond.org/doc/v2.26/Documentation/notation-big-page.ja.html

## 操作・モデル
1行に音名（C〜B、#、b、無印）、開始拍、保持終了拍。最大80行、片足14操作、0〜256拍、20〜300整数BPM、1段20〜2000整数ms。最初の各音名は事前設定済み。音名の表記を保持し、全オクターブの同名弦をまとめる。各変更は旧音の保持終了以後、新音の開始以前、片足ずつ非中断で実行。2段変更は2倍の時間。左右独立の部分集合DPで各操作集合の最早終了時刻を求め、二分探索で最高整数BPMを求める。CSV出力（時刻は小数3桁の丸め値）。初期例は120 BPMでは左足不成立・右足成立、最高83 BPM。83 BPMを適用すると3操作すべて成立。

## テスト・制約
- node test.cjs：400生成条件を独立全順列探索と照合（236成立）、サンプル・異常入力・重複・2段変更・空操作・14操作境界に合格。
- python test_browser.py：ChromiumにHTMLを直接読み込み、初期不成立、83 BPM適用、CSVダウンロード、入力変更時の無効化、重複検出、リセット、390px幅、JS例外・外部HTTP要求ゼロを確認。
- 足の移動距離、姿勢、手の運指、異名同音再表記、ペダルの効かない端の弦、残響・実演・他ブラウザは未検証。設定した時間は実測ではない。計画は演奏可能性を保証しない。初期楽節は架空、録音・登録・API課金なし。
- 専用ブランチ914項目名、関連README7件を確認。HarpNotchは異名同音を含む総ノッチ最小化で時間・足同時動作は対象外。今回は固定表記で時間窓を検査。全既存コードは未照合。
