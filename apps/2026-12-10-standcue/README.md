# StandCue — 譜面台の入替計画 / Paper score swap planner

2026-12-10 MVP。`index.html` をブラウザで開く（外部依存なし）。演奏順を `ページ番号,直前の休み秒数` の1行1区間で入力。先頭は休み0、反復も展開して記入。同時表示1–8ページ、最大300区間、秒数0–3600（小数3桁）。計算・JSON保存・印刷表示に対応。

## ターゲットと選定理由
紙のパート譜を使う演奏者、吹奏楽・室内楽の譜面担当者。国内の[紙譜の蛇腹製本・譜めくり解説](https://emmus.jp/sheet-music-accordion-binding/)は休み時間と次の見開きの視認を問題にする。[日本App StoreのforScore](https://apps.apple.com/jp/app/forscore/id363738376?platform=ipad)にも1,080件の評価（調査時表示）。海外の[forScore](https://forscore.co/kb/links/)は反復リンク・ページ並替、[Maestro](https://www.maestroscore.app/ja/manual/layout-and-printing/)は休みに合わせた改ページ、[MuseScore](https://musescore.org/en/handbook/3/viewing-and-navigation)は改ページ指定を提供。需要の間接証拠であり、紙譜専用の支払意思や市場規模は未検証。

## 差別化仮説
譜面を再組版・電子化せず、既存ページを任意の組に事前準備し、演奏順（反復含む）と実測休み時間で入替を計画する。動的計画法は休み不足の入替回数、総不足ミリ秒、全入替回数の順で辞書式最小化。前から容量いっぱいに詰める貪欲法と比較。初期例は両方式とも2回入替だが不足1回→0回。差別化は調査範囲の仮説で、独占性は未証明。

## 検証（実行済み）
- `node test.cjs`: 500乱数ケースを独立した全分割列挙と照合、固定・境界4件、不正入力7件合格。
- `python test_browser.py`（Playwright、Chromium環境）: HTML直接読込、初期例、容量変更、旧結果無効化、JSON実ダウンロード、異常入力、初期化、390px幅合格。JS例外・外部HTTP要求0。file URLは環境ポリシーで拒否。

## 制約・重複調査
ばらの紙を各組として準備可能、全組一括交換・交換時間一定、演奏区間内部の部分交換なし。紙の枚数・譜面台の物理寸法・楽器の持替・楽譜解析・演奏順自動展開は対象外。休み不足ゼロでも演奏成功は保証しない。実演・印刷・他ブラウザ未検証。既知の直近作品とGitHubコミット検索（page turn、譜めくり、pageturn）に直接の重複なし。apps一覧取得失敗のため全作品との比較未完了。登録・外部API・通信・個人情報収集なし。
