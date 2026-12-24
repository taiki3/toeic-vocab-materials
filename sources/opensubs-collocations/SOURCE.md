# opensubs-collocations（字幕コーパスのコロケーション統計）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: vladvlasov256（Hugging Face）
- **入手元 / Homepage**: <https://huggingface.co/datasets/vladvlasov256/opensubs-collocations>
- **ライセンス / License**: CC BY 4.0（公開者による表示） (`CC-BY-4.0`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 参照のみ — 品質または来歴に留保があるため、そのまま製品に入れず、照合や着想に使う。
- **取得日 / Retrieved**: 2026-12-24

映画・ドラマ字幕 約 1 億行から抽出した英語の2語の組 15,000 件（動詞＋前置詞／副詞、形容詞＋名詞、動詞＋名詞が各 5,000）と、出現数・PMI。話し言葉での句動詞・コロケーションの頻度順位の目安になる。

## ライセンスの根拠（一次情報からの引用）

> CC-BY 4.0 (following OpenSubtitles licensing).

出典: <https://huggingface.co/datasets/vladvlasov256/opensubs-collocations/raw/d051fefa5b85c9ffe6882eace8a1abe5543ee730/README.md>（2026-12-24 確認）

## 帰属表示 / Attribution

OpenSubtitles Collocations (English) by Hugging Face user vladvlasov256, https://huggingface.co/datasets/vladvlasov256/opensubs-collocations, licensed under CC BY 4.0. Statistics derived from OPUS OpenSubtitles v2018 (P. Lison and J. Tiedemann, 2016; http://www.opensubtitles.org/).

## 注意点

- 公開者は「OpenSubtitles のライセンスに従う」と書いているが、OPUS / OpenSubtitles は CC ライセンスを出していない（OPUS は opensubtitles.org へのリンクを求め、「テキストは当方の所有物ではない」としている）。配布されているのは語の組の統計だけで字幕の文章は含まれないが、根拠の説明は正確でないので参照用にとどめる。
- 上位は良質（come on, look for, take care, pay attention）だが、下位は OCR や解析の誤りが多い。出現数で足切りして使う。
- 「動詞＋前置詞」（listen to など）と本来の句動詞が混ざっている。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `en.jsonl` | 1.7 MB | 要取得 | 英語の2語の組 15,000 行（JSONL） |
| `README.md` | 3 KB | 要取得 | データセットカード（ライセンスと抽出方法） |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/opensubs-collocations/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only opensubs-collocations --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `en.jsonl`: <https://huggingface.co/datasets/vladvlasov256/opensubs-collocations/resolve/d051fefa5b85c9ffe6882eace8a1abe5543ee730/data/en.jsonl>
- `README.md`: <https://huggingface.co/datasets/vladvlasov256/opensubs-collocations/raw/d051fefa5b85c9ffe6882eace8a1abe5543ee730/README.md>

</details>

