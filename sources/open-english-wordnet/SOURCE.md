# Open English WordNet 2026

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: The Open English WordNet Team; Princeton University（WordNet 3.1）
- **入手元 / Homepage**: <https://en-word.net/>
- **ライセンス / License**: CC BY 4.0 ＋ WordNet ライセンス (`CC-BY-4.0 AND WordNet`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 中核 — 単語帳・例文づくりの土台として推奨。
- **取得日 / Retrieved**: 2026-12-24

Princeton WordNet 3.1 を引き継いで保守されている英語の語彙ネットワーク（13.6 万項目）。類義語・反意語・派生関係（語族）・定義・例文を含み、TSL の見出し語の 98.6% に項目がある（類義語あり 82.5%、派生関係あり 64.8%、反意語あり 17.4%）。関連語の注記づくりに使う。

## ライセンスの根拠（一次情報からの引用）

> This resource is derived from Princeton WordNet under the WordNet License and further developed under the Creative Commons Attribution 4.0 International License. You may share and adapt this resource providing attribution is given to both Princeton WordNet and the Open English Wordnet team.

出典: <https://raw.githubusercontent.com/globalwordnet/english-wordnet/31eff7383c1e4e23e795047ee6ffa5299cc21155/LICENSE.md>（2026-12-24 確認）

## 帰属表示 / Attribution

Open English Wordnet 2026, Copyright (c) 2019-present The Open English WordNet Team, licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), https://en-word.net/ — derived from Princeton WordNet 3.1, Copyright 2011 by Princeton University (WordNet License). Pronunciation values originate from English Wiktionary (CC BY-SA 4.0).

## 注意点

- Princeton WordNet と Open English WordNet の両方への帰属表示が必要。`LICENSE.md` と `WNDB_License.txt` を一緒に配布する。
- **発音（Pronunciation）の値は CC BY として再利用しない。** 英語版ウィクショナリー（当時 CC BY-SA 3.0）から取り込まれたもので、その部分は CC BY-SA 4.0 のウィクショナリー由来データとして扱うか、落とす。
- 語義が細かいので、類義語を学習者に見せるには語義の選別が要る。
- 日本語 WordNet と結合するのは Princeton WordNet 3.0 のほう（`wnja` の項の `WNdb-3.0.tar.gz`）。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `english-wordnet-2026.xml.gz` | 10.8 MB | 要取得 | 2026 年版（GWN-LMF XML） |
| `LICENSE.md` | 19 KB | 要取得 | ライセンスの記載と CC BY 4.0 の条文 |
| `WNDB_License.txt` | 2 KB | 要取得 | Princeton WordNet 3.1 の表示 |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/open-english-wordnet/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only open-english-wordnet --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `english-wordnet-2026.xml.gz`: <https://en-word.net/static/english-wordnet-2026.xml.gz>
- `LICENSE.md`: <https://raw.githubusercontent.com/globalwordnet/english-wordnet/31eff7383c1e4e23e795047ee6ffa5299cc21155/LICENSE.md>
- `WNDB_License.txt`: <https://raw.githubusercontent.com/globalwordnet/english-wordnet/31eff7383c1e4e23e795047ee6ffa5299cc21155/WNDB_License.txt>

</details>

