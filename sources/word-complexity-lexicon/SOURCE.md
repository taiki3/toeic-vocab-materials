# Word-Complexity Lexicon

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Mounica Maddela, Wei Xu
- **入手元 / Homepage**: <https://github.com/mounicam/lexical_simplification>
- **ライセンス / License**: MIT (`MIT`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

頻出 15,180 語について、人が付けた難しさの評定（1〜6 の平均値）。TSL の 77.4% を含むので、CEFR のリストに無い語の難易度の目安になる。

## ライセンスの根拠（一次情報からの引用）

> MIT License
>
> Copyright (c) 2024 Mounica Maddela
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction

出典: <https://raw.githubusercontent.com/mounicam/lexical_simplification/85788879c1a234e8cdf11b9425f3e65d8e3fe43e/LICENSE>（2026-12-24 確認）

## 帰属表示 / Attribution

Word-Complexity Lexicon from Maddela, M. & Xu, W. (2018), "A Word-Complexity Lexicon and A Neural Readability Ranking Model for Lexical Simplification", EMNLP 2018. https://github.com/mounicam/lexical_simplification. MIT License, Copyright (c) 2024 Mounica Maddela. Unmodified.

## 注意点

- 評定者は英語が流暢な非母語話者 11 人（1語あたり 5–7 人、一致度 0.64）。
- 見出しは語形で、大文字小文字が混在し（`Vendor`, `Quarterly`）、固有名詞も多い。小文字化して引く。品詞はない。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `lexicon.tsv` | 209 KB | 同梱 | 語と平均評定。15,180 行 |
| `README.txt` | 641 B | 同梱 | 形式の説明 |
| `LICENSE` | 1 KB | 同梱 | MIT ライセンス（データと一緒に配布する） |
| `lexicon_annotations.tsv` | 512 KB | 要取得 | 評定者ごとの値 |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/word-complexity-lexicon/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only word-complexity-lexicon --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `lexicon.tsv`: <https://raw.githubusercontent.com/mounicam/lexical_simplification/85788879c1a234e8cdf11b9425f3e65d8e3fe43e/word_complexity_lexicon/lexicon.tsv>
- `README.txt`: <https://raw.githubusercontent.com/mounicam/lexical_simplification/85788879c1a234e8cdf11b9425f3e65d8e3fe43e/word_complexity_lexicon/README.txt>
- `LICENSE`: <https://raw.githubusercontent.com/mounicam/lexical_simplification/85788879c1a234e8cdf11b9425f3e65d8e3fe43e/LICENSE>
- `lexicon_annotations.tsv`: <https://raw.githubusercontent.com/mounicam/lexical_simplification/85788879c1a234e8cdf11b9425f3e65d8e3fe43e/word_complexity_lexicon/lexicon_annotations.tsv>

</details>

