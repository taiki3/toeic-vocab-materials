# New Academic Word List (NAWL) 1.2

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Charles Browne, Brent Culligan, Joseph Phillips
- **入手元 / Homepage**: <https://www.newgeneralservicelist.com/new-academic-word-list>
- **ライセンス / License**: CC BY-SA 4.0 (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

学術英語 2.88 億語のコーパスから抽出した、NGSL に含まれない学術語 957 語。TOEIC との関係は薄いが、公式ファイルの中で唯一、品詞と日本語訳の入った表（要取得）がある。

## ライセンスの根拠（一次情報からの引用）

> New Academic Word List by Browne, C., Culligan, B., and Phillips, J. is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License. Permissions beyond the scope of this license may be available at www.charlie-browne.com

出典: <https://www.newgeneralservicelist.com/new-academic-word-list>（2026-12-24 確認）

## 帰属表示 / Attribution

New Academic Word List (NAWL) 1.2 by Charles Browne, Brent Culligan and Joseph Phillips, https://www.newgeneralservicelist.com/new-academic-word-list, licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Unmodified.

## 注意点

- `NAWL_1.2_with_en_definitions.csv`（見出し語, 英英定義, 品詞, 日本語訳）は TSL の 229 語・BSL の 513 語を含み、公式の和訳が得られる唯一のファイル。和訳は抜き取り 40 件中 37 件が正確だった。
- ただし英英定義の列には市販辞典とほぼ同文のもの（抜き取り 43 件中 5 件）が含まれるので、同梱せず「要取得」にしている。使うなら見出し語・品詞・日本語訳の列だけを取り出す。
- 同ファイルには不具合がある（distribution の定義が `#NAME?`、DESCENDENT の行が空、cheers / criteria / founds / headquarter が統計ファイルの見出し語と不一致、品詞の誤りが数件）。
- 統計ファイルは UTF-8（BOM つき）でアルファベット順。教材向け語形ファイルは cp1252・ヘッダなし。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `NAWL_1.2_stats.csv` | 25 KB | 同梱 | 見出し語, 順位, Band, SFI, U。957 行 |
| `NAWL_1.2_alphabetized_description.txt` | 10 KB | 同梱 | 説明とアルファベット順の一覧 |
| `NAWL_1.2_lemmatized_for_teaching.csv` | 23 KB | 同梱 | 見出し語と一般的な活用形。cp1252 |
| `NAWL_1.2_lemmatized_for_research.csv` | 25 KB | 同梱 | 見出し語とあり得るすべての活用形 |
| `NAWL_1.2_with_en_definitions.csv` | 70 KB | 要取得 | 見出し語, 英英定義, 品詞, 日本語訳（959 行）。英英定義の列は参照のみ |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/ngsl-nawl/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only ngsl-nawl --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `NAWL_1.2_stats.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/644e0cc3e22fd95fbef5d060/1682836675261/NAWL_1.2_stats.csv>
- `NAWL_1.2_alphabetized_description.txt`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/644e0e936f1c072f5a0503f8/1682837139514/NAWL_1.2_alphabetized_description.txt>
- `NAWL_1.2_lemmatized_for_teaching.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/643c7cda2718d441715f127a/1681685722921/NAWL_1.2_lemmatized_for_teaching.csv>
- `NAWL_1.2_lemmatized_for_research.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/643c7cf96a3ed81c74e87a01/1681685753444/NAWL_1.2_lemmatized_for_research.csv>
- `NAWL_1.2_with_en_definitions.csv`: <https://static1.squarespace.com/static/64336926d7c6bb38965fdf3b/t/643c7da6097db81d6db11e39/1681685926392/NAWL_1.2_with_en_definitions.csv>

</details>

