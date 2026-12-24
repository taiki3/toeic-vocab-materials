# New General Service List (NGSL) 1.2

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Charles Browne, Brent Culligan, Joseph Phillips
- **入手元 / Homepage**: <https://www.newgeneralservicelist.com/new-general-service-list>
- **ライセンス / License**: CC BY-SA 4.0 (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 中核 — 単語帳・例文づくりの土台として推奨。
- **取得日 / Retrieved**: 2026-12-24

一般英語の基本 2,809 語（Cambridge English Corpus の 2.73 億語から頻度で選定、2023年4月版）。TSL の土台になる層で、公式ページによれば単独で TOEIC の語彙の 94% をカバーする。頻度順位つき。

## ライセンスの根拠（一次情報からの引用）

> New General Service List by Browne, C., Culligan, B., and Phillips, J. is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License. Permissions beyond the scope of this license may be available at http://www.charlie-browne.com

出典: <https://www.newgeneralservicelist.com/new-general-service-list>（2026-12-24 確認）

## 帰属表示 / Attribution

New General Service List (NGSL) 1.2 by Charles Browne, Brent Culligan and Joseph Phillips, https://www.newgeneralservicelist.com/new-general-service-list, licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Unmodified.

## 注意点

- 統計ファイルには Excel 由来の表記崩れがある（true / false / i が `TRUE` / `FALSE` / `I`）。
- 教材向け語形ファイルには不規則変化の抜けがある（won が win でなく will の下にある、life に lives がない、basis に bases がない、bear に bore / borne がない）。found・left・mine・rose・wound などは2つの見出し語に属する。`sources/12dicts/` や `sources/agid-varcon/` で補える。
- 研究向け語形ファイルは機械生成の実在しない形（readed, costed など）を含むので、文中の語の照合には使わない。
- `SUP_lemmatized.csv` は曜日・月・数詞など 52 語の補助リスト（頻度順位なし）。
- 英英定義ファイル（`NGSL_1.2_with_English_definitions.xlsx`）は同梱していない。検証で抜き取り 147 件中 13 件が市販の学習者用辞典とほぼ同文だったため、参照用の「要取得」としている。
- `NGSL_with_SFI_31K.xlsx`（配布名は「NGSL+with+SFI (31K).xlsx」）は 31,240 語まで拡張した頻度表（分散・累積カバー率つき）。ページ単位のライセンス表示が及ぶと読めるが、リンク文言は「for research purposes」で、ファイル自体に表示がない。派生値を公開する前に作者へ確認するのが安全。
- 旧ドメイン newgeneralservicelist.org は現在プロジェクトと無関係。必ず .com から取得する。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `NGSL_1.2_stats.csv` | 61 KB | 同梱 | 見出し語, SFI 順位, SFI, 100万語あたり調整頻度（U）。2,809 行 |
| `NGSL_1.2_alphabetized_description.txt` | 24 KB | 同梱 | コーパスの説明、1.01→1.2 の変更表、アルファベット順の 2,809 語 |
| `NGSL_1.2_lemmatized_for_teaching.csv` | 71 KB | 同梱 | 見出し語と一般的な活用形（教材向け） |
| `NGSL_1.2_lemmatized_for_research.csv` | 87 KB | 同梱 | 見出し語とあり得るすべての活用形（コーパス集計向け） |
| `SUP_lemmatized.csv` | 2 KB | 同梱 | 補助語 52 語（曜日・月・数詞）と活用形。UTF-8（BOM つき）、ヘッダなし |
| `NGSL_1.2_with_English_definitions.xlsx` | 118 KB | 要取得 | 平易な英語による定義（2,809 行）。一部に市販辞典由来の文言があるため参照のみ |
| `NGSL_with_SFI_31K.xlsx` | 3.4 MB | 要取得 | 31,240 語の頻度・分散・カバー率。ライセンスの及ぶ範囲が明示されていない |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/ngsl/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only ngsl --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `NGSL_1.2_stats.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/644e0be4ad7bae3d45b9e62a/1682836452194/NGSL_1.2_stats.csv>
- `NGSL_1.2_alphabetized_description.txt`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/644e0bd98eabfa3b566ca510/1682836441532/NGSL_1.2_alphabetized_description.txt>
- `NGSL_1.2_lemmatized_for_teaching.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/66e83ec996b2ac4b2637bff9/1726496458266/NGSL_1.2_lemmatized_for_teaching.csv>
- `NGSL_1.2_lemmatized_for_research.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/66e83ee8dc33447753c03f88/1726496489020/NGSL_1.2_lemmatized_for_research.csv>
- `SUP_lemmatized.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/645f54375ad0ae7a76ba160a/1683969079955/SUP_lemmatized.csv>
- `NGSL_1.2_with_English_definitions.xlsx`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/643bd9a24b4f5f6d71091053/1681643938911/NGSL_1.2_with_English_definitions.xlsx>
- `NGSL_with_SFI_31K.xlsx`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/643bd96d6b7b75042fe0f43b/1681643894991/NGSL%2Bwith%2BSFI+%2831K%29.xlsx>

</details>

