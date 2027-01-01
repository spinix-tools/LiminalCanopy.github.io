# RR Phase Map
2027-01-01 / MVP

**対象:** ドラム音源・サンプラーを使うDTM制作者、サンプルライブラリ制作者。
**選定理由:** 同一サンプルの連打を避けるラウンドロビンは既存製品で普及しているが、ループの発音数とテイク数の公約数によって、同じ拍に同じテイクが偏ることがある。
**差別化仮説:** サンプル再生機能そのものではなく、同じ発音位置での利用率と再帰周期の事前検査・テイク数提案。需要の規模や収益性は未検証。

## 操作
index.html をブラウザで開き、16ステップの発音を選択。テイク数・比較上限・カウンター方式・BPMを変更し、周期表と全候補を比較。CSV保存、内部合成打音の試聴（最大8周）が可能。外部通信・録音・外部音源なし。
継続方式では発音数 h、テイク数 n に対して周期 n/gcd(h,n)、位置別利用率 1/gcd(h,n)。リセット方式では周期1、利用率1/n。利用率優先、同率なら周期最大、さらに同率なら少数テイクを提案。初期例 h=4,n=4 は1周・25%、上限8の提案 n=7 は7周・100%。
単一共有カウンター、毎発音1進行、固定パターンを仮定。ランダム・速度層別・音程別カウンターや実音源の挙動、音色の自然さは評価外。最大16テイク、試聴は8周までなので長周期は表で確認。

## 市場調査（2027-01-01）
- 日本語: Ableton Live 12 マニュアル https://www.ableton.com/ja/live-manual/12/live-instrument-reference/ 、MIROCの制作記事 https://store.miroc.co.jp/magazine/paradise/segawa_shoten_10_round_robinin 、DTMステーション Loop 2 Kit https://www.dtmstation.com/archives/78136.html
- 海外: Conduit DSP Robin Control Lite https://conduitdsp.com/plugins/robin-control-lite/ 、Sampling Assistant https://samplingassistant.com/docs/guides/round-robins/
- 直近10案とは異なる。全既存apps一覧は取得失敗、既定ブランチのコード検索では round robin の結果なし（専用ブランチの網羅確認ではない）。

## 検証
Node.js: `node test.cjs` 1029条件合格（512周期照合、512候補順位、5異常入力）。Chromium: 初期表示、提案適用、リセット方式、音声開始停止、CSV実ファイル、異常入力・復帰、390px幅、JS例外・外部HTTPなしを確認。実機サンプラー・聴感・他ブラウザは未検証。
