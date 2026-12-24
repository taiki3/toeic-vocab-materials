# wordfreq（英語の語頻度データ）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Robyn Speer
- **入手元 / Homepage**: <https://github.com/rspeer/wordfreq>
- **ライセンス / License**: CC BY-SA 4.0（データ）/ Apache-2.0（コード） (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 中核 — 単語帳・例文づくりの土台として推奨。
- **取得日 / Retrieved**: 2026-12-24

Wikipedia・字幕・ニュース・書籍・ウェブなど複数のコーパスを混合した英語の語頻度（32 万語形）。TSL の 1,250 語中 1,244 語を含み、TOEIC 特有語を一般的な頻度で順位づけするのにこれ1つで足りる。

## ライセンスの根拠（一次情報からの引用）

> `wordfreq` is freely redistributable under the Apache license (see `LICENSE.txt`), and it includes data files that may be redistributed under a Creative Commons Attribution-ShareAlike 4.0 license (&lt;https://creativecommons.org/licenses/by-sa/4.0/>).

出典: <https://raw.githubusercontent.com/rspeer/wordfreq/912caf64b657478d1dff1138efdc078947d54bb1/NOTICE.md>（2026-12-24 確認）

## 帰属表示 / Attribution

Word frequency data from wordfreq by Robyn Speer, https://github.com/rspeer/wordfreq (Robyn Speer, 2022, rspeer/wordfreq: v3.0, Zenodo, https://doi.org/10.5281/zenodo.7199437); data licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/), code Apache-2.0. Contains SUBTLEX data by Marc Brysbaert et al., OpenSubtitles (http://www.opensubtitles.org/) and Google Books Ngrams data; see NOTICE.md. Unmodified.

## 注意点

- **クレジットは必ず「Robyn Speer」の名で行う。** NOTICE.md は、別の名前でクレジットすることを重大なライセンス違反とし、その場合は利用・複製・再配布の許可がないと明記している。
- 作者は、帰属表示を落とした CSV への書き出しはライセンスに沿わないとしている。データは改変せずこの形のまま置き、ビルド時に読み込む。
- 形式は gzip した msgpack（`cBpack`）。ヘッダに続く 800 個のバケツのうち i 番目の語は頻度 10^(-i/100)（Zipf 値 = 9 − i/100）。Python なら `pip install wordfreq`（Apache-2.0）でそのまま読める。
- 見出し語化も品詞もない（活用形は別々の項目）。2021 年までのテキストのスナップショットで、今後は更新されない。
- SUBTLEX は作者が個別に許諾を得て含めているもの。SUBTLEX-US を単体で再配布することはできない。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `large_en.msgpack.gz` | 1.4 MB | 同梱 | 英語 321,180 語形の頻度（Zipf 1.0 以上） |
| `NOTICE.md` | 3 KB | 同梱 | 必須の帰属表示と元コーパスのクレジット |

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `large_en.msgpack.gz`: <https://raw.githubusercontent.com/rspeer/wordfreq/912caf64b657478d1dff1138efdc078947d54bb1/wordfreq/data/large_en.msgpack.gz>
- `NOTICE.md`: <https://raw.githubusercontent.com/rspeer/wordfreq/912caf64b657478d1dff1138efdc078947d54bb1/NOTICE.md>

</details>

