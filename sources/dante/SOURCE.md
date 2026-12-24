# DANTE（Database of ANalysed Texts of English）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Foras na Gaeilge; Sue Atkins, Adam Kilgarriff, Michael Rundell (Lexicography MasterClass)
- **入手元 / Homepage**: <https://github.com/lexicalcomputing/dante>
- **ライセンス / License**: CC BY 4.0 (`CC-BY-4.0`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 中核 — 単語帳・例文づくりの土台として推奨。
- **取得日 / Retrieved**: 2026-12-24

プロの辞書編集者がコーパスから作った英語の語彙データベース（見出し語 4.2 万、句動詞 約 2,900、成句 約 1.3 万、複合語 約 2.1 万）。語義ごとに短い定義・文型・コロケーション・分野ラベル（fin, bus-adm, comm, empl など）が付く。熟語・句動詞・コロケーションの目録を作るときの最良の土台。

## ライセンスの根拠（一次情報からの引用）

> The database was commissioned by Foras na Gaeilge who as the sole copyright holder released Dante in 2024 under the CC-BY license.

出典: <https://raw.githubusercontent.com/lexicalcomputing/dante/975bcae6bfc541a21d7b7903a162e16a634ba0d6/README.md>（2026-12-24 確認）

## 帰属表示 / Attribution

DANTE - Database of ANalysed Texts of English, © Foras na Gaeilge; designed by Sue Atkins, Adam Kilgarriff and Michael Rundell. Source: https://github.com/lexicalcomputing/dante (commit 975bcae; https://www.dantedictionary.com). Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## 注意点

- **用例（`<EX>` 要素）は取り込まない。** 用例はウェブや新聞から取った無編集のコーパス文（約 64 万文）で、第三者の文章であり、ライセンスを出した Foras na Gaeilge が許諾できるものではない。使うのは見出し語・定義・文型・ラベル・コロケーションの一覧だけ。
- 本体（`dante.xml`、139 MB、Git LFS）は大きいので「要取得」。抜粋を公開するときは `<EX>` を削除してから。
- CC BY 4.0 であることは、リポジトリの README・LICENSE・CITATION.cff、dantedictionary.com、EURALEX 2024 の発表要旨（Foras na Gaeilge の職員が共著）で一致している。forasnagaeilge.ie 自体には記載が見つからなかった。
- 頻度情報と日本語はない。頻度は別のデータ（Google Books Ngram、字幕コーパスの統計）で補う。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `README.md` | 3 KB | 同梱 | ライセンスの記載と引用方法 |
| `LICENSE` | 18 KB | 同梱 | CC BY 4.0 の条文 |
| `CITATION.cff` | 2 KB | 同梱 | 引用情報（license: CC-BY-4.0） |
| `dante.xml` | 132.4 MB | 要取得 | データベース本体（XML、UTF-8） |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/dante/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only dante --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `README.md`: <https://raw.githubusercontent.com/lexicalcomputing/dante/975bcae6bfc541a21d7b7903a162e16a634ba0d6/README.md>
- `LICENSE`: <https://raw.githubusercontent.com/lexicalcomputing/dante/975bcae6bfc541a21d7b7903a162e16a634ba0d6/LICENSE>
- `CITATION.cff`: <https://raw.githubusercontent.com/lexicalcomputing/dante/975bcae6bfc541a21d7b7903a162e16a634ba0d6/CITATION.cff>
- `dante.xml`: <https://media.githubusercontent.com/media/lexicalcomputing/dante/975bcae6bfc541a21d7b7903a162e16a634ba0d6/dante.xml>

</details>

