# New General Service List – Spoken (NGSL-S) 1.2

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Charles Browne, Brent Culligan
- **入手元 / Homepage**: <https://www.newgeneralservicelist.com/ngsl-spoken>
- **ライセンス / License**: CC BY-SA 4.0 (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

話し言葉での頻度順に並べた 721 語（うち 697 語は NGSL の語、残りは数詞）。リスニング向けの例文に使う語を選ぶときの目安になる。

## ライセンスの根拠（一次情報からの引用）

> New General Service List-Spoken by Browne, C. and Culligan, B., is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License. Permissions beyond the scope of this license may be available at www.charlie-browne.com

出典: <https://www.newgeneralservicelist.com/ngsl-spoken>（2026-12-24 確認）

## 帰属表示 / Attribution

New General Service List – Spoken (NGSL-S) 1.2 by Charles Browne and Brent Culligan, https://www.newgeneralservicelist.com/ngsl-spoken, licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Unmodified.

## 注意点

- 統計ファイルは順位順に並んでおらず、true の行が `TRUE` に化けて値が `#N/A` になっている（使える順位は 720 語分）。
- 英英定義ファイル（`NGSL-Spoken_12_with_en_definitions.csv`）は収録対象から外した。67 のセルに辞書サイトからのコピー跡（改行なし空白）があり、抜き取り 29 件中 11 件が市販の学習者用辞典とほぼ同文だったため。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `NGSL-Spoken_1.2_stats.csv` | 17 KB | 同梱 | 見出し語, 順位, SFI, U。721 行 |
| `NGSL-Spoken_1.2_alphabetized_description.txt` | 5 KB | 同梱 | 説明とアルファベット順の一覧 |
| `NGSL-Spoken_1.2_lemmatized_for_teaching.csv` | 17 KB | 同梱 | 見出し語と一般的な活用形 |
| `NGSL-Spoken_1.2_lemmatized_for_research.csv` | 27 KB | 同梱 | 見出し語とあり得るすべての活用形。UTF-8（BOM つき） |

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `NGSL-Spoken_1.2_stats.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/6444ba6395e28d410bc21778/1682225763632/NGSL-Spoken_1.2_stats.csv>
- `NGSL-Spoken_1.2_alphabetized_description.txt`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/6444baca95e28d410bc22867/1682225866243/NGSL-Spoken_1.2_alphabetized_description.txt>
- `NGSL-Spoken_1.2_lemmatized_for_teaching.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/6444bad7a2f83c778ba8a618/1682225879783/NGSL-Spoken_1.2_lemmatized_for_teaching.csv>
- `NGSL-Spoken_1.2_lemmatized_for_research.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/6444c04fc34dc15e9e633290/1682227279237/NGSL-Spoken_1.2_lemmatized_for_research.csv>

</details>

