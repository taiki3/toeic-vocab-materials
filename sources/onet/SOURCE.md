# O\*NET 31.1 Database（職務記述）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: U.S. Department of Labor, Employment and Training Administration (USDOL/ETA); National Center for O\*NET Development
- **入手元 / Homepage**: <https://www.onetcenter.org/database.html>
- **ライセンス / License**: CC BY 4.0 (`CC-BY-4.0`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

米国の職業データベースのうち、職務内容を1文で記述した 18,838 件と 1,016 職種の説明。「schedule appointments」「match order forms with invoices」のような職場の動詞＋目的語の実例が豊富で、調べた英文ソースの中で TOEIC 的な語の密度が最も高かった（5.3%）。

## ライセンスの根拠（一次情報からの引用）

> Except as noted below, the content of the O\*NET 31.1 Database is licensed under a Creative Commons Attribution 4.0 International License. You are free to copy or adapt the information from this database, as long as you: credit the O\*NET 31.1 Database and the U.S. Department of Labor, Employment and Training Administration as the original source, link to the license, and indicate where any changes were made to the original.

出典: <https://www.onetcenter.org/license_db.html>（2026-12-24 確認）

## 帰属表示 / Attribution

Includes information from the O\*NET 31.1 Database (https://www.onetcenter.org/database.html) by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA). Used under the CC BY 4.0 license (https://creativecommons.org/licenses/by/4.0/). O\*NET® is a trademark of USDOL/ETA. Unmodified.

## 注意点

- 改変して使う場合は、公式の定型文に沿って「[プロジェクト名] has modified all or some of this information. USDOL/ETA has not approved, endorsed, or tested these modifications.」を添える。
- O\*NET® は商標。形容詞として使い（「O\*NET data」）、複数形・所有格にしない。版番号を示す。
- 記述は命令形の断片（主語なし）で、事務・販売・物流・サービス以外の職種（建設、医療など）も多い。コロケーションの採集元や例文の素材として使い、職種で絞り込む。
- ライセンスの対象はダウンロード用のデータベースファイルで、サイト上の他のコンテンツは別。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `task_statements.csv` | 3.3 MB | 同梱 | O\*NET-SOC Code, Title, Task ID, Task, Task Type, Incumbents Responding, Date, Domain Source。18,838 行 |
| `occupation_data.csv` | 262 KB | 同梱 | 職種コード, 名称, 説明。1,016 行 |

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `task_statements.csv`: <https://www.onetcenter.org/dl_files/database/db_31_1_csv/task_statements.csv>
- `occupation_data.csv`: <https://www.onetcenter.org/dl_files/database/db_31_1_csv/occupation_data.csv>

</details>

