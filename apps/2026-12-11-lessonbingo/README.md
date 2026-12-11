# LessonBingo — 授業ビンゴ設計室
2026-12-11 / v1.0 / Classroom vocabulary bingo rehearsal and participation coverage, offline.

## 対象と選定理由
小学校外国語担当、英会話教室、教材作成者。文科省の小学校外国語指導案例（4年 Unit 5、p.4）には10語から9語を使うビンゴ活動がある。三省堂の教育コラムも変形ビンゴを紹介。海外のBingo Bakerには印刷・オンライン実施に加えて所要読み上げ数の確率推定がある。国内のJCDIC TOOLSもカード生成・抽選・照合を提供する。既存需要の手掛かりだが、利用者規模・支払意思は未測定。
- https://www.mext.go.jp/component/b_menu/shingi/toushin/__icsFiles/afieldfile/2018/08/22/1395223_0405.pdf#page=4
- https://tb.sanseido-publ.co.jp/english/column/relay_bc/20060710.html
- https://bingobaker.com/view/6329606
- https://tools.jcdic.com/utility/bingo/

## 差別化仮説・使い方
初めの1枚の完成ではなく、予定語数までにクラスの何割が完成条件に到達できるかを比較。固定したカード群を同一の疑似乱数語順で1列・2列ルール比較し、語彙リスト順の厳密なリハーサルも行う。生成済みカードのJSONを編集・取込可能。印刷・JSON出力対応。index.htmlをブラウザで開く（依存なし）。語彙9〜40語、3×3・1〜80枚、100〜3000試行。児童名不要。外部通信・保存サーバーなし。金銭・賞品なしの教材設計用。

## 検証（2026-12-11）
`node test.cjs`：500独立逐次照合、7異常入力、再現性、ルール単調性、共有行、全語到達、80枚×3000試行に合格。`python test_browser.py`：Chromium HTML直接読み込み、JSONダウンロード、入力変更での無効化、異常入力、再生成、390px横溢れ、印刷CSS、JS例外・HTTP要求0に合格。file URLは環境の管理制限で拒否された。実印刷・他ブラウザ・実授業は未検証。ランダム順の値は固定カードのモンテカルロ推定で、学習成果・時間・均等配布を保証しない。カード間の重複は許す。既存600項目の名称を確認、全ソース比較は未実施。
