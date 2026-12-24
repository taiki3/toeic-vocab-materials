# mGSL（marmooo's General Service List）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: marmooo
- **入手元 / Homepage**: <https://github.com/marmooo/mGSL>
- **ライセンス / License**: CC BY-SA 4.0（頻度は Google Books Ngram 由来＝CC BY 3.0） (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 参照のみ — 品質または来歴に留保があるため、そのまま製品に入れず、照合や着想に使う。
- **取得日 / Retrieved**: 2026-12-24

Google Books の頻度順に並べた英語の見出し語 31,327 語に、短い和訳を1–3個付けた一覧。TSL の 98.4% を含み、和訳の第2の意見や頻度順位の参考になる。

## ライセンスの根拠（一次情報からの引用）

> \## License
> CC-BY-SA-4.0

出典: <https://raw.githubusercontent.com/marmooo/mGSL/5c7084443c985fc59fc4cbdb278da24fe9ac8548/README.md>（2026-12-24 確認）

## 帰属表示 / Attribution

mGSL (marmooo's General Service List) by marmooo, https://github.com/marmooo/mGSL (commit 5c70844), licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Word counts derive from the Google Books Ngram Corpus (CC BY 3.0) via marmooo/google-ngram-small-en; lemmatisation uses AGID (Kevin Atkinson).

## 注意点

- 和訳の出所が文書化されていない。2025 年 3 月までの版は和訳の 77.5% が「ANC単語頻度準拠 英和辞典」由来（その語釈は著作権を留保している GENE95 とほぼ重なる）、20.8% が EJDict 由来だった。2025-08-24 に和訳ファイルが丸ごと差し替えられ、現在の版は旧版とほとんど一致しない（機械生成とみられる）が、方法の説明はない。
- このため同梱せず参照用にしている。使う場合は必ずこのコミットの `dist/` だけを取り、古いコミットや履歴全体を取り込まない。
- 和訳は1語義のみで品詞がなく、ずれもある（submission→服従、deduction→推論、invoice→請求書|書類）。JMdict やウィクショナリーと食い違うときはそちらを優先する。
- `mGSL.lemmatized.lst` は和訳を含まない頻度データ（Google Books Ngram 由来なので扱いは CC BY 3.0 相当）。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `mGSL.csv` | 727 KB | 要取得 | 見出し語と和訳（`lemma,訳1\|訳2`）。31,327 行 |
| `mGSL.lemmatized.lst` | 875 KB | 要取得 | 見出し語と出現数。60,458 行 |
| `LICENSE` | 20 KB | 要取得 | CC BY-SA 4.0 の条文 |
| `README.md` | 2 KB | 要取得 | ライセンスと頻度データの出典 |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/mgsl/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only mgsl --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `mGSL.csv`: <https://raw.githubusercontent.com/marmooo/mGSL/5c7084443c985fc59fc4cbdb278da24fe9ac8548/dist/mGSL.csv>
- `mGSL.lemmatized.lst`: <https://raw.githubusercontent.com/marmooo/mGSL/5c7084443c985fc59fc4cbdb278da24fe9ac8548/dist/mGSL.lemmatized.lst>
- `LICENSE`: <https://raw.githubusercontent.com/marmooo/mGSL/5c7084443c985fc59fc4cbdb278da24fe9ac8548/LICENSE>
- `README.md`: <https://raw.githubusercontent.com/marmooo/mGSL/5c7084443c985fc59fc4cbdb278da24fe9ac8548/README.md>

</details>

