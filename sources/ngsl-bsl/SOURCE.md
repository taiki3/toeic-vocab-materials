# Business Service List (BSL) 1.2

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Charles Browne, Brent Culligan
- **入手元 / Homepage**: <https://www.newgeneralservicelist.com/business-service-list>
- **ライセンス / License**: CC BY-SA 4.0 (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

ビジネス文書 6,400 万語のコーパスから抽出した、NGSL に含まれないビジネス英語 1,744 語（頻度順位と3段階の帯つき）。TSL と 575 語が共通で、その共通部分は優先度の高い語として使える。

## ライセンスの根拠（一次情報からの引用）

> Business Service List by Browne, C. and Culligan, B., is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License. Permissions beyond the scope of this license may be available at www.charlie-browne.com

出典: <https://www.newgeneralservicelist.com/business-service-list>（2026-12-24 確認）

## 帰属表示 / Attribution

Business Service List (BSL) 1.2 by Charles Browne and Brent Culligan, https://www.newgeneralservicelist.com/business-service-list, licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Unmodified.

## 注意点

- 統計ファイルは見出し行に空の列が6つあり、迷い込んだセル（`581.3333333`）が1つある。使うのは先頭5列。
- 説明つき一覧の冒頭は 1.0 のままで（「approximately 1754 words」）、旧ドメイン .org を案内している。
- 研究向け語形ファイルは UTF-8、教材向けはコメント行なし。
- NGSL との重複はない。NAWL とは 513 語が共通。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `BSL_1.20_stats.csv` | 58 KB | 同梱 | 見出し語, BSL 順位, Band(1–3), SFI, U。1,744 行 |
| `BSL_1.20_alphabetized_description.txt` | 18 KB | 同梱 | 説明とアルファベット順の 1,744 語 |
| `BSL_1.20_lemmatized_for_teaching.csv` | 43 KB | 同梱 | 見出し語と一般的な活用形 |
| `BSL_1.20_lemmatized_for_research.csv` | 51 KB | 同梱 | 見出し語とあり得るすべての活用形。UTF-8 |

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `BSL_1.20_stats.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/644518e36de39033442a5aa9/1682249955219/BSL_1.20_stats.csv>
- `BSL_1.20_alphabetized_description.txt`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/6445196c96519e3f970be88a/1682250092935/BSL_1.20_alphabetized_description.txt>
- `BSL_1.20_lemmatized_for_teaching.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/644519804d4b020935b452f7/1682250112704/BSL_1.20_lemmatized_for_teaching.csv>
- `BSL_1.20_lemmatized_for_research.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/64451975c6ed9c0cbdedcdd3/1682250101796/BSL_1.20_lemmatized_for_research.csv>

</details>

