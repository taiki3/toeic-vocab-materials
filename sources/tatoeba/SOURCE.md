# Tatoeba（英語–日本語の対訳文）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Tatoeba の投稿者（文ごとに異なる）
- **入手元 / Homepage**: <https://tatoeba.org/en/downloads>
- **ライセンス / License**: CC BY 2.0 FR（一部の英文は CC0 1.0） (`LicenseRef-CC-BY-2.0-FR`)
- **区分 / Tier**: C（同梱のみ）— 再配布・改変は可能だが GPL には取り込めない（CC BY 2.x/3.0、CC BY-SA 2.x/3.0、独自の利用条件など）。元のライセンスのまま独立したディレクトリとして置く。
- **位置づけ / Role**: 参照のみ — 品質または来歴に留保があるため、そのまま製品に入れず、照合や着想に使う。
- **取得日 / Retrieved**: 2026-12-24

ボランティアによる例文と翻訳のコレクション（英日の対応 約 28 万組）。短い日常文が中心。条件つきで使えるが、古い部分に市販書由来の文が混じっているため、絞り込みが必須。

## ライセンスの根拠（一次情報からの引用）

> These files are released under CC BY 2.0 FR. [...] A part of our sentences are also available under CC0 1.0.

出典: <https://tatoeba.org/en/downloads>（2026-12-24 確認）

## 帰属表示 / Attribution

Example sentences from the Tatoeba Project (https://tatoeba.org), licensed under CC BY 2.0 FR (https://creativecommons.org/licenses/by/2.0/fr/). Each row must give the Tatoeba sentence ID and the contributor's username; sentence page: https://tatoeba.org/sentences/show/&lt;ID>.

## 注意点

- **古い対訳（文 ID が 330,000 以下、作成日なし）は使わない。** 田中コーパスから取り込まれた部分で、市販の単語帳の例文が混じっている。検証では、DUO 3.0 の例文として第三者の暗記カードに載っている 80 文のうち 25 文が、現行の英日対訳に一字一句そのまま見つかった。語の網羅率で文を選ぶと、重要語の詰まったそうした文がまさに選ばれてしまう。
- 田中コーパス自体（EDRDG が配布する `examples.utf.gz` や 2008 年のパブリックドメイン版 `examples_pd.gz`）、およびその派生（`marmooo/tanaka-corpus-plus`、`marmooo/graded-enja-corpus`、JMdict の例文つき版）も同じ文を含むので、例文の供給源にしない。EDRDG のページ自身が「多くの文は教科書に由来するようだ」と書いている。
- 使うなら次の条件で絞る：英日両方の文 ID が 330,000 より大きい、作成日がある、投稿者がいる、本文が EDRDG のファイルに無い。検証ではこの条件で 88,057 組（投稿者 2,613 人）が残り、うち TSL の語を含むのは 8,711 組だった。
- CC BY 2.0 FR は GPL に取り込めない。同梱するなら独立したディレクトリにし、行ごとに文 ID と投稿者名を残す（利用規約 6.2: 作者名を示す場合に限り再利用できる）。古い文に付いている投稿者名は引き取り手であって作者ではない。
- CC0 の文は英語 41,516 文あるが、日本語は 2 文しかなく、英日とも CC0 の対訳は 2 組だけ。英語だけの素材としては使える（投稿者 Cangarejo の 10,149 文は出所不明の長文なので除く）。
- 音声は別ライセンスで、英語音声の 98% が CC BY-NC-ND 3.0。使わない。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `eng_sentences_detailed.tsv.bz2` | 33.4 MB | 要取得・随時更新 | 英文: id, lang, text, username, 追加日, 更新日 |
| `jpn_sentences_detailed.tsv.bz2` | 4.3 MB | 要取得・随時更新 | 日本語文（同じ形式） |
| `eng-jpn_links.tsv.bz2` | 1.4 MB | 要取得・随時更新 | 英文 ID と日本語文 ID の対応 |
| `eng_sentences_CC0.tsv.bz2` | 1.2 MB | 要取得・随時更新 | CC0 の英文（投稿者名なし） |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/tatoeba/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only tatoeba --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `eng_sentences_detailed.tsv.bz2`: <https://downloads.tatoeba.org/exports/per_language/eng/eng_sentences_detailed.tsv.bz2>
- `jpn_sentences_detailed.tsv.bz2`: <https://downloads.tatoeba.org/exports/per_language/jpn/jpn_sentences_detailed.tsv.bz2>
- `eng-jpn_links.tsv.bz2`: <https://downloads.tatoeba.org/exports/per_language/eng/eng-jpn_links.tsv.bz2>
- `eng_sentences_CC0.tsv.bz2`: <https://downloads.tatoeba.org/exports/per_language/eng/eng_sentences_CC0.tsv.bz2>

</details>

