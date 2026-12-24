# Britfone 3.0.1（英国式発音辞書）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Jose Llarena
- **入手元 / Homepage**: <https://github.com/JoseLlarena/Britfone>
- **ライセンス / License**: MIT (`MIT`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

英国式（RP）発音の IPA 辞書（16,204 行）。手作業で整えられた公開の RP リストとしてはほぼ唯一のもの。NGSL の 99.7% を含むが、TSL は 80.6%、BSL は 83.7% にとどまる。

## ライセンスの根拠（一次情報からの引用）

> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction

出典: <https://raw.githubusercontent.com/JoseLlarena/Britfone/1062be14adc96c358f2087ac5449d72130c7a6f4/LICENSE.txt>（2026-12-24 確認）

## 帰属表示 / Attribution

Britfone 3.0.1, Copyright (c) 2017 Jose Llarena, MIT License, https://github.com/JoseLlarena/Britfone (commit 1062be1). Initial transcriptions derived from the CMU Pronouncing Dictionary, Copyright (C) 1993-2015 Carnegie Mellon University (BSD-style licence; see sources/cmudict/LICENSE). Unmodified.

## 注意点

- CMUdict を出発点に英国式へ直したもの。CMUdict の表示がリポジトリに無いので、使うときは CMUdict のライセンスも併せて示す。
- README によれば、英国式の確認にウィクショナリー・ウィキペディアのほか市販辞書（Collins, Oxford, Cambridge, Macmillan）を参照している。個々の発音は事実だが、来歴が完全に単純とは言えない。
- 誤りがある（VASE /vɑːs/、REFERRAL、DONATE と MAGAZINE の強勢が米国式）。TSL の語には未収録が多い（attendant, cashier, sweater など）。英語版ウィクショナリーの RP 表記を第一候補にし、これは第二候補として使う。
- 記号は厳密な IPA（ɹ, ɐ, ɛ）。学習者向け辞書の表記に合わせるなら変換が要る。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `britfone.main.3.0.1.csv` | 423 KB | 同梱 | `WORD, 音素列`。16,204 行、UTF-8 |
| `LICENSE.txt` | 1 KB | 同梱 | MIT ライセンス |
| `README.md` | 6 KB | 同梱 | 形式・記号・出典の説明 |

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `britfone.main.3.0.1.csv`: <https://raw.githubusercontent.com/JoseLlarena/Britfone/1062be14adc96c358f2087ac5449d72130c7a6f4/britfone.main.3.0.1.csv>
- `LICENSE.txt`: <https://raw.githubusercontent.com/JoseLlarena/Britfone/1062be14adc96c358f2087ac5449d72130c7a6f4/LICENSE.txt>
- `README.md`: <https://raw.githubusercontent.com/JoseLlarena/Britfone/1062be14adc96c358f2087ac5449d72130c7a6f4/README.md>

</details>

