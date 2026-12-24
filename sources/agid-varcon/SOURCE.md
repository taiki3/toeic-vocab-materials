# AGID（活用形データベース）と VarCon（英米の綴り対応）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Kevin Atkinson; Benjamin Titze（VarCon の豪州データ）
- **入手元 / Homepage**: <http://wordlist.aspell.net/>
- **ライセンス / License**: 寛容な通知型ライセンス（MIT / HPND 相当） (`LicenseRef-Atkinson-wordlist`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

AGID は英語 10.4 万語の活用形の表（`word V|N|A: 過去 | 過去分詞 | -ing | -s`）、VarCon は米・英・加・豪の綴りの対応表（3.2 万行）。文中の語形を見出し語へ戻す処理（網羅率の計算）と、綴りの正規化に使う。

## ライセンスの根拠（一次情報からの引用）

> Permission to use, copy, modify, distribute and sell this database, the associated scripts, the output created from the scripts and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appears in all copies and that both that copyright notice and this permission notice appear in supporting documentation.

出典: <https://raw.githubusercontent.com/en-wl/wordlist/7e41e52afd0a6f28e5c93faa504d123da7635db3/agid/README>（2026-12-24 確認）

## 帰属表示 / Attribution

AGID 2016.01.19, Copyright 2000-2016 by Kevin Atkinson; VarCon 2020.12.07, Copyright 2000-2020 by Kevin Atkinson and Benjamin Titze (Ispell lists Copyright 1993 Geoff Kuenning); http://wordlist.aspell.net/. Includes material from WordNet 1.6, Copyright 1997 Princeton University, and the UK Advanced Cryptics Dictionary, Copyright (c) J Ross Beresford 1993-1999. Notices reproduced in the README files. Unmodified.

## 注意点

- 2つの README を必ず一緒に配布する。Atkinson・Titze・Kuenning（Ispell）・WordNet 1.6・UKACD の表示がそこに入っている。VarCon の Ispell 由来部分には「改変したら明示する」条件がある。
- AGID は機械生成なので、ありそうにない形（localed, womaned, gratefuller）も含む。不確かさの記号（? ~ &lt; !）を見て絞り込む。手で確認された `12dicts` の `2of12id.txt` を先に使い、AGID はリスト外の語の予備にするのがよい。
- NGSL の教材向け語形ファイルの抜け（win: won、life: lives、tear: torn など約 15 件）は AGID との照合で見つかった。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `agid/infl.txt` | 3.2 MB | 同梱 | 活用形の表。112,505 行、ASCII |
| `agid/README` | 15 KB | 同梱 | 形式・ライセンス・出典の表示 |
| `varcon/varcon.txt` | 826 KB | 同梱 | 綴りの対応表。32,523 行 |
| `varcon/README` | 22 KB | 同梱 | 形式・ライセンス（Atkinson, Titze, Kuenning の表示） |

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `agid/infl.txt`: <https://raw.githubusercontent.com/en-wl/wordlist/7e41e52afd0a6f28e5c93faa504d123da7635db3/agid/infl.txt>
- `agid/README`: <https://raw.githubusercontent.com/en-wl/wordlist/7e41e52afd0a6f28e5c93faa504d123da7635db3/agid/README>
- `varcon/varcon.txt`: <https://raw.githubusercontent.com/en-wl/wordlist/7e41e52afd0a6f28e5c93faa504d123da7635db3/varcon/varcon.txt>
- `varcon/README`: <https://raw.githubusercontent.com/en-wl/wordlist/7e41e52afd0a6f28e5c93faa504d123da7635db3/varcon/README>

</details>

