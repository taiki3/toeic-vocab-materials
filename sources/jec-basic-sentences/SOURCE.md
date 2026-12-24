# 日英中基本文データ（JEC Basic Sentence Data）v1-3

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: 京都大学 黒橋・河原研究室（日本語）; NICT マスタープロジェクト多言語翻訳研究室（英語・中国語）
- **入手元 / Homepage**: <https://nlp.ist.i.kyoto-u.ac.jp/index.php?%E6%97%A5%E8%8B%B1%E4%B8%AD%E5%9F%BA%E6%9C%AC%E6%96%87%E3%83%87%E3%83%BC%E3%82%BF>
- **ライセンス / License**: CC BY 3.0 Unported (`CC-BY-3.0`)
- **区分 / Tier**: C（同梱のみ）— 再配布・改変は可能だが GPL には取り込めない（CC BY 2.x/3.0、CC BY-SA 2.x/3.0、独自の利用条件など）。元のライセンスのまま独立したディレクトリとして置く。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

日本語の基本文 5,304 文と、その英訳・中国語訳。大学と研究機関が作成した、来歴の明確な日英対訳文。単純な文型の手本になる（TSL の語は 906 文・436 語に出てくる）。

## ライセンスの根拠（一次情報からの引用）

> 日本語基本文データの著作権は京都大学黒橋・河原研究室にあり、英語中国語基本文データの著作権はNICTマスタープロジェクト多言語翻訳研究室にある。両者は、Creative Commons Attribution 3.0 Unportedで利用可能である。

出典: <https://nlp.ist.i.kyoto-u.ac.jp/index.php?%E6%97%A5%E8%8B%B1%E4%B8%AD%E5%9F%BA%E6%9C%AC%E6%96%87%E3%83%87%E3%83%BC%E3%82%BF>（2026-12-24 確認）

## 帰属表示 / Attribution

JEC Basic Sentence Data (日英中基本文データ) v1-3. Japanese sentences © Kurohashi-Kawahara Laboratory, Kyoto University; English and Chinese translations © MASTAR Project Multilingual Translation Laboratory, NICT. Licensed under CC BY 3.0 Unported (https://creativecommons.org/licenses/by/3.0/). Source: https://nlp.ist.i.kyoto-u.ac.jp/index.php?日英中基本文データ. Unmodified.

## 注意点

- CC BY 3.0 は GPL には取り込めないので、このディレクトリのまま独立させておく（[docs/licensing.md](../../docs/licensing.md) 参照）。
- 文は「彼が…」で始まる枠組み的なものが多く、536 文は名詞句の代わりに X を置いたひな形。日本語は句点なし。
- 抜き取り 40 文はおおむね正確だが、英訳の誤りが 3 件あった。例文として見せるなら人の確認が要る。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `JEC_basic_sentence_v1-3.zip` | 416 KB | 同梱 | README.txt（ライセンス）と JEC_basic_sentence_v1-3.xls（id, 日本語, 英語, 中国語） |

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `JEC_basic_sentence_v1-3.zip`: <https://nlp.ist.i.kyoto-u.ac.jp/index.php?plugin=attach&refer=%E6%97%A5%E8%8B%B1%E4%B8%AD%E5%9F%BA%E6%9C%AC%E6%96%87%E3%83%87%E3%83%BC%E3%82%BF&openfile=JEC_basic_sentence_v1-3.zip>

</details>

