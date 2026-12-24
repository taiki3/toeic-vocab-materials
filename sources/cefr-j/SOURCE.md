# CEFR-J Wordlist Version 1.6

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: 投野由紀夫（東京外国語大学 投野研究室）
- **入手元 / Homepage**: <http://www.cefr-j.org/download.html>
- **ライセンス / License**: 独自の利用条件（引用を条件に研究・教育・商用とも無償。改変可） (`LicenseRef-CEFR-J`)
- **区分 / Tier**: C（同梱のみ）— 再配布・改変は可能だが GPL には取り込めない（CC BY 2.x/3.0、CC BY-SA 2.x/3.0、独自の利用条件など）。元のライセンスのまま独立したディレクトリとして置く。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

日本の英語教育向けに作られた CEFR レベルつき語彙表（見出し語×品詞 7,801 項目、A1〜B2）。TSL の 64.8% にレベルを与えられる。和訳はない。

## ライセンスの根拠（一次情報からの引用）

> なお、本語彙表の著作権は東京外国語大学投野研究室に帰属するが、適切な引用を行っていただければ研究教育および商用においても無償で利用できる。 […] 4)本語彙表を改変して別の語彙表を作ることはかまわないが、必ず本語彙表を適切に引用しなければならない。

出典: <http://www.cefr-j.org/download.html>（2026-12-24 確認）

## 帰属表示 / Attribution

The CEFR-J Wordlist Version 1.6. Compiled by Yukio Tono, Tokyo University of Foreign Studies. Retrieved from http://www.cefr-j.org/download.html on 24/12/2026. Copyright Tono Laboratory, TUFS; used under the list's own terms (free for research, educational and commercial use with citation).

## 注意点

- 標準的なオープンライセンスではない。商用利用と派生リストの作成は引用を条件に明示的に認められているが、**ファイルをそのまま再配布してよいとは書かれていない**ため、同梱せず「要取得」にしている。このリポジトリで公開するなら、指定の引用を付けた派生のレベル表（見出し語・品詞・レベル）を独立したディレクトリに置く形にする。
- GPL には取り込めない（独自条件のため）。
- 引用の形式は配布ページで指定されている（英語: 「The CEFR-J Wordlist Version 1.6. Compiled by Yukio Tono, Tokyo University of Foreign Studies. Retrieved from http://www.cefr-j.org/download.html on dd/mm/yyyy.」）。
- 英語版ページの条件2の訳は不正確。日本語の原文では、費用が発生するのは研究室に「監修など」を依頼する場合だけ。
- Open Language Profiles が v1.5 を CSV で再配布している（「CEFR-J プロジェクトの厚意により提供」）。使った版に合わせて引用の版番号を変える。
- invoice, shipment, tenant, vendor, payroll など TOEIC のビジネス語には未収録が多い。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `CEFRJ_wordlist_ver1.6.zip` | 1.0 MB | 要取得 | 公式の v1.6（XLSX、11 シート。README シートに利用条件） |
| `cefrj-vocabulary-profile-1.5.csv` | 228 KB | 要取得 | v1.5 の CSV 版（Open Language Profiles、7,799 行） |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/cefr-j/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only cefr-j --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `CEFRJ_wordlist_ver1.6.zip`: <http://www.cefr-j.org/data/CEFRJ_wordlist_ver1.6.zip>
- `cefrj-vocabulary-profile-1.5.csv`: <https://raw.githubusercontent.com/openlanguageprofiles/olp-en-cefrj/d4e45b75b38f27b30dfc5c44d8c571aec7e7092f/cefrj-vocabulary-profile-1.5.csv>

</details>

