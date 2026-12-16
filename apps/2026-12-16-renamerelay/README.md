# RenameRelay — 改名順序ラボ (2026-12-16)

## 目的と市場
対象: 写真・制作素材・研究データの納品担当者、開発者、ファイル整理を行う人。国内では2026-09-17公開の[衝突と順序事故の検証記事](https://zenn.dev/aishigoto_lab/articles/filename-rename-silent-loss)が具体的な課題を示す。[BOOTHの改名ツール](https://booth.pm/ja/items/9270389)は2026-12-01公開・980円。海外では[Advanced Renamer](https://www.advancedrenamer.com/)が2026-12-09に4.30を公開し、[AT Batch Renamer](https://github.com/airtaxi/AT-Batch-Renamer)は全項目の一時名退避を実装。国内の[FileName Preflight](https://booth.pm/en/items/8941460)や[AZ Tools](https://aztools.app/ja/t/bulk-file-renamer/)も競合する。市場規模・購入実績・支払意思は未確認。

差別化仮説: 既存の改名対応表をそのまま検査し、空き名への連鎖を逆順に処理、循環ごとに1回だけ一時名に退避する最少操作の計画を提示。実行せずに仮想フォルダで一手ずつ追跡し、JSONで引き継げる。一般的な静的衝突検査・全項目退避との差であり、世界初の主張ではない。

## 使い方
index.htmlをブラウザで開く。1行に元名 TAB 新名、変更しない項目は元名だけ。1フォルダの全既存項目（変更しないものも）を入力する。比較方式を選んで計算、次の操作を試す。JSONは計画であり実行スクリプトではない。実ファイルを読み込まず、変更せず、外部通信・永続保存なし。

## モデルと限界
最大500項目。元名と最終名それぞれの比較キーが一意であることが前提。空き先がない循環には一時名を1個確保するため、変更数+循環数がモデル内の最小操作数。大小文字/正規化だけの改名は近似モードでは自己循環として扱う。NFC+Unicode小文字化は実際のOS照合規則の再現ではない。Windowsの[命名規則](https://learn.microsoft.com/en-us/windows/desktop/FileIO/naming-a-file)を参考に、両モードで保守的な単一名制約を設けた。パス長、不可視文字、実ファイルシステム、同時操作、欠落した既存名、権限、ロールバックは未検証。実作業前にバックアップと再確認が必要。

## テスト
- `node test.cjs`: 1〜7項目の全順列5,913件（最少操作数と各手の非衝突を確認）、乱数対応表500件、境界5件、拒否15件、合格。
- `python test_browser.py`: Chromiumで6手の試行、JSONダウンロード、初期化、衝突拒否、比較方式、入力変更時の無効化、390px幅の横溢れなしを確認。ページ例外・HTTP要求0件。HTML直接ロード。実ファイル改名・他ブラウザは未試験。
- 重複調査: 会話内の過去作品と比較。GitHubコミット検索 rename / RenameRelay / リネーム / Unicode / filename は各0件。apps一覧の取得は失敗し、全作品照合は未完了。
