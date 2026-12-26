# RevealLabel — 話者名の公開時期監査
2026-12-26 / MVP。`index.html` をブラウザで開く。外部API・登録・通信・自動保存なし。架空IDを利用する。

## ターゲット・選定理由
バリアフリー字幕（SDH）の制作者、映像翻訳者、教育・自主映画の編集担当。国内のMASCは話者識別の必要性と状況判断を明示。おこ助AIの制作ガイドは人物名の途中判明によるネタバレを具体的に指摘。海外のW3Cは字幕に話者識別・意味ある効果音を含むと説明。Fluenは話者認識・ラベル設定、Subtitle Editは字幕QCを提供。2026-12-26確認。制作需要の傍証であり、本ツールの市場規模・売上・支払意思は未検証。
- https://www.npo-masc.org/production
- https://www.okosuke.jp/seisaku
- https://www.w3.org/WAI/media/av/captions/
- https://www.fluen.ai/help/speaker-identification
- https://github.com/SubtitleEdit/subtitleedit/blob/main/docs/features/netflix-errors.md

## 差別化・使い方
編集者が定義したキャラクターID・時刻別の許可名・必須/任意と字幕の表示区間を照合。将来だけで許可される名前の先出し、許可外、必須名省略、未定義区間を別判定。境界をまたぐ字幕は区間分割して表示。ルール・字幕各1000行、整数ms、半開区間、最大24時間。ルールの同一IDの重複は拒否。前後空白除去後の完全一致。最大10万判定区間、画面2000件・JSON全件。例は7字幕、8区間（適合3、先出し2、他3）。既存778項目の名称と関連README20件を照合：CaptionWindowは表示区間の集合比較、CaptionBridgeはタイミング調整、CaptionScrim Auditは背景コントラスト、本作は時点別の話者名許可規則。全コード比較・競合全機能確認は未実施。

## テスト・限界
`node test.cjs`: 固定7検査・1ms刻み参照400ケース合格。`python test_browser.py`: ChromiumへのHTML直接挿入で初期例、フィルタ、JSON実保存、入力変更時無効化、重複拒否、初期化、幅390px横溢れなし、HTTP通信・JS例外なしを確認。file:// は環境の管理ポリシーで拒否されたため未確認。SRT/VTT直接取込、話者自動認識、物語上の真偽や必要性、Safari、現場有用性は未検証。手入力した表示名の許可規則への適合監査であり、作品の品質・アクセシビリティ適合を保証しない。
