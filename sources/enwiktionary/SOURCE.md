# 英語版ウィクショナリー（kaikki.org 抽出データ）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: English Wiktionary の執筆者; 抽出: Tatu Ylonen (wiktextract / kaikki.org)
- **入手元 / Homepage**: <https://kaikki.org/dictionary/English/index.html>
- **ライセンス / License**: CC BY-SA 4.0（GFDL とのデュアル。CC BY-SA 4.0 を選ぶ） (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

英語版ウィクショナリーを機械可読にしたもの。慣用句 10,697 項目（定義つき）、句動詞 5,184 ページ、前置詞句 3,171 ページのほか、各語の IPA（米・英）、活用形、派生語、類義語、日本語訳（一部）を含む。熟語の目録と英国式発音の供給源。

## ライセンスの根拠（一次情報からの引用）

> This data is made available under the same licenses as Wiktionary - both CC-BY-SA and GFDL. See Wiktionary copyright page for more information.

出典: <https://kaikki.org/dictionary/>（2026-12-24 確認）

## 帰属表示 / Attribution

Contains material from English Wiktionary (https://en.wiktionary.org/), © Wiktionary contributors, licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/); extracted with Wiktextract (Tatu Ylonen, LREC 2022) via https://kaikki.org from the enwiktionary dump of 2026-10-01.

## 注意点

- 例文のうち出版物からの引用（慣用句の部分集合では 22,115 件中 16,552 件）は第三者の著作なので除く。
- 慣用句の部分集合ファイルは kaikki.org で「非推奨」とされ、URL が変わる可能性がある。全体のダンプは 3 GB を超える（`https://kaikki.org/dictionary/raw-wiktextract-data.jsonl.gz`）。
- 俗語・卑語・古い表現が多いので、頻度と分野で絞り込む必要がある。日本語訳が付くのは慣用句 772 項目だけで、質にばらつきがある。
- IPA の地域タグには誤りや抜けがある。リンクされている音声ファイルは1件ごとに別ライセンス。
- kaikki.org の後処理済みファイルは「他のソースのデータを統合」とあるので、厳密にはダンプ（raw）のほうが来歴が単純。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `kaikki.org-dictionary-English-tag-idiomatic.jsonl` | 39.1 MB | 要取得・随時更新 | 慣用句タグの付いた英語項目 10,697 件（JSONL） |
| `kaikki.org-dictionary-English-by-pos-prep_phrase.jsonl` | 7.5 MB | 要取得・随時更新 | 前置詞句の項目（JSONL） |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/enwiktionary/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only enwiktionary --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `kaikki.org-dictionary-English-tag-idiomatic.jsonl`: <https://kaikki.org/dictionary/English/tags/93/idiomatic/kaikki.org-dictionary-English-tag-idiomatic.jsonl>
- `kaikki.org-dictionary-English-by-pos-prep_phrase.jsonl`: <https://kaikki.org/dictionary/English/pos-prep_phrase/kaikki.org-dictionary-English-by-pos-prep_phrase.jsonl>

</details>

