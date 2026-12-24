# 日本語版ウィクショナリーの英語項目（kaikki.org 抽出データ）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: 日本語版ウィクショナリーの執筆者; 抽出: Tatu Ylonen (wiktextract / kaikki.org)
- **入手元 / Homepage**: <https://kaikki.org/jawiktionary/>
- **ライセンス / License**: CC BY-SA 4.0（GFDL とのデュアル。CC BY-SA 4.0 を選ぶ） (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 中核 — 単語帳・例文づくりの土台として推奨。
- **取得日 / Retrieved**: 2026-12-24

英単語を日本語で解説した項目（72,720 項目・58,236 語）を機械可読にしたもの。英語の品詞ごとに短い日本語の語釈が並ぶ、来歴の明確なソースでは唯一の形式。TSL の 80.1% に項目がある。英語の成句 981 項目・句動詞 418 項目の和訳も含む。

## ライセンスの根拠（一次情報からの引用）

> 日本語版ウィクショナリーの文書は、原則として、「クリエイティブ・コモンズ 表示-継承 4.0 国際 ライセンス」（CC BY-SA 4.0）と「GNU フリー文書利用許諾」（GFDL）に基づき使用許諾されています。

出典: <https://ja.wiktionary.org/wiki/Wiktionary:%E8%91%97%E4%BD%9C%E6%A8%A9>（2026-12-24 確認）

## 帰属表示 / Attribution

Japanese glosses from Japanese Wiktionary (https://ja.wiktionary.org/), © Wiktionary contributors, licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/); authors are listed in each entry's page history at https://ja.wiktionary.org/wiki/&lt;word>. Extracted with wiktextract (Tatu Ylonen) via https://kaikki.org/jawiktionary/.

## 注意点

- 全言語分で 67 MB、週1回ほど再生成されるので同梱せず「要取得・随時更新」。`lang_code` が `en` の行だけを使う。
- 語釈は自然で正確だが、活用形だけのスタブ項目が多く、抜けもある（feasible, reimburse, itinerary など）。FreeDict・JMdict・日本語 WordNet と重ねると TSL の 99.2% に届く。
- 来歴に疑義のある EJDict からの転記は見当たらなかった（長めの語釈 18,656 件のうち類似は 1.9%、いずれも定型文）。
- 表示するときは各語の項目ページへのリンクを添える。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `raw-wiktextract-data.jsonl.gz` | 63.6 MB | 要取得・随時更新 | 日本語版ウィクショナリー全言語の抽出データ（JSONL、展開後 約440 MB） |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/jawiktionary/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only jawiktionary --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `raw-wiktextract-data.jsonl.gz`: <https://kaikki.org/jawiktionary/raw-wiktextract-data.jsonl.gz>

</details>

