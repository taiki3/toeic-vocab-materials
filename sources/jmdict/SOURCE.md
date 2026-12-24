# JMdict（英語語釈版）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Electronic Dictionary Research and Development Group (EDRDG); Jim Breen ほか
- **入手元 / Homepage**: <https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project>
- **ライセンス / License**: CC BY-SA 4.0（EDRDG ライセンス。追加条件あり） (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 中核 — 単語帳・例文づくりの土台として推奨。
- **取得日 / Retrieved**: 2026-12-24

日本語→英語の大規模辞書（約 22 万項目・英語語釈 44.7 万件）。英語語釈を逆引きすると英→日の訳語候補が得られ、TSL の見出し語の 94.1% に届く。来歴が最も明確な大規模ソースで、和訳づくりの背骨になる。

## ライセンスの根拠（一次情報からの引用）

> The dictionary files are made available under a Creative Commons Attribution-ShareAlike Licence (V4.0). […] For smartphone and tablet apps, acknowledgement must be made, e.g. on a separate screen accessed from a menu, such as one labelled "About", "Sources", etc. […] there must be a procedure for regular updating of the data from the most recent versions available. […] Users of material from the files must NOT claim copyright over that material.

出典: <https://www.edrdg.org/edrdg/licence.html>（2026-12-24 確認）

## 帰属表示 / Attribution

This project uses the JMdict/EDICT dictionary files. These files are the property of the Electronic Dictionary Research and Development Group, and are used in conformance with the Group's licence (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/). https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project — https://www.edrdg.org/edrdg/licence.html

## 注意点

- EDRDG の条件：アプリでは About / Sources などの画面で謝辞を表示する（起動画面だけでは不十分）、最新版へ定期的に更新する手順を用意する、ファイルの内容に著作権を主張しない。`tools/fetch_sources.py` が更新手順に当たる。
- 毎日再生成される URL なので同梱せず「要取得・随時更新」にしている。取得した版のハッシュは `--update-lock` で記録し直す。
- 逆引きした訳語は日本語として正しいが、そのままでは並び順が悪い（comply→承る、deadline→日 が先頭に来るなど）。優先度タグ（ichi1 / news1 / nfXX）と語義番号で順位づけし、人の手で学習者向けの語釈に整える必要がある。英語側の品詞はない。
- 例文つき版（`JMdict_e_examp.gz`）は使わない。Tatoeba / 田中コーパス由来の例文が埋め込まれており、別ライセンス（CC BY 2.0 FR）で、市販書由来の文が混じっている（`sources/tatoeba/SOURCE.md` 参照）。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `JMdict_e.gz` | 10.2 MB | 要取得・随時更新 | JMdict XML（英語語釈のみ、UTF-8） |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/jmdict/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only jmdict --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `JMdict_e.gz`: <https://www.edrdg.org/pub/Nihongo/JMdict_e.gz>

</details>

