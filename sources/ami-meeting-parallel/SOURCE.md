# AMI Meeting Parallel Corpus（会議の英日対訳）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Matīss Rikters, Ryokan Ri, Tong Li, Toshiaki Nakazawa（東京大学）; 英語原文は AMI Meeting Corpus
- **入手元 / Homepage**: <https://github.com/tsuruoka-lab/AMI-Meeting-Parallel-Corpus>
- **ライセンス / License**: CC BY 4.0 (`CC-BY-4.0`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 参照のみ — 品質または来歴に留保があるため、そのまま製品に入れず、照合や着想に使う。
- **取得日 / Retrieved**: 2026-12-24

製品企画会議の書き起こし（英語）に、職業翻訳者の日本語訳を付けた 24,000 組。来歴の明確な英日対訳のうち、職場の会議を扱う唯一のもの。会議で使う言い回しとその訳し方の参考になる。

## ライセンスの根拠（一次情報からの引用）

> Our dataset is released under the [Creative Commons Attribution-ShareAlike (CC BY 4.0) license](https://creativecommons.org/licenses/by/4.0/legalcode).

出典: <https://raw.githubusercontent.com/tsuruoka-lab/AMI-Meeting-Parallel-Corpus/3f72877bf50b8ca83df79eb8d729e2dd5d79bea5/README.md>（2026-12-24 確認）

## 帰属表示 / Attribution

AMI Meeting Parallel Corpus, © 2020 The University of Tokyo (Rikters, Ri, Li and Nakazawa, WMT 2020), https://github.com/tsuruoka-lab/AMI-Meeting-Parallel-Corpus (commit 3f72877), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). English transcripts from the AMI Meeting Corpus (https://groups.inf.ed.ac.uk/ami/corpus/), CC BY 4.0.

## 注意点

- README の文言は「Attribution-ShareAlike (CC BY 4.0)」と紛らわしいが、リンク先・`LICENSE.md`・論文・元の AMI コーパスのいずれも CC BY 4.0。
- 話し言葉そのままで、43.5% が3語以下、32% にフィラー（um など）を含む。8–25 語でフィラーなしの文は 4,443 組だけで、それも断片が多い。例文としてそのまま見せるのには向かない。
- 姉妹データの Business Scene Dialogue コーパスは非営利限定（CC BY-NC-SA）なので使えない。

## ファイル

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `train.json` | 5.4 MB | 要取得 | 20,000 組（30 会議） |
| `dev.json` | 534 KB | 要取得 | 2,000 組 |
| `test.json` | 541 KB | 要取得 | 2,000 組 |
| `LICENSE.md` | 18 KB | 要取得 | CC BY 4.0 の条文 |
| `README.md` | 3 KB | 要取得 | 説明と引用方法 |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/ami-meeting-parallel/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only ami-meeting-parallel --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `train.json`: <https://raw.githubusercontent.com/tsuruoka-lab/AMI-Meeting-Parallel-Corpus/3f72877bf50b8ca83df79eb8d729e2dd5d79bea5/train.json>
- `dev.json`: <https://raw.githubusercontent.com/tsuruoka-lab/AMI-Meeting-Parallel-Corpus/3f72877bf50b8ca83df79eb8d729e2dd5d79bea5/dev.json>
- `test.json`: <https://raw.githubusercontent.com/tsuruoka-lab/AMI-Meeting-Parallel-Corpus/3f72877bf50b8ca83df79eb8d729e2dd5d79bea5/test.json>
- `LICENSE.md`: <https://raw.githubusercontent.com/tsuruoka-lab/AMI-Meeting-Parallel-Corpus/3f72877bf50b8ca83df79eb8d729e2dd5d79bea5/LICENSE.md>
- `README.md`: <https://raw.githubusercontent.com/tsuruoka-lab/AMI-Meeting-Parallel-Corpus/3f72877bf50b8ca83df79eb8d729e2dd5d79bea5/README.md>

</details>

