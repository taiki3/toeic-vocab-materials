# TOEIC Service List (TSL) 1.2

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Charles Browne, Brent Culligan
- **入手元 / Homepage**: <https://www.newgeneralservicelist.com/toeic-service-list>
- **ライセンス / License**: CC BY-SA 4.0 (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 中核 — 単語帳・例文づくりの土台として推奨。
- **取得日 / Retrieved**: 2026-12-24

TOEIC 対策教材 約150万語のコーパスから抽出した、NGSL に含まれない TOEIC 特有の 1,250 語。コーパス内の頻度順位つき。公式ページによれば NGSL の 2,809 語と合わせて TOEIC の語彙の 98.5% をカバーする。

## ライセンスの根拠（一次情報からの引用）

> TOEIC Service List by Browne, C. and Culligan, B., is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License. Permissions beyond the scope of this license may be available at www.charlie-browne.com

出典: <https://www.newgeneralservicelist.com/toeic-service-list>（2026-12-24 確認）

## 帰属表示 / Attribution

TOEIC Service List (TSL) 1.2 by Charles Browne and Brent Culligan, https://www.newgeneralservicelist.com/toeic-service-list, licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Unmodified.

## 注意点

- ライセンス表示は一覧ページに1か所あり、個々のファイルにはヘッダがない。出典を示すときは上の帰属表示を使う。
- 統計ファイルと語形ファイルは cp1252（Windows-1252）。café / entrée / résumé を含むので UTF-8 として読まない。説明つき一覧は UTF-8（BOM つき）。
- SFI / U の値が `#N/A` の語が5つある（correctly, birthday, textbook, semester, ma'am）。順位と SFI の大小が逆転している箇所が36ある。
- 見出し語の表記が統計ファイルと語形ファイルで一部異なる（outdated / outdate、unauthorized / unauthorize）。
- 品詞・和訳は含まれない。NGSL 1.2 と重複する見出し語はない。BSL とは 575 語、NAWL とは 229 語が共通。
- 英英定義ファイル（`TSL_1.2_definitions.xlsx`）は同梱していない。検証で定義文の一部（抜き取り 97 件中 6 件）が市販の学習者用辞典の文言とほぼ一致し、CC 表示では第三者の文章までは許諾できないため。参照用に「要取得」としている。
- 題名に含まれる TOEIC は ETS の登録商標。このリストは ETS の承認・推奨を受けたものではない。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `TSL_1.2_stats.csv` | 31 KB | 同梱 | 見出し語, TSL 順位, SFI, U（100万語あたり頻度）。1,250 行。cp1252 |
| `TSL_1.2_alphabetized_description.txt` | 20 KB | 同梱 | コーパスの説明（元にした教材の一覧）とアルファベット順の 1,250 語 |
| `TSL_1.2_lemmatized_for_teaching.csv` | 30 KB | 同梱 | 見出し語と一般的な活用形（教材向け）。先頭4行は ## コメント。cp1252 |
| `TSL_1.2_lemmatized_for_research.csv` | 36 KB | 同梱 | 見出し語とあり得るすべての活用形（コーパス集計向け。実在しない形も含む）。cp1252 |
| `TSL_1.2_definitions.xlsx` | 58 KB | 要取得 | 平易な英語による定義（1,246 行）。一部に市販辞典由来の文言があるため参照のみ |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/ngsl-tsl/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only ngsl-tsl --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `TSL_1.2_stats.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/643c876e097db81d6db2722c/1681688430425/TSL_1.2_stats.csv>
- `TSL_1.2_alphabetized_description.txt`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/644e131e4a9322006209c72a/1682838302275/TSL_1.2_alphabetized_description.txt>
- `TSL_1.2_lemmatized_for_teaching.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/644e1430d814f32799bcfd20/1682838576154/TSL_1.2_lemmatized_for_teaching.csv>
- `TSL_1.2_lemmatized_for_research.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/643c874e2718d44171605f3a/1681688398538/TSL_1.2_lemmatized_for_research.csv>
- `TSL_1.2_definitions.xlsx`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/643c878a5fbd2c563d62a136/1681688458300/TSL_1.2_definitions.xlsx>

</details>

