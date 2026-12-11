# SideMasterGate / カセット入稿検算
2026-12-11 · MVP 1.0 · index.html をブラウザで開く。登録、音源アップロード、外部API、課金なし。

## 対象・選定理由
自主制作レーベル、カセット複製の発注担当者。国内 [CASSETTE-EXPRESS](https://cassette-express.com/master_guide/) は長い面に合わせる製作方式、海外 [MonotypePressing](https://monotypepressing.com/faq/) はA面がB面より10秒以上長い条件を説明。[National Audio Company](https://www.nationalaudiocompany.com/cassette-duplication/prepare-your-audio-and-your-album-art/cassette-duplication-guidelines/) は面別マスターを案内。発注条件差の実務上の根拠であり、利用者数や支払意思の証明ではない。
競合: 国内 [Hayakit](https://hayakit.com/ja/cassette-jikan/) は曲順分割・Jカード、海外 [Pixanami](https://pixanami.com/tools/cassette-side-planner) は面割り・長さ・曲の固定、[TapeTurn](https://play.google.com/store/apps/details?id=com.goblingcompany.tapeturn) は面別実測時間・録音手順。2026-12-11確認。
差別化仮説: 面割りそのものではなく、同じ面別マスターを複数発注先の時間条件に適合させる入稿前検算。個別成立と共通成立を比較し、末尾無音の最小量を算出する。競合全機能・収益性は未検証。

## 操作・モデル
曲名|分:秒|次曲との連結0/1、発注先ID|A最小|A最大|B最小|B最大|A−B最小|A−B最大（秒）を入力。最大100曲・20社。曲順固定、面内のみ曲間を加算、連結位置の分割は禁止。全分割を列挙し、共通の各面上下限と差の範囲を交差させ、必要な面の末尾無音を増やす。追加無音合計→長い面の尺→分割位置の順で最小化。初期架空例: 3曲目の後、A面20:54、B面22:04、工場Aは80秒・Bは40秒の追加で個別成立、共通はAに80秒追加（22:14/22:04）。追加上限79秒では共通不成立。JSON保存・印刷。

## 検証と制限
node test.cjs: 独立全列挙1000ケース、異常入力8件、固定・境界6チェック合格。python test_browser.py: ChromiumでHTML直接読み込み、分割選択、JSON実ダウンロード、旧結果無効化、異常入力、リセット、390px幅を確認。JS例外・HTTP要求0件。file URLは管理者制限で起動できず直接読み込みで代替。実機・実印刷・他ブラウザ未検証。整数秒・末尾無音のみ、音質、リーダー、実速度、音源形式、曲間フェード、契約・発注可否は対象外。発注先の実条件を必ず確認。
重複確認: 専用ブランチ609項目の名称と関連6作品のREADMEを確認。GrooveBoundary/GrooveBoundはレコードの面割り、本作はカセット複数発注先への共通マスター。全ソース網羅比較は未実施。StarPackと重複する望遠鏡案は採用しなかった。
