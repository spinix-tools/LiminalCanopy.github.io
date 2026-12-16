# FoldMargin / 中綴じ余白監査
2026-12-16 | 単体HTML。`index.html` をブラウザで開く。登録・外部送信・追加課金なし。

## 対象・市場・差別化仮説
同人誌・ZINE・小冊子を自作する人、小規模印刷・編集担当。国内ではキヤノンの製本印刷にクリープ補正があり、紙とインクは折丁別補正を計算、計算ツールズは表紙と本文の紙厚差を考慮する。海外ではBooklet Imposer（2026-09-27更新）が紙厚から均等な補正とPDF出力、Adobe InDesign（日本語説明2026-08-07更新）が段階的移動に対応。本作は紙ごとの推定/実測区間とページ別の小口・ノド余白を同時に監査し、刻み付きの最小移動量、不成立の上下限と制約ページを示す。均等案との比較は一般的な線形案であり特定製品の出力再現ではない。利用者数・支払意思・全競合の機能は未検証。
- 国内: https://oip.manual.canon/USRMA-4777-zz-CS-prsg-jaJP/contents/devu-setmcn-cmn_setmenu-creep_corect.html ; https://kamitoink.com/tools/saddle-creep/ ; https://ta5k.com/tools/units/saddle-creep-shift
- 海外: https://bookletimposer.com/booklet-creep-calculator ; https://helpx.adobe.com/jp/indesign/desktop/print/print-booklets/adjust-creep-settings-in-booklets.html
- 重複確認: 会話内のIndexShiftは改版索引のページ対応。GitHubコミット検索 creep/booklet/中綴じ/FoldMargin/imposition/saddle stitch/クリープ は各0件。apps全一覧は取得失敗、網羅性なし。

## 操作・モデル
外側から紙厚を1行ずつ（最大100枚・400ページ）。必要なら同じ行に実測ずれ下限・上限を追加。未実測行は外側の紙厚累積に誤差率を適用（実測値はその行だけを置換）。左開き、表紙を含む物理ページ番号。各ページの重要要素までの小口/ノド距離と要求余白を入力。各枚の4ページに同一のノド向き移動sを適用し、最悪小口=最小小口−ずれ上限+s、最悪ノド=最小ノド−s。s>=0かつ両要求を満たす刻み付き最小値を求める。範囲が空なら不成立。整数μmで計算。CSV保存、詳細図、印刷ボタン。初期24ページ例: 提案5/6、線形4/6。成立例: 提案6/6、線形5/6。線形案は最内側ずれの中点を均等配分し刻みに丸める参考案。

## テスト・限界
`node test.cjs`: 600件・2974枚を刻み全探索と照合、12異常入力、100枚境界、初期/成立例とCSV合格。`python test_browser.py` (Playwright + /usr/bin/chromium): 初期例・成立例・選択・CSV実保存・入力変更・リセット・390px幅、JS例外/HTTP要求0。file://は環境ポリシーで拒否され、同一HTML直接ロードで検証。実際の紙の変形、圧縮、折り、裁断、綴じ、塗り足し、面付けPDF生成、印刷実出力、右開きは未検証/対象外。推定誤差は利用者指定であり統計的信頼区間ではない。試し刷り必須。
