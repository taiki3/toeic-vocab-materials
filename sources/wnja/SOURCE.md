# 日本語 WordNet 2.1（Japanese WordNet）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: NICT（情報通信研究機構）, Francis Bond, 栗林孝行
- **入手元 / Homepage**: <https://bond-lab.github.io/wnja/>
- **ライセンス / License**: 日本語 WordNet ライセンス（WordNet 型の寛容ライセンス） (`LicenseRef-Japanese-WordNet`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 中核 — 単語帳・例文づくりの土台として推奨。
- **取得日 / Retrieved**: 2026-12-24

Princeton WordNet 3.0 の概念（synset）に日本語の語・定義・例文を対応させた辞書。57,885 概念に日本語の語、67,064 の日本語定義、35,359 の例文。TSL の見出し語の 94.7% に候補がある。語義ごとに日本語が分かれているので、和訳の候補出しと語義の切り分けに使う。

## ライセンスの根拠（一次情報からの引用）

> Permission to use, copy, modify and distribute this software and database and its documentation for any purpose and without fee or royalty is hereby granted, provided that you agree to comply with the following copyright notice and statements, including the disclaimer, and that the same appear on ALL copies of the software, database and documentation, including modifications that you make for internal use or for distribution.

出典: <https://raw.githubusercontent.com/bond-lab/wnja/d2caab03eefb0c9ed54d5b090452f91bb5c8ed95/docs/license.txt>（2026-12-24 確認）

## 帰属表示 / Attribution

Japanese Wordnet (v2.1), Copyright 2009-2011 NICT, 2012-2015 Francis Bond, 2016-2017 Francis Bond and Takayuki Kuribayashi, 2018-2020 Francis Bond, 2021-2026 Francis Bond and Takayuki Kuribayashi; https://bond-lab.github.io/wnja/ (Japanese WordNet licence; text in LICENSES/LicenseRef-Japanese-WordNet.txt). English side: WordNet 3.0 Copyright 2006 by Princeton University. All rights reserved.

## 注意点

- 著作権表示と許諾文を、改変物を含むすべての複製に付けることが条件（`license.txt` を必ず一緒に配布する）。NICT の名称を宣伝に使うことは禁止。
- プロジェクトのページには「同じライセンスのもとに置く限り」という言い換えもあるので、派生した表もこのディレクトリのライセンスのまま独立させておくのが無難。
- 日本語の語は概念単位の類義語の集合で、順位づけがなくノイズもある（invoice に「書き出し」「勘定」…「愛想」など）。そのまま学習者に見せず、JMdict やウィクショナリーの候補を選別する材料として使う。日本語定義は英語定義の硬い直訳。
- 英語の見出し語＋品詞から概念を引くには Princeton WordNet 3.0（`WNdb-3.0.tar.gz`、WordNet ライセンス、要取得）が必要。
- v1.1 の対訳表（定義 135,692 組、例文 48,276 組）は「要取得」。例文の和訳は抜き取り 45 件中 9 件が誤訳だったので、参照用にとどめる。
- v2.1（2026-10）は LLM を使った点検で 2,277 語義を削除した版。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `wnja-2.1.tar.xz` | 4.4 MB | 同梱 | WN-LMF XML（展開後 約49 MB）と LICENSE, README, CONTRIBUTORS |
| `license.txt` | 2 KB | 同梱 | ライセンス全文（配布物に必ず同梱する） |
| `wnjpn-def.tab.gz` | 7.4 MB | 要取得 | v1.1: 英語定義と日本語定義の対訳 135,692 組 |
| `wnjpn-exe.tab.gz` | 2.0 MB | 要取得 | v1.1: 英語例文と日本語訳 48,276 組（誤訳が多いので参照のみ） |
| `wnjpn-ok.tab.gz` | 1.0 MB | 要取得 | v1.1: 概念 ID と日本語の語の対応表（WordNet 3.0 の ID で結合しやすい） |
| `WNdb-3.0.tar.gz` | 10.0 MB | 要取得 | Princeton WordNet 3.0 本体（WordNet ライセンス。各ファイルの先頭に許諾文がある） |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/wnja/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only wnja --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `wnja-2.1.tar.xz`: <https://github.com/bond-lab/wnja/releases/download/v2.1/wnja-2.1.tar.xz>
- `license.txt`: <https://raw.githubusercontent.com/bond-lab/wnja/d2caab03eefb0c9ed54d5b090452f91bb5c8ed95/docs/license.txt>
- `wnjpn-def.tab.gz`: <https://github.com/bond-lab/wnja/releases/download/v1.1/wnjpn-def.tab.gz>
- `wnjpn-exe.tab.gz`: <https://github.com/bond-lab/wnja/releases/download/v1.1/wnjpn-exe.tab.gz>
- `wnjpn-ok.tab.gz`: <https://github.com/bond-lab/wnja/releases/download/v1.1/wnjpn-ok.tab.gz>
- `WNdb-3.0.tar.gz`: <https://wordnetcode.princeton.edu/3.0/WNdb-3.0.tar.gz>

</details>

