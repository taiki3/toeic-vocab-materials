# NGSL 1.2 + TSL 1.2 全4,059語 網羅フラッシュカード

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: masahisa-yamamoto
- **入手元 / Homepage**: <https://github.com/masahisa-yamamoto/ngsl-tsl-flashcards>
- **ライセンス / License**: CC BY-SA 4.0（データ）/ MIT（スクリプト、未収録） (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

NGSL＋TSL の 4,059 語すべてを、リスト外の語を使わずに 840 文（各 15–38 語）へ詰めた英文と和訳。やろうとしている「重要語を少数の文で網羅する」方式の先行例で、検証でも網羅率 100% を再現できた。

## ライセンスの根拠（一次情報からの引用）

> The vocabulary lists, sentences, translations, grammar notes, and exported text files in `data/` and `output/` are licensed under the Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0).

出典: <https://raw.githubusercontent.com/masahisa-yamamoto/ngsl-tsl-flashcards/65690eb1022049fdc030fb55dabda1e71470f632/LICENSE>（2026-12-24 確認）

## 帰属表示 / Attribution

"NGSL 1.2 + TSL 1.2 全4,059語 網羅フラッシュカード" (840 sentences with Japanese translations) by masahisa-yamamoto, https://github.com/masahisa-yamamoto/ngsl-tsl-flashcards (commit 65690eb), licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Based on the New General Service List 1.2 (Browne, Culligan & Phillips) and the TOEIC Service List 1.2 (Browne & Culligan), https://www.newgeneralservicelist.com, CC BY-SA 4.0. Unmodified.

## 注意点

- 英文・和訳は LLM エージェントが生成したもの（リポジトリ内の「ネイティブ監査」メモも機械生成）。人による校閲の記録はない。公開は 2026-12-20、コミットは1件のみ。
- 抜き取り 66 文の評価は「問題なし 59・不自然 7・誤り 0」。ただし TOEIC らしい場面の文は約3分の1（workplace タグは 840 文中 152 文）で、政治・家庭などの話題も多い。
- この文をもとに自分の文を作ると、その成果物は CC BY-SA 4.0 の改変物になる（CC BY-SA 4.0 または GPLv3 で公開する必要がある）。完全に独自の例文セットにしたいなら、比較用のベンチマークとしてだけ使う。
- 既存の文との一致は検出されなかった（Tatoeba の英文 204 万件と完全一致 0 件）。DUO 3.0 は方式の説明として名前が出るだけ。
- 網羅判定と語形照合のスクリプト（`scripts/validator.py`, `scripts/lexicon.py`、MIT）は上流リポジトリにある。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `ngsl_tsl_flashcards.csv` | 1.0 MB | 同梱 | Rank, Level, DifficultyScore, ID, Chapter, Style, English, Japanese, Targets, Structure, GrammarPoints, Tags。840 行。UTF-8（BOM つき） |
| `coverage_report.json` | 432 KB | 同梱 | 4,059 の見出し語それぞれが出てくる文 ID の索引 |
| `LICENSE` | 2 KB | 同梱 | データ CC BY-SA 4.0 / スクリプト MIT の表示と NGSL・TSL のクレジット |
| `README.md` | 7 KB | 同梱 | 説明、ファイル構成、出典 |

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `ngsl_tsl_flashcards.csv`: <https://raw.githubusercontent.com/masahisa-yamamoto/ngsl-tsl-flashcards/65690eb1022049fdc030fb55dabda1e71470f632/output/ngsl_tsl_flashcards.csv>
- `coverage_report.json`: <https://raw.githubusercontent.com/masahisa-yamamoto/ngsl-tsl-flashcards/65690eb1022049fdc030fb55dabda1e71470f632/output/coverage_report.json>
- `LICENSE`: <https://raw.githubusercontent.com/masahisa-yamamoto/ngsl-tsl-flashcards/65690eb1022049fdc030fb55dabda1e71470f632/LICENSE>
- `README.md`: <https://raw.githubusercontent.com/masahisa-yamamoto/ngsl-tsl-flashcards/65690eb1022049fdc030fb55dabda1e71470f632/README.md>

</details>

