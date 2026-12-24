# Word Frequencies in Written and Spoken English（BNC 頻度表）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Geoffrey Leech, Paul Rayson, Andrew Wilson（Lancaster University, UCREL）
- **入手元 / Homepage**: <https://ucrel.lancs.ac.uk/bncfreq/>
- **ライセンス / License**: CC BY-SA 2.0 UK: England & Wales (`CC-BY-SA-2.0-UK`)
- **区分 / Tier**: C（同梱のみ）— 再配布・改変は可能だが GPL には取り込めない（CC BY 2.x/3.0、CC BY-SA 2.x/3.0、独自の利用条件など）。元のライセンスのまま独立したディレクトリとして置く。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

British National Corpus（1億語）の見出し語×品詞ごとの頻度表。足切りなしの完全版は TSL の 99.1% を含み、各見出し語の主な品詞を決めるのに使える（wordfreq には品詞がない）。

## ライセンスの根拠（一次情報からの引用）

> These lists are licensed under a Creative Commons Attribution-Share Alike 2.0 UK: England & Wales License.

出典: <https://ucrel.lancs.ac.uk/bncfreq/>（2026-12-24 確認）

## 帰属表示 / Attribution

Leech, G., Rayson, P. & Wilson, A. (2001). Word Frequencies in Written and Spoken English: based on the British National Corpus. London: Longman. Frequency lists from https://ucrel.lancs.ac.uk/bncfreq/, licensed under CC BY-SA 2.0 UK: England & Wales (http://creativecommons.org/licenses/by-sa/2.0/uk/).

## 注意点

- CC BY-SA 2.0 UK は GPL に取り込めない。使うなら独立したディレクトリに置く。
- 頻度は100万語あたりの整数なので、まれな語は粗い（reimbursement = 2）。1990 年代の英国英語で、e-book・smartphone・webpage などはない。
- 文字コードは ISO-8859-1。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `1_1_all_fullalpha.zip` | 4.2 MB | 要取得 | 足切りなしの完全版（見出し語, 品詞, 異形, 頻度, 範囲, 分散） |
| `1_1_all_alpha.txt` | 436 KB | 要取得 | 書籍掲載分（100万語あたり 10 以上の 6,667 見出し語） |
| `1_1_key.txt` | 436 B | 要取得 | 列の説明 |
| `lemmalist.txt` | 814 B | 要取得 | 記号（:, @, %）の説明 |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/leech-bnc-frequency/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only leech-bnc-frequency --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `1_1_all_fullalpha.zip`: <https://ucrel.lancs.ac.uk/bncfreq/lists/1_1_all_fullalpha.zip>
- `1_1_all_alpha.txt`: <https://ucrel.lancs.ac.uk/bncfreq/lists/1_1_all_alpha.txt>
- `1_1_key.txt`: <https://ucrel.lancs.ac.uk/bncfreq/lists/1_1_key.txt>
- `lemmalist.txt`: <https://ucrel.lancs.ac.uk/bncfreq/lists/lemmalist.txt>

</details>

