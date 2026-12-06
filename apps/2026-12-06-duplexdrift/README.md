# DuplexDrift — 表裏ずれ診断 / Duplex registration diagnostics

2026-12-06 · MVP v1.0 · `index.html` をブラウザで開く。インストール・外部通信不要。

## 対象と選定理由
自宅印刷のカード・名刺・手帳リフィル制作者、小規模印刷工房。国内のキヤノン公式資料に表裏の印刷ずれが記載され、青猫TOOLSは平行移動補正を提供。海外PrintTCGも校正用紙・オフセットを提供している。既存製品で課題の存在を確認したが市場規模・支払意思は未検証。
- https://oip.manual.canon/FAQ01-0605-zz-PS_x2-jaJP/contents/PS1350-mcn_set_ajst-fix_misalignmentimg.html
- https://aoneko-tools.com/duplex-print-alignment/
- https://printtcg.com/alignment.html

## 差別化仮説・操作
平行移動のみでは合わない場合を、四隅でのアフィン最小二乗推定と推定外の非対称な第5点で判定。許容誤差内の最も単純なモデルを採用し、両方不合格なら補正を見送る。A4/Letter縦・長辺/短辺反転に対応。測定用紙を100%両面印刷し、表から見たずれ（右・下が正）を入力する。逆行列を裏面座標へ変換し、SVG用行列とJSONを出力、補正後の検証用紙を印刷できる。架空の初期例では許容0.35mmに対し平行移動の推定点最大誤差1.9221mm、アフィンの検証点誤差0.0028mm。実測での改善値ではない。

## 検証と限界
`node test.cjs`：固定6チェック、生成500件の逆変換、500件の検証点不一致拒否に合格。`python test_browser.py`：Playwright＋システムChromiumでHTML直接読み込み、JSONダウンロード、印刷用DOM・印刷CSS、無効化、不正値、390px幅を確認。JS例外・外部HTTP要求0件。file URLは環境管理制限で拒否。実機印刷・印刷ダイアログ・他ブラウザは未検証。印刷の余白・倍率を確認し、補正点が印刷可能領域を外れる場合は使用しない。第5点は非線形変形全体や紙ごとの変動を保証しない。元PDF/画像加工、プリンタ設定変更、個人情報収集・課金なし。単一用紙上の安定したアフィン近似を仮定。

重複確認：会話内の先行作品およびGitHubのduplex / registration / 両面印刷 / DuplexDriftコミット検索（該当なし）。専用ブランチのapps全一覧・全ソースは未取得。
