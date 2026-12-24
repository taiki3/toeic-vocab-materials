# FlashCard-Data（TSL の4択クイズ用データ）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: TKomi
- **入手元 / Homepage**: <https://github.com/TKomi/FlashCard-Data>
- **ライセンス / License**: CC BY-SA 4.0（README の記載のみ） (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 参照のみ — 品質または来歴に留保があるため、そのまま製品に入れず、照合や着想に使う。
- **取得日 / Retrieved**: 2026-12-24

TSL 1,250 語を頻度順に 50 語ずつ 25 ファイルに分け、各語に和訳1つと誤答選択肢3つを付けた JSON。4択クイズの形の参考と、和訳の照合用。

## ライセンスの根拠（一次情報からの引用）

> NGSLPによる収録データのオリジナルデータはCC-BY-SA 4.0でライセンスされています。したがってCC-BY-SAライセンスに則り、本リポジトリのデータもまたCC-BY-SA 4.0ライセンスで公開しています。

出典: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/README.md>（2026-12-24 確認）

## 帰属表示 / Attribution

FlashCard-Data (TOEIC Service List quiz data) by TKomi, https://github.com/TKomi/FlashCard-Data (commit 9cb59d2), licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Based on the TOEIC Service List 1.2 by Charles Browne and Brent Culligan, https://www.newgeneralservicelist.com/toeic-service-list, CC BY-SA 4.0.

## 注意点

- 和訳と誤答選択肢は ChatGPT で生成したもの（README に記載）。全体の 5–10% は語義がずれるか曖昧で、明らかな誤りも数件ある（overhead→高い、poorly→貧しく、authorization→認証）。誤答選択肢が実は正解になっている例が少なくとも 12 件ある。
- 品詞はない。ライセンスは README の記載のみで、LICENSE ファイルはない。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `README.md` | 2 KB | 要取得 | ライセンスの記載がある唯一のファイル |
| `index.json` | 4 KB | 要取得 | 25 ファイルの索引 |
| `wordSet.schema.json` | 749 B | 要取得 | JSON スキーマ |
| `tsl/part1.json` | 8 KB | 要取得 | 順位 1–50 |
| `tsl/part2.json` | 8 KB | 要取得 | 順位 51–100 |
| `tsl/part3.json` | 8 KB | 要取得 | 順位 101–150 |
| `tsl/part4.json` | 9 KB | 要取得 | 順位 151–200 |
| `tsl/part5.json` | 9 KB | 要取得 | 順位 201–250 |
| `tsl/part6.json` | 9 KB | 要取得 | 順位 251–300 |
| `tsl/part7.json` | 8 KB | 要取得 | 順位 301–350 |
| `tsl/part8.json` | 9 KB | 要取得 | 順位 351–400 |
| `tsl/part9.json` | 9 KB | 要取得 | 順位 401–450 |
| `tsl/part10.json` | 9 KB | 要取得 | 順位 451–500 |
| `tsl/part11.json` | 8 KB | 要取得 | 順位 501–550 |
| `tsl/part12.json` | 8 KB | 要取得 | 順位 551–600 |
| `tsl/part13.json` | 9 KB | 要取得 | 順位 601–650 |
| `tsl/part14.json` | 8 KB | 要取得 | 順位 651–700 |
| `tsl/part15.json` | 8 KB | 要取得 | 順位 701–750 |
| `tsl/part16.json` | 9 KB | 要取得 | 順位 751–800 |
| `tsl/part17.json` | 8 KB | 要取得 | 順位 801–850 |
| `tsl/part18.json` | 8 KB | 要取得 | 順位 851–900 |
| `tsl/part19.json` | 8 KB | 要取得 | 順位 901–950 |
| `tsl/part20.json` | 8 KB | 要取得 | 順位 951–1000 |
| `tsl/part21.json` | 9 KB | 要取得 | 順位 1001–1050 |
| `tsl/part22.json` | 8 KB | 要取得 | 順位 1051–1100 |
| `tsl/part23.json` | 8 KB | 要取得 | 順位 1101–1150 |
| `tsl/part24.json` | 8 KB | 要取得 | 順位 1151–1200 |
| `tsl/part25.json` | 8 KB | 要取得 | 順位 1201–1250 |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/flashcard-data-tsl/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only flashcard-data-tsl --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `README.md`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/README.md>
- `index.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/index.json>
- `wordSet.schema.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/wordSet.schema.json>
- `tsl/part1.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part1.json>
- `tsl/part2.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part2.json>
- `tsl/part3.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part3.json>
- `tsl/part4.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part4.json>
- `tsl/part5.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part5.json>
- `tsl/part6.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part6.json>
- `tsl/part7.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part7.json>
- `tsl/part8.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part8.json>
- `tsl/part9.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part9.json>
- `tsl/part10.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part10.json>
- `tsl/part11.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part11.json>
- `tsl/part12.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part12.json>
- `tsl/part13.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part13.json>
- `tsl/part14.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part14.json>
- `tsl/part15.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part15.json>
- `tsl/part16.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part16.json>
- `tsl/part17.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part17.json>
- `tsl/part18.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part18.json>
- `tsl/part19.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part19.json>
- `tsl/part20.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part20.json>
- `tsl/part21.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part21.json>
- `tsl/part22.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part22.json>
- `tsl/part23.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part23.json>
- `tsl/part24.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part24.json>
- `tsl/part25.json`: <https://raw.githubusercontent.com/TKomi/FlashCard-Data/9cb59d2086843d7f365afe64796196ac12897e60/tsl/part25.json>

</details>

