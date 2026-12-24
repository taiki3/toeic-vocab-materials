# CMU Pronouncing Dictionary（CMUdict）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Carnegie Mellon University
- **入手元 / Homepage**: <https://github.com/cmusphinx/cmudict>
- **ライセンス / License**: BSD 2条項型 (`BSD-2-Clause`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 中核 — 単語帳・例文づくりの土台として推奨。
- **取得日 / Retrieved**: 2026-12-24

北米英語の発音辞書（13.5 万行、ARPAbet 表記・強勢つき）。NGSL の 100%、TSL の 99.0%、BSL の 99.7% の見出し語と、その活用形の 9 割前後を収録。米国式発音（IPA）の主な供給源。

## ライセンスの根拠（一次情報からの引用）

> Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met: 1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer. The contents of this file are deemed to be source code.

出典: <https://raw.githubusercontent.com/cmusphinx/cmudict/74790861f652b15e4ac49015a90074ad62a27690/LICENSE>（2026-12-24 確認）

## 帰属表示 / Attribution

The CMU Pronouncing Dictionary, Copyright (C) 1993-2015 Carnegie Mellon University. All rights reserved. https://github.com/cmusphinx/cmudict (commit 7479086) — BSD-2-Clause-style licence (see LICENSE in this directory, reproduced with its disclaimer). Unmodified.

## 注意点

- 再配布するときは `LICENSE`（著作権表示・条件・免責）を必ず一緒に置く。
- ARPAbet を学習者向けの IPA に直すには対応表が要る（`cmudict.phones` が音素の一覧）。既製の変換 `open-dict-data/ipa-dict` の en_US は学習者向け辞書と記号が違い（すべての l が ɫ など）、CMU の表示も欠いているので、自前の対応表で変換するのがよい。
- 米国式のみ。英国式は `britfone` と英語版ウィクショナリー（`enwiktionary`）で補う。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `cmudict.dict` | 3.5 MB | 同梱 | 発音辞書本体。135,166 行、ASCII |
| `LICENSE` | 2 KB | 同梱 | ライセンス（辞書と一緒に配布する） |
| `README` | 1 KB | 同梱 | 由来と謝辞の依頼 |
| `cmudict.phones` | 382 B | 同梱 | 音素の一覧と分類 |
| `cmudict.symbols` | 281 B | 同梱 | 強勢つき記号の一覧 |

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `cmudict.dict`: <https://raw.githubusercontent.com/cmusphinx/cmudict/74790861f652b15e4ac49015a90074ad62a27690/cmudict.dict>
- `LICENSE`: <https://raw.githubusercontent.com/cmusphinx/cmudict/74790861f652b15e4ac49015a90074ad62a27690/LICENSE>
- `README`: <https://raw.githubusercontent.com/cmusphinx/cmudict/74790861f652b15e4ac49015a90074ad62a27690/README>
- `cmudict.phones`: <https://raw.githubusercontent.com/cmusphinx/cmudict/74790861f652b15e4ac49015a90074ad62a27690/cmudict.phones>
- `cmudict.symbols`: <https://raw.githubusercontent.com/cmusphinx/cmudict/74790861f652b15e4ac49015a90074ad62a27690/cmudict.symbols>

</details>

