# 12dicts 6.0.2（Alan Beale）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: Alan Beale
- **入手元 / Homepage**: <http://wordlist.aspell.net/12dicts/>
- **ライセンス / License**: パブリックドメイン（編者による提供。謝辞を希望） (`LicenseRef-12dicts-PublicDomain`)
- **区分 / Tier**: A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。表示・通知を保てば GPLv3 の成果物に取り込める。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

12 種類の辞書の見出し語を突き合わせて作った、手で確認された語のリスト集。同梱の `2of12id.txt` は品詞つきの活用形表（4.0 万見出し語）で、NGSL 公式の語形ファイルにある不規則変化の抜け 14 件中 12 件を補える。

## ライセンスの根拠（一次情報からの引用）

> The 12dicts lists were compiled by Alan Beale. I explicitly release them to the public domain, but request acknowledgment of their use. (Actually, the dependency of the 2of12inf list and the 2+2+3 lists on AGID prevents their release into the public domain. However, I do not impose any additional requirements on their use beyond those imposed by AGID and its sources, as described in agid.txt.)

出典: <http://wordlist.aspell.net/12dicts-readme/>（2026-12-24 確認）

## 帰属表示 / Attribution

12dicts 6.0.2 word lists compiled by Alan Beale and released to the public domain (2of12inf and the 2+2+3 lists under the AGID terms of Kevin Atkinson); http://wordlist.aspell.net/12dicts/. Acknowledgment given at the author's request. Unmodified.

## 注意点

- 同梱しているのは SCOWL の保守者のリポジトリにある `alt12dicts/2of12id.txt` と README（README に「Alan Beale が明示的にパブリックドメインに置いた」とある）。
- 公式の zip（要取得）には次のリストも入っている。`2+2+3lem.txt`（見出し語と語族。AGID の条件）は使える。`2+2+3frq.txt` / `2+2+3cmn.txt` は市販の頻度データベース（COCA 由来）に基づく順序なので使わない。`2of5core.txt` は学習者用辞典5種の「重要語」の印を集計したもので、使わない。
- `6phrase.txt`（複合表現 22,227 件、うち句動詞 4,125 件）は、学習者用辞典6種の見出しにある句を集めたもの。検証では「6種の和集合であり特定の出版社の選択を再現しないので残るリスクは小さい」という評価と、「出版社の句見出しの再利用なので外すべき」という評価に分かれた。句動詞の候補の突き合わせに使う程度にとどめるのが無難。
- SourceForge の配布は、ブラウザ型の User-Agent には確認ページを返す（取得スクリプトは curl 型の User-Agent を送る）。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `2of12id.txt` | 1.1 MB | 同梱 | `語 品詞: 活用形`。47,082 行、パブリックドメイン |
| `README` | 9 KB | 同梱 | alt12dicts の説明とパブリックドメインの記載 |
| `12dicts-6.0.2.zip` | 1.9 MB | 要取得 | 公式アーカイブ（2+2+3lem.txt, 2of12inf.txt, agid.txt, ReadMe.html, 6phrase.txt ほか） |

「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/12dicts/` に取得できます（「手動」はブラウザで取得）。

```sh
python3 tools/fetch_sources.py --only 12dicts --include-on-demand
```

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `2of12id.txt`: <https://raw.githubusercontent.com/en-wl/wordlist/7e41e52afd0a6f28e5c93faa504d123da7635db3/alt12dicts/2of12id.txt>
- `README`: <https://raw.githubusercontent.com/en-wl/wordlist/7e41e52afd0a6f28e5c93faa504d123da7635db3/alt12dicts/README>
- `12dicts-6.0.2.zip`: <https://downloads.sourceforge.net/project/wordlist/12Dicts/6.0/12dicts-6.0.2.zip>

</details>

