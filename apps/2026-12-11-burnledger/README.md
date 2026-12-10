# BurnLedger — 暗室の露光配分検算 v1.0 (2026-12-11)
対象：銀塩プリント愛好者、写真教室、レンタル暗室。index.html をブラウザで開く。明室で計画し印刷する用途。登録・外部通信・依存ライブラリ・写真アップロードなし。

## 選定理由・差別化仮説
- 国内：JCIIの[2026年6月暗室講座](https://www.jcii-cameramuseum.jp/academy/2026/03/09/38584/)と[プロラボの技術FAQ](https://www.tac-photo.co.jp/prolab/faq_teq.html)から、銀塩プリントと部分露光の実務・教育需要を確認。
- 海外：[SilverLog](https://silverlog.app/tools/printing-calculator) は段階露光・焼き込み・スプリットグレード計算、[Darkroom Toolkit](https://www.darkroomtoolkit.com/) はタイマー・露光計算、[Vidut Lane](https://play.google.com/store/apps/details?id=com.oklosk.grerbol) はゾーンマップと露光手順を提供。Digitaltruthの[f-Stop Printing Calculator](https://play.google.com/store/apps/details?id=com.digitaltruth.fstop)はGoogle Playで5,000+ダウンロード表示（2026-12-11確認）。当アプリの市場規模ではない。
- 仮説：既存の目標マップとは独立に実行予定の矩形露光手順を入力して、重複部分の過不足を二つのフィルター別に検算し、不足のみ補う候補を出す。教室での明室リハーサル、手順の再現性向上を狙う。競合全機能・市場規模・支払意思は未検証。
- 重複：専用ブランチ596項目名、関連README（StripStep、StripQuant、StripFolio、DarkFillほか）を確認。段階露光・ネガ収納・天体撮影とは検査対象が異なる。同焦点リング案はFocusShimとの重複で棄却。全ソース網羅比較なし。

## 操作と制約
1〜12行×1〜12列の軟調・硬調目標秒数と、最大500件の矩形露光手順を入力。秒数は0.1秒単位（0〜600秒、手順は正）。各セル・フィルター別に加算し差分を表示。等しい正の不足量の連続矩形を貪欲にまとめて補完する。手順数の最小性は保証しない。追加で超過を取り消すことはできない。サンプル24セルのうち一致20、不足2、超過2。追加後は一致22、不足0、超過2。JSONは0.1秒整数・0始まり両端込み座標。一定光量・理想マスク・露光時間加算モデル。光量、濃度、感光特性、相反則、ぼかし・現像は判定しない。暗室では画面を使用せず試し焼きで確認。

## テスト（実施済）
- node test.cjs：独立セル走査400生成ケース、補完後の不足ゼロと超過保存、不正7件、12×12境界合格。
- python test_browser.py：Chromium HTML直接読込、初期例、追加適用、JSON実ダウンロード、入力変更時無効化、不正入力、リセット、390px幅、JS例外・HTTP要求0件、合格。file URL起動・実機・他ブラウザは未検証。
