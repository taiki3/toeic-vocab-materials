# Concreteness ratings for 62,000 English multiword expressions

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Emiko J. Muraki, Summer Abdalla, Marc Brysbaert, Penny M. Pexman
- **入手元 / Homepage**: <https://osf.io/ksypa/>
- **ライセンス / License**: CC BY 4.0（OSF プロジェクトのライセンス設定） (`CC-BY-4.0`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

英語の複合表現（複合語・句動詞・慣用句など）約 6.2 万件の具体性評定。「評定者のうち何人がその表現を知らなかったか」（N_Unknown）の列があり、母語話者にもなじみの薄い表現を落とすフィルタとして使える。

## ライセンスの根拠（一次情報からの引用）

> CC-By Attribution 4.0 International

出典: <https://api.osf.io/v2/nodes/ksypa/?embed=license>（2026-12-24 確認）

## 帰属表示 / Attribution

Muraki, E. J., Abdalla, S., Brysbaert, M., & Pexman, P. M. (2023). Concreteness ratings for 62,000 English multiword expressions. Behavior Research Methods, 55, 2522-2531. https://doi.org/10.3758/s13428-022-01912-6. Data: https://osf.io/ksypa/, licensed under CC BY 4.0.

## 注意点

- ライセンスは OSF のプロジェクト設定で確認した。論文自体は CC ライセンスではなく、データのライセンスにも触れていない。
- 表現の一覧は「無料で入手できる辞書、学習用の表現リスト、n-gram の頻度表など」から集めたとあり、出典は特定されていない（一覧は文字列のみで、定義は含まない）。
- osf.io はスクリプトからの取得を拒否する（HTTP 403）ので、ブラウザで取得する。このため今回はハッシュ値を記録できていない。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `MultiwordExpression_Concreteness_Ratings.csv` | 2.9 MB | 要取得・手動 | Expression, Mean_C, SD_C, N_Rate, N_Unknown |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/mwe-concreteness/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only mwe-concreteness --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `MultiwordExpression_Concreteness_Ratings.csv`: <https://osf.io/download/he4dv/>

</details>

