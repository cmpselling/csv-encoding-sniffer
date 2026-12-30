# CSV Encoding Sniffer

[日本語](#日本語) · [English](#english) · [MIT](LICENSE)

## 日本語

CSVを開くと日本語が文字化けする、あるいはJSONの読み込みに失敗する場合に、文字コードの候補とファイルの形式を手元で確認できます。Python 3.10以上の標準ライブラリだけで動きます。入力ファイルの変更や外部送信は行いません。

このフォルダで次のコマンドを実行してください。自分のファイルを調べるには、末尾のパスを差し替えます。

```sh
python3 csv_encoding_sniffer.py examples/menu.csv
# UTF-8 | CSV records=3 fields=3
python3 csv_encoding_sniffer.py examples/menu.json
# UTF-8 | JSON OK
```

- 小さなファイル向けです。全体をメモリに読み込み、UTF-8のBOM、ASCII、UTF-8、CP932の順に判定します。複数の文字コードで読める場合があるため、結果は目安です。
- 拡張子が `.json` なら構文を確認します。項目の意味やスキーマは検証しません。それ以外はカンマ区切りのCSVとして読み、空行を除いて見出しを含む各レコードの列数を比較します。1列でも通るため、区切り文字も確認してください。
- 終了コードは正常時が `0`、内容のエラーが `1`、読み込みや引数のエラーが `2` です。テストは `python3 -B -m unittest -v` で実行できます。

### 関連する有料製品（BOOTH）

- [O01 注文・入金照合ツール](https://cmpse.booth.pm/items/9567562) で、注文と入金をIDごとに突き合わせ、金額の差や片方にしかない行を確認できます（[無料サンプル](https://cmpse.booth.pm/items/9568146)あり）。
- [O02 n8nテンプレート3本セット](https://cmpse.booth.pm/items/9567699) は、問い合わせの振り分け、請求一覧のCSV出力、SNSの下書き作成に使えます。
- [O14 適格請求書8%・10%検算CLI](https://cmpse.booth.pm/items/9568063) は、所定の形式の請求書テキストをCSVに転記し、税額と合計を確認するツールです。その他の公開物は[ショップ](https://cmpse.booth.pm/)をご覧ください。

## English

Seeing garbled Japanese in a spreadsheet or a JSON import error? Check the likely encoding and file structure locally with Python 3.10+ and its standard library. The script leaves your file unchanged and sends nothing over the network.

Run these commands from this directory, then substitute your own file path.

```sh
python3 csv_encoding_sniffer.py examples/menu.csv
# UTF-8 | CSV records=3 fields=3
python3 csv_encoding_sniffer.py examples/menu.json
# UTF-8 | JSON OK
```

- Use small files. The script reads the whole file into memory. It checks for a UTF-8 BOM, then tries ASCII, UTF-8 and CP932 in order. Several encodings can decode the same bytes, so treat the result as a hint.
- A `.json` extension selects JSON syntax checking. No schema or business rules are checked. Other files are read as comma-separated CSV. Each record must match the first record’s field count. Counts include the header and skip empty lines. A single column passes, so check the delimiter if you expected more fields.
- Exit codes are `0` for success, `1` for invalid content and `2` for file or argument errors. Run the tests with `python3 -B -m unittest -v`.

### Related paid products on BOOTH

- [O01 CSV/TSV reconciliation](https://cmpse.booth.pm/items/9567562) compares orders and payments by ID to find amount differences and missing records ([free sample](https://cmpse.booth.pm/items/9568146) available).
- [O02 n8n templates](https://cmpse.booth.pm/items/9567699) cover inbox triage, invoice CSV exports and social post drafts.
- [O14 invoice-to-CSV checker](https://cmpse.booth.pm/items/9568063) converts invoice text in a prescribed format to CSV and checks tax amounts and totals. See the [shop](https://cmpse.booth.pm/) for all tools.
