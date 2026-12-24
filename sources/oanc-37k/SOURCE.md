# OANC_37k（3.7万語の和訳・例文つきリスト）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: kokuren333
- **入手元 / Homepage**: <https://github.com/kokuren333/OANC_37k>
- **ライセンス / License**: ODC-PDDL 1.0（パブリックドメイン提供） (`PDDL-1.0`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 参照のみ — 品質または来歴に留保があるため、そのまま製品に入れず、照合や着想に使う。
- **取得日 / Retrieved**: 2026-12-24

Open American National Corpus に出てくる語形 37,308 個に、推定 CEFR レベル・和訳・英文例・その和訳を付けた表。条件が最もゆるい（表示不要・改変可）英和データで、和訳や例文の下書き・照合に使える。

## ライセンスの根拠（一次情報からの引用）

> **ライセンス**: ODC-PDDL
> **語義や例文**: 部分的に AI (Gemini) を用いて生成

出典: <https://raw.githubusercontent.com/kokuren333/OANC_37k/b5e54bd259c38e4ad016742413c386b511cdc036/README.md>（2026-12-24 確認）

## 帰属表示 / Attribution

OANC_37k word list by kokuren333, https://github.com/kokuren333/OANC_37k (commit b5e54bd), released under the ODC Public Domain Dedication and License (credit not required; given as a courtesy). Glosses, levels and example sentences were generated with Google Gemini; vocabulary from the Open American National Corpus (https://anc.org/).

## 注意点

- 和訳・例文・CEFR レベルは LLM（Gemini）の出力で、人の校閲はない。README は「部分的に AI を用いて生成」とだけ書いており、残りの作り方は説明されていない。作者の解説記事では、辞書サイトのスクレイピングはライセンス上の理由で避けたとしている。
- CEFR レベルはモデルの推定で、Cambridge などの公式データではない。頻度の列はなく、並びはレベル別。
- 見出しは原形でなく語形（42% が -s / -ed / -ing で終わる）。重複 6 件、空欄のある行 12 件、分かち書きの誤り（literalminded など）がある。
- 和訳は1語義のみで、直訳や不整合がある。表示用の語釈にはせず、他のソースとの照合用にとどめる。音声ファイル（74,580 個）は対象外。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `OANC_wordlist.csv` | 5.0 MB | 要取得 | word, CEFR, Japanese, Example, Example_JP。37,308 行 |
| `LISENCE.txt` | 15 KB | 要取得 | PDDL の条文（上流のファイル名の綴りのまま） |
| `README.md` | 1 KB | 要取得 | ライセンスと生成方法の記載 |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/oanc-37k/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only oanc-37k --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `OANC_wordlist.csv`: <https://raw.githubusercontent.com/kokuren333/OANC_37k/b5e54bd259c38e4ad016742413c386b511cdc036/OANC_wordlist.csv>
- `LISENCE.txt`: <https://raw.githubusercontent.com/kokuren333/OANC_37k/b5e54bd259c38e4ad016742413c386b511cdc036/LISENCE.txt>
- `README.md`: <https://raw.githubusercontent.com/kokuren333/OANC_37k/b5e54bd259c38e4ad016742413c386b511cdc036/README.md>

</details>

