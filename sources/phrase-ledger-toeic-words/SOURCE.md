# 印帳 多益單字資料集（Stamp Ledger TOEIC Vocabulary Dataset）

<!-- このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。 -->

- **作者 / Authors**: 紫芙數位 Zifu Digital（syusuke520）
- **入手元 / Homepage**: <https://github.com/syusuke520/phrase-ledger-toeic-words>
- **ライセンス / License**: CC BY-SA 4.0 (`CC-BY-SA-4.0`)
- **区分 / Tier**: B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。
- **位置づけ / Role**: 補助 — 必要に応じて組み合わせる。
- **取得日 / Retrieved**: 2026-12-24

NGSL / TSL / BSL / NAWL を土台にした 6,730 語に、品詞と短い英文例（約 8,300 文、職場の場面が中心）を付けた表。語義は繁体字中国語。英文例と品詞を参照・再利用する用途に向く。

## ライセンスの根拠（一次情報からの引用）

> The word selection in these files is based on the NGSL, TSL, BSL and NAWL (all CC BY-SA 4.0 by Charles Browne, Brent Culligan and Joseph Phillips). Part of speech, Chinese meanings, example sentences and level grouping were added by this project. This adapted data is released under CC BY-SA 4.0.

出典: <https://raw.githubusercontent.com/syusuke520/phrase-ledger-toeic-words/62610562390bf44711dd75a6ec2adc48bee17ad9/ATTRIBUTION.txt>（2026-12-24 確認）

## 帰属表示 / Attribution

印帳 多益單字資料集 / Stamp Ledger TOEIC Vocabulary Dataset by 紫芙數位 Zifu Digital, https://github.com/syusuke520/phrase-ledger-toeic-words (commit 6261056), licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Word selection based on the NGSL 1.2, TSL 1.2, BSL 1.2 and NAWL 1.2 by Browne, Culligan & Phillips, https://www.newgeneralservicelist.com, CC BY-SA 4.0. Unmodified.

## 注意点

- スコア帯（450 / 600 / 730 / 860 / 900+）は作成者の判断による区分で、コーパスの統計ではない。リストの頻度順位ともゆるくしか対応しない。
- 1,219 語（18%）は4つの元リストのどれにも含まれない（900+ 帯の 305 語中 253 語がこれに当たり、abstruse・bellicose のようなTOEIC らしくない語が多い）。頻度順位は公式リストから取り、帯とリスト外の語は無視するのがよい。
- 英文例は短く（中央値 6 語）、抜き取り 34 文はすべて自然だった。作成方法の詳細は書かれていない（一部は機械生成とみられる）。
- 日本語は含まれない。CSV は UTF-8（BOM つき）。

## ファイル

同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。

| ファイル | サイズ | 収録 | 内容 |
|---|---:|---|---|
| `words.csv` | 936 KB | 同梱 | level, set, word, pos, zh, example, example_zh, example2, example2_zh。6,730 行 |
| `ATTRIBUTION.txt` | 2 KB | 同梱 | 出典とライセンスの表示（データと一緒に配布するよう求められている） |
| `LICENSE.txt` | 417 B | 同梱 | CC BY-SA 4.0 への案内 |
| `README.md` | 2 KB | 同梱 | 列の説明と推奨クレジット |

SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。

<details><summary>取得元 URL</summary>

- `words.csv`: <https://raw.githubusercontent.com/syusuke520/phrase-ledger-toeic-words/62610562390bf44711dd75a6ec2adc48bee17ad9/words.csv>
- `ATTRIBUTION.txt`: <https://raw.githubusercontent.com/syusuke520/phrase-ledger-toeic-words/62610562390bf44711dd75a6ec2adc48bee17ad9/ATTRIBUTION.txt>
- `LICENSE.txt`: <https://raw.githubusercontent.com/syusuke520/phrase-ledger-toeic-words/62610562390bf44711dd75a6ec2adc48bee17ad9/LICENSE.txt>
- `README.md`: <https://raw.githubusercontent.com/syusuke520/phrase-ledger-toeic-words/62610562390bf44711dd75a6ec2adc48bee17ad9/README.md>

</details>

