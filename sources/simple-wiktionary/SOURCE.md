# Simple English Wiktionary（kaikki.org 抽出データ）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Simple English Wiktionary の執筆者; 抽出: Tatu Ylonen (wiktextract / kaikki.org)
- **入手元 / Homepage**: <https://kaikki.org/dictionary/rawdata.html>
- **ライセンス / License**: CC BY-SA 4.0（GFDL とのデュアル） (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

やさしい英語で書かれた辞書（62,247 項目）。平易な英英定義と、学習者向けの短い例文 25,492 文を含む。NGSL 公式の英英定義ファイルが使えない代わりの、来歴の明確な英英定義の供給源になる。

## ライセンスの根拠（一次情報からの引用）

> The original texts of Wiktionary entries are dual-licensed to the public under both the Creative Commons Attribution-ShareAlike 4.0 International License (CC-BY-SA) and the GNU Free Documentation License (GFDL).

出典: <https://en.wiktionary.org/wiki/Wiktionary:Copyrights>（2026-12-24 確認）

## 帰属表示 / Attribution

Definitions and example sentences from Simple English Wiktionary (https://simple.wiktionary.org/) by Wiktionary contributors, extracted with Wiktextract (Tatu Ylonen; https://kaikki.org/dictionary/rawdata.html). Licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/); each item links to its entry page.

## 注意点

- 例文のうち出版物からの引用（quotation）は第三者の著作なので除く。種類が `example` のものだけを使い、年や著者名で始まるものも落とす。
- URL は随時更新される。取得した版の日付とハッシュを記録する。
- 英語版ウィクショナリー本体（`enwiktionary` の項を参照）は例文の7割が文学・報道からの引用で、長い。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `simple-extract.jsonl.gz` | 4.5 MB | 要取得・随時更新 | Simple English Wiktionary の抽出データ（JSONL） |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/simple-wiktionary/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only simple-wiktionary --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `simple-extract.jsonl.gz`: <https://kaikki.org/dictionary/downloads/simple/simple-extract.jsonl.gz>

</details>

