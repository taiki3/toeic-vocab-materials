# BNC/COCA word family lists（Paul Nation）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: I.S.P. Nation（Victoria University of Wellington）
- **入手元 / Homepage**: <https://www.wgtn.ac.nz/lals/resources/paul-nations-resources>
- **ライセンス / License**: CC BY-SA 4.0（配布ページの記載。ファイル内に表示なし） (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

英語の語族（word family）を頻度順に 1,000 語族ずつ 25 段階に分けたリスト（25,000 見出し語・派生形 約 5 万）。TSL の 98.6% がどこかの段階に入るので、難易度の主な物差しになる（invoice は 7k、itinerary は 8k、payroll は 6k）。

## ライセンスの根拠（一次情報からの引用）

> These resources may be used under the terms of the Creative Commons Attribution-ShareAlike 4.0 license or the GNU General Public License Version 2 or 3, as appropriate to the resource.

出典: <https://www.wgtn.ac.nz/lals/resources/paul-nations-resources>（2026-12-24 確認）

## 帰属表示 / Attribution

Nation, I.S.P. (2017). The BNC/COCA Level 6 word family lists (Version 1.0.0) [Data file]. Victoria University of Wellington, https://www.wgtn.ac.nz/lals/resources/paul-nations-resources. Used under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/).

## 注意点

- ライセンスの記載は配布ページの親ページにある1文だけで（「資源に応じて CC BY-SA 4.0 または GNU GPL v2 / v3」）、zip や PDF の中には何も書かれていない。記載のあるページの日付入りの控えを残しておく。確実を期すなら配布元に確認する。
- リスト 3–25 の並びは、Mark Davies 氏から提供された COCA / BNC の順位（COCA 自体は非公開の有償データ）を使って決められている。頻度の値は含まれない。
- **zip には実行ファイル（`Range32H.exe`）が入っている。** リポジトリに入れるなら `basewrd*.txt` だけを取り出す。
- 配布サイトは Cloudflare の保護があり、スクリプトからの取得は拒否されることが多い（ブラウザで取得する）。このため今回はハッシュ値を記録できていない。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `bnc_coca_25000.zip` | 587 KB | 要取得・手動 | v1.0.0: basewrd1–25.txt と 31–34（固有名詞・間投詞・複合語・略語）、Range32H.exe |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/nation-bnc-coca/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only nation-bnc-coca --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `bnc_coca_25000.zip`: <https://www.wgtn.ac.nz/lals/media/files/2012/october/bnc_coca_25000.zip>

</details>

