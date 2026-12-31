# Socket Fallback — ペダル電源の予備計画
2026-12-31 / MVP 1.0。index.htmlをブラウザで開く。登録・外部通信・依存ライブラリ不要。

## 対象・市場・差別化仮説
ギタリスト、ベーシスト、機材テクニシャン。国内のサウンドハウスは電圧・極性・電流の確認、ギター・マガジン（2026-05-20）は出力独立性の違いを解説。海外のPedalWire、Pedalwise、The GigRigは電源割当を提供しており、競合が存在する。本作は通常割当を入力し、各独立出力が1口ずつ使用不能になった仮想ケースを全検査して、維持台数を最大化し、次いで変更数を最小化する。予備出力の購入・ツアー前の検討に利用できるという仮説。需要規模、収益性、競合全機能は未検証。
- https://www.soundhouse.co.jp/material/guitar-effector-guide/
- https://guitarmagazine.jp/gear/2026-0520-effector/
- https://www.pedalwire.com/
- https://whitehatharbor.com/apps/pedalboard/
- https://shop.thegigrig.com/pages/pedal-power-signal-path-designer

## 操作・モデル
ペダルと独立DC出力を各12件まで入力。メーカーが同時定格を保証する固定出力のみ。電圧・極性・プラグ識別が一致、必要電流以下でない容量、一対一割当。現行割当の適合を検査し、出力1口を除いた各ケースで使用済み出力集合を状態とするDPを実行。100×割当数−変更数を最大化（変更数は最大12）。未割当は変更数に含めない。ケース別配線候補、余裕電流、JSON保存。架空例: 5ケース中4ケース全台維持、最大未割当1台、全台維持時の最大変更2台。予備出力に直接つなげない場合も交換連鎖を探索する。

## 検証・限界
node test.cjs: 独立全列挙912ケース、初期例、異常7件、12×12境界合格。python test_browser.py: Chromium（HTML直接読込）で選択、JSON実ダウンロード、旧結果無効化、不正入力、リセット、390px幅、JS例外・HTTP要求0を確認。他ブラウザ、実機、file URL起動は未検証。安全性・実機適合を保証しない。電源本体の故障、共通電力制約、分岐・変換、可変出力、始動電流、AC、接続手順は対象外。故障した電源本体は使用せず、電源を切って説明書を確認すること。
重複調査: 専用ブランチ904項目名と関連README11件を確認。MonoMargin・Mono Delta・Crossfold等との重複を避け、電源予備計画を選択。PedalProofとPedal CartographerはMIDIペダル処理。全既存ソース網羅比較ではない。
