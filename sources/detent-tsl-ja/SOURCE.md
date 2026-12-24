# Detent 単語データ（TSL 1.2 日本語版）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: wagyu17
- **入手元 / Homepage**: <https://github.com/wagyu17/detent>
- **ライセンス / License**: CC BY-SA 4.0 (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

TSL 1.2 の全 1,250 語に、品詞・短い和訳・複数の語義・英文例・その和訳を付けた表。検証した TSL＋和訳データの中で和訳の質が最も高かった（抜き取り 60 語すべて TOEIC の語義として適切）。

## ライセンスの根拠（一次情報からの引用）

> The word data in data/ and the records in process/ are licensed under the Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0): https://creativecommons.org/licenses/by-sa/4.0/legalcode

出典: <https://raw.githubusercontent.com/wagyu17/detent/d4c336d49a25cbd5dcc13d835675f49c340a7ded/LICENSE>（2026-12-24 確認）

## 帰属表示 / Attribution

Detent word data (TSL 1.2 Japanese edition) by wagyu17, https://github.com/wagyu17/detent (commit d4c336d), licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Adapted from the TOEIC Service List 1.2 by Charles Browne and Brent Culligan, https://www.newgeneralservicelist.com/toeic-service-list, CC BY-SA 4.0. Unmodified.

## 注意点

- 和訳と例文は LLM（Claude）で生成したもので、第三者による校閲は入っていない（作者の README に明記）。市販の単語帳・辞書の訳や例文は使っていないとされ、生成仕様（`GEN_SPEC.md`）と検証仕様（`VERIFY_SPEC.md`）が公開されている。
- 2026-11-21 公開の新しい単独作者のデータ。製品に入れる前に、他のソース（JMdict・ウィクショナリー・日本語 WordNet）と食い違う語を人の目で確認するのがよい。
- 見出し語が公式リストから2語だけ変えてある（pant→pants、housekeep→housekeeping）。並び順は公式の TSL 順位と同じ。
- 例文の和訳のうち 138 件は常体。同義語の組で短い和訳が同じになっているものが 24 件ある。
- NAWL 版（`nawl.csv`、945 語）は「要取得」。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `tsl.csv` | 241 KB | 同梱 | order, headword, pos, gloss_short, glosses, example_en, example_ja, note, free_in_app, also_in。1,250 行。UTF-8・CRLF |
| `LICENSE` | 438 B | 同梱 | CC BY-SA 4.0 の表示と元リストのクレジット |
| `README.md` | 4 KB | 同梱 | ライセンス、TSL からの変更点、AI 生成である旨、商標の注記 |
| `process/GEN_SPEC.md` | 4 KB | 同梱 | 生成仕様（来歴の記録） |
| `process/VERIFY_SPEC.md` | 2 KB | 同梱 | 検証仕様（来歴の記録） |
| `nawl.csv` | 188 KB | 要取得 | NAWL 1.2 版（945 語） |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/detent-tsl-ja/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only detent-tsl-ja --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `tsl.csv`: <https://raw.githubusercontent.com/wagyu17/detent/d4c336d49a25cbd5dcc13d835675f49c340a7ded/data/tsl.csv>
- `LICENSE`: <https://raw.githubusercontent.com/wagyu17/detent/d4c336d49a25cbd5dcc13d835675f49c340a7ded/LICENSE>
- `README.md`: <https://raw.githubusercontent.com/wagyu17/detent/d4c336d49a25cbd5dcc13d835675f49c340a7ded/README.md>
- `process/GEN_SPEC.md`: <https://raw.githubusercontent.com/wagyu17/detent/d4c336d49a25cbd5dcc13d835675f49c340a7ded/process/GEN_SPEC.md>
- `process/VERIFY_SPEC.md`: <https://raw.githubusercontent.com/wagyu17/detent/d4c336d49a25cbd5dcc13d835675f49c340a7ded/process/VERIFY_SPEC.md>
- `nawl.csv`: <https://raw.githubusercontent.com/wagyu17/detent/d4c336d49a25cbd5dcc13d835675f49c340a7ded/data/nawl.csv>

</details>

