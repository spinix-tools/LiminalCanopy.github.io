# Attack Transfer — 音の立ち上がりを聴く
2027-01-01 / MVP 1.0

## 対象と選定理由
DTM制作者、シンセサイザー学習者、音響教育者向け。日本市場では[EQ Ear](https://apps.apple.com/jp/app/eq-ear-%E3%83%9F%E3%83%83%E3%82%AF%E3%82%B9%E8%80%B3%E3%83%88%E3%83%AC-%E5%91%A8%E6%B3%A2%E6%95%B0%E8%81%B4%E9%9F%B3/id6803033416)や[Tokyo Pro DAW School](https://dtmschoolss.com/training.html)、海外では[Syntorial](https://help.audiblegenius.com/portal/en/kb/articles/syntorial-topics-synthesis-types-covered)や[SoundGym](https://www.soundgym.co/games/view?aff=9002&id=LCN382RBC8G&lg=en)が音響・音色聴取の教育需要を示す。市場規模・販売実績は未調査。

## 差別化仮説
アタック時間の大小を当てる2択課題で、音高・倍音構成が同じ条件と異なる条件を比較する。各12問、正解位置A/B各6問、20/50/100ms差、順序シャッフル。0.65秒の加算合成音を対内RMS一致・共通ピーク制限して再生。回答後に時間と包絡線を表示し、条件別正答率・差・CSVを出力。RMS一致は知覚音量の一致を保証しない。音高と倍音構成は同時に変わるため個別寄与は分離できない。少数の練習課題であり心理物理的閾値や聴力を診断しない。

## 使用法
index.html をWeb Audio対応ブラウザで開く。音量を低く設定し、セッション開始→A/B再生→回答→次へ。外部ライブラリ・ネット通信・録音・アカウント・既存楽曲や録音なし。CSVは端末内で保存。ページを閉じると未保存記録は消える。

## 検証
- `node test.cjs`: 321ケース合格（300出題セット、18合成ペア、3固定検査）。初回の216合成ペアを含む検査は時間制限で完走せず、18ペアに縮小して再試験。
- `python browser_test.py`: システムChromium、390px幅、再生開始/停止/完了、2問の実再生状態、残り22問は再生完了フラグ注入によるUI試験、二重回答防止、CSV、集計・終了、JS例外・HTTP通信なしを確認。実聴・他ブラウザ・学習効果は未検証。
- 直近の練習計画・浄書・MIDI変換・合奏キュー・ライブ転換・電源・ディレイ計算とは異なる。専用ブランチapps一覧取得は失敗したため全既存案との非重複は未保証。
