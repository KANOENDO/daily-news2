# daily-news2

毎朝のデジタル新聞(A4・5ページ)を作るためのファイルです。

- `kit/rules.md` 編集のルール(取材、採用基準、手順)
- `kit/papers.md` 論文の在庫
- `kit/guide.md` 紙面の書き方とイラスト一覧
- `kit/pages.html` その日の紙面の中身(最初は2026年12月31日の見本)
- `kit/make.py` 組み立て、画像・PDFの出力、はみ出しの検査
- `kit/history.py` 履歴の確認と追記
- `kit/send.sh` Discordへの送信
- `history.json` 掲載の履歴
- `out/` できあがった紙面

直下の `template.html` `build.py` `render.py` `pages.html` は2026年までの旧デザイン用です。
フォントは Zen Kaku Gothic New と Barlow Condensed(SIL Open Font License、`kit/fonts/` に同梱)です。
