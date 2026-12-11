# NeedleCache / 糸こま交換プラン
2026-12-11 · MVP 1.0 · `index.html` をブラウザで開く（登録・通信・依存ライブラリなし）。

## 対象・選定理由
多針刺繍ミシンを使う小規模工房・教室・作家。色切替と物理的な糸こま交換は別で、複数針に載せた糸を再利用すると装着回数を減らせる。国内のブラザーは11色以上の模様での交換・再割当、海外向けFAQは針位置の交換設定を説明。Wilcom/Hatchは重なりを保存する色順最適化、Ink/Stitchは刺繍順の編集を提供。既存機にも交換削減機能があるので、独自性はアルゴリズムそのものではなく機種横断の事前比較という仮説。市場規模・検索数・支払意思は未確認。
- 日本: https://faq.brother.co.jp/app/answers/detail/a_id/2068
- 海外: https://support.brother.com/g/b/faqend.aspx?c=us_ot&faqid=faqh00000394_000&lang=en&prod=hf_600_2eus
- 競合: https://hatch.embroideryhelp.net/v3/en/OnlineHelp/Editing/edit_advanced/Optimize_color_changes.htm ; https://inkstitch.org/docs/workflow/

## 差別化仮説・使い方
固定の縫い順と現在の針棒（1〜15本、空きは -）、必要色（最大500工程）、装着秒数を入力。将来の必要時点が最も遠い糸を外すBelady型最適化と、最も長く使っていない糸を外すLRUを比較。空きへの装着も1回。針数1〜15の比較（現状の針を先頭から維持し、増設分は空き）、工程別針番号・交換対象、交換のみの絞り込み、JSON保存・印刷。サンプル13工程はLRU9回→最少5回、45秒/回なら180秒差。モデルは全針交換可能・同額・残量十分・固定順・必要時装着のみ。色順、機種固有の停止回数・針配置・機械動作、実作業時間は最適化しない。実機の安全・適合性を保証しない。

## 検証
`node test.cjs`: 500乱数ケースを独立全分岐DPと照合、工程再生・LRU比較、異常入力7件、15針500工程の境界試験に合格。`python test_browser.py` (Playwright + Chromium): HTML直接読込で初期値、絞り込み、LRU切替、JSON実ダウンロード、異常入力・旧結果無効化、リセット、390px幅、JS例外・外部HTTP要求0件を確認。file URLは環境で失敗したため直接読込。実機・他ブラウザ・ユーザ評価未検証。

## 重複確認
専用ブランチの598項目名と関連14 READMEを確認。ITORELAYは単針で作品間の順序最適化、StitchRouteは手刺しの経路、SpoolFit/Relayは3Dプリントの残量割付であり、本案とは対象と操作が異なる。全既存ソースの網羅照合は未実施。
