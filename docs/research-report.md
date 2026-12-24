# 調査レポート

英単語学習アプリ（TOEIC® L&R 対策向け）の素材として、GPL で公開するリポジトリに入れられるオープンな語彙資源を調べた結果です。
調査日は 2026-12-24。収録物の一覧と個別の注意点は [README](../README.md) と各 `sources/<id>/SOURCE.md`、
使えないものは [avoid-list.md](avoid-list.md)、ライセンスの考え方は [licensing.md](licensing.md) にあります。

## 1. 調査の進め方

1. **洗い出し。** 10 の観点（TOEIC 特化リスト、NGSL 系列、頻度・レベル、英和辞書、例文コーパス、熟語・コロケーション、発音・活用・音声、
   日本語圏の資源、データセット配布サイト、ライセンス・法務）で並行して候補を集めた（143 件）。
2. **独立検証。** 有望な候補を 9 つの束に分け、洗い出しとは別の担当が、配布元のライセンス文面を取り直し、
   来歴（誰が何から作ったか）を反証する立場で調べ、実データを抜き取って確認した（98 件を判定）。
3. **網羅性の点検。** 判定一覧を見て、抜けている種類の資源と、甘い判定を洗い直した。
4. **採否。** 判定が割れたものは厳しいほうを採った。公開文書に書く主要な指摘は、さらに一次情報で確認した。

ライセンスの根拠は、配布元のページ・`LICENSE` ファイル・データセットカード・ファイルのヘッダのいずれかからの引用に限った。
ブログの「自由に使える」という記述や、再配布者が付けたラベルは根拠にしていない。

## 2. 主な結論

- **土台は TSL 1.2（1,250 語）＋ NGSL 1.2（2,809 語）。** TOEIC のコーパスから作られ、明示のオープンライセンスを持つリストは TSL しかない。
- **和訳は辞書系ソースを重ねて作る。** JMdict・日本語版ウィクショナリー・FreeDict・日本語 WordNet で TSL の 99.2% に訳語候補が出る。
  すぐ使える TSL の和訳としては `detent-tsl-ja` が最良だった（AI 生成・未校閲）。
- **定番の EJDict-hand は来歴に問題があり、収録しなかった。**
- **例文は自作になる。** 最大の英日対訳集である田中コーパス／Tatoeba の古い部分には市販の単語帳の例文が含まれていた。
  TOEIC の場面に合うオープンな対訳コーパスは見つからなかった。
- **熟語は DANTE（CC BY 4.0）が最良の目録。** 和訳はほとんど自作になる。
- **ライセンス表示と中身が合っていない公開データが多い。** 今回確認しただけでも十数件あった（4 節、5 節、[avoid-list.md](avoid-list.md)）。

## 3. 単語リスト

### 3.1 TOEIC に特化したオープンなリストは TSL だけ

- ETS と IIBC は無料の公式単語リストを出していない。あるのは市販の公式単語集と、再利用の許諾がない研究報告の付録だけ。
- GitHub・Hugging Face・Kaggle にある「TOEIC 単語リスト」のうち、出所をたどれてライセンスも明確だったものは、すべて TSL / NGSL / BSL の派生だった。
  それ以外は、README に市販書（金のフレーズ、Hackers TOEIC Vocabulary、Barron's 600 Essential Words など）が出典と書かれているか、
  並び順や表記（「A be followed by B」のような書き方、Day 1 からの配列）が市販書と一致していた。
- 学術的には中條清美氏の TOEIC 語彙リスト（和訳・話題別）が良質だが、「Freely available」とあるだけで再配布・改変の許諾がない。
- TSL は、TOEIC 対策教材・模試 約 150 万語のコーパスから、NGSL に含まれない語を頻度で選んだもの。公開されているのは見出し語と統計だけで、
  元の教材の文章は含まれない。

### 3.2 NGSL 系列

| リスト | 語数 | 役割 | 収録 |
|---|---:|---|---|
| NGSL 1.2 | 2,809 | 一般英語の基本語。TSL の土台 | [`ngsl`](../sources/ngsl/SOURCE.md) |
| TSL 1.2 | 1,250 | TOEIC 特有語（NGSL と重複なし） | [`ngsl-tsl`](../sources/ngsl-tsl/SOURCE.md) |
| BSL 1.2 | 1,744 | ビジネス英語（TSL と 575 語が共通） | [`ngsl-bsl`](../sources/ngsl-bsl/SOURCE.md) |
| NAWL 1.2 | 957 | 学術語（TSL と 229 語、BSL と 513 語が共通） | [`ngsl-nawl`](../sources/ngsl-nawl/SOURCE.md) |
| NGSL-Spoken 1.2 | 721 | 話し言葉での頻度順 | [`ngsl-spoken`](../sources/ngsl-spoken/SOURCE.md) |
| NGSL-GR 1.0 | 5,050 | NGSL の順位を約 5,000 語まで延長 | [`ngsl-gr`](../sources/ngsl-gr/SOURCE.md) |

すべて配布元の各ページに CC BY-SA 4.0 の表示がある。サイト全体（29 ページ）を読んだ範囲で、非営利限定・改変禁止・要許諾といった文言はなく、
トップページは「including commercial use」と書いている。ほかに児童向け（NDL）、フィットネス、聖書、医療会話のリストがあるが、対象外とした。

### 3.3 公式ファイルの注意点

- **英英定義ファイルは使わない。** リスト本体（語・頻度・語形）は作者自身のデータだが、定義ファイルは合成物だった。
  抜き取りで市販の学習者用辞典（Merriam-Webster Learner's、Cambridge など）とほぼ同文だった割合は、NGSL-Spoken が 29 件中 11 件、
  NGSL が 147 件中 13 件、TSL が 97 件中 6 件、NAWL が 43 件中 5 件。NGSL-Spoken の定義ファイルには辞書サイトからのコピー跡も 67 か所ある。
  ページに CC の表示があっても、第三者の文章までは許諾できない。平易な英英定義が必要なら Simple English Wiktionary（[`simple-wiktionary`](../sources/simple-wiktionary/SOURCE.md)）を使う。
- **公式の和訳があるのは NAWL だけ。** `NAWL_1.2_with_en_definitions.csv` に品詞と日本語訳があり、TSL の 229 語・BSL の 513 語に使える（抜き取り 40 件中 37 件が正確）。
  同じファイルの英英定義の列は上の理由で使わない。
- **旧サイトにあった NGSL 全語の英和定義集は未確認。** NGSL Builder 用などの英和定義のスプレッドシートが旧公式サイトで配布されており、
  2023 年 3 月のアーカイブには「copyright-free … use as you like」（引用は求める）という公式の記述が残っている。
  ただし現行サイトからは消えており、Wayback Machine にある写しは今回の環境から取得できず、中身を確認できていない。
  作者（Charles Browne 氏）に条件と訳者を確認できれば、NGSL の公式和訳として使える可能性がある。
- **共著者のサイト Lingua Eruditio の語彙集は使えない。** NGSL 全語の和訳・品詞・IPA、TSL 全語の品詞・IPA が載っているが、ライセンスの表示がない。
  参照して品詞の照合に使う程度にとどめる。
- **旧ドメイン newgeneralservicelist.org は無関係の第三者が運営している。** 古い記事や README のリンクをたどらない。

## 4. 和訳

### 4.1 訳語候補のカバー率

TSL 1.2 の見出し語 1,250 語に対して訳語候補が出る割合（検証での実測）。

| ソース | カバー率 | 訳の性質 | 判定 |
|---|---:|---|---|
| 日本語版ウィクショナリー | 80.1% | 英語の品詞ごとの短い語釈。自然で正確だが抜けがある | 中核（[`jawiktionary`](../sources/jawiktionary/SOURCE.md)） |
| FreeDict eng-jpn（英語版ウィクショナリーの訳語表） | 75.8% | 「どの語義の訳か」の英語ラベルつき。正確だが疎 | 補助（[`freedict-eng-jpn`](../sources/freedict-eng-jpn/SOURCE.md)） |
| JMdict の逆引き | 94.1% | 正しい日本語だが並び順が悪い。優先度タグで順位づけが要る | 中核（[`jmdict`](../sources/jmdict/SOURCE.md)） |
| 日本語 WordNet 2.1 | 94.7% | 概念単位の類義語の集合。語義の切り分けに有用、ノイズあり | 中核（[`wnja`](../sources/wnja/SOURCE.md)） |
| **上の4つの合計** | **99.2%** | | |
| mGSL | 98.4% | 1語義の短い訳。出所が文書化されていない | 参照のみ（[`mgsl`](../sources/mgsl/SOURCE.md)） |
| EJDict-hand | 95.0% | 学習辞典型の詳しい語釈。来歴に問題 | 不採用 |

上の4つに mGSL を足すと 99.7%（残るのは résumé, repairperson, salespeople, by-law）。BSL の語でも同程度（98.8%）だった。

### 4.2 TSL の和訳データの質

TSL から 60 語（順位で 30 語おき＋ invoice, reimburse, itinerary など 20 語）を選び、各データの和訳を
「TOEIC での語義として適切／語義がずれる・長すぎる／誤り」で判定した結果。

| データ | 収録（60 語中／全 1,250 語中） | 適切 | ずれ | 誤り | 判定 |
|---|---|---:|---:|---:|---|
| Detent（`detent-tsl-ja`） | 60 ／ 1,250 | 60 | 0 | 0 | 同梱 |
| FlashCard-Data（TKomi） | 60 ／ 1,250 | 57 | 3 | 0 | 参照のみ |
| mGSL | 57 ／ 1,232 | 55 | 2 | 0 | 参照のみ |
| DiQt（旧 BooQs）の短い訳、2021 年版 | 60 ／ 1,243 | 52 | 8 | 0 | 不採用 |
| 中條リスト | 19 ／ 169 | 18 | 1 | 0 | 不採用（ライセンスなし） |
| EJDict-hand の本文そのまま | 57 ／ 1,187 | 36 | 21 | 0 | 不採用 |
| onfi/ngsl-with-ejdict | 60 ／ 1,015 | 38 | 20 | 2 | 不採用 |

例: turnover は Detent が「売上高 / 離職率」、EJDict は「転覆, 転倒」が先頭。reimburse は Detent が「経費を払い戻す」、DiQt と mGSL は「返済する」。
辞書の本文をそのままフラッシュカードの訳にすると、3分の1以上が書き直しになる。

Detent は公開から1か月の単独作者による AI 生成データなので、他のソースと食い違う語（文字の重なりで機械的に比べると 1,232 語中 71 語、
多くは表記の違い）を人が確認してから使うのがよい。

### 4.3 EJDict-hand を収録しなかった理由

- 現在のメンテナは CC0 を宣言している（`LICENSE` は 2016 年に MIT、2020 年に「No Copyright」、2023 年から CC0）。
- しかし EJDict 自身の README が、元データ `ejdic` について「もともと学校などに無償配布されていた英和辞典ファイルです。作者などは不明とされています」と書いている。
- `ejdic` を改訂した PrepTutorEJDIC のページ（2003 年、<http://www.tagoemura.com/ptejdiceng.html>）は、Jim Breen 氏の話として
  「the file was a transcription of a commercial dictionary, and hence was not supposed to be released」と伝え、
  著作権者はまだ特定されていないとしている（日本語版のページでは「既存の辞書を書き写したものが外部に流出してしまったものらしい」）。
- 1991 年付の元の README にはライセンスの記載がなく、「カーネギーメロン大学の友人からもらった」とあるだけ。
- 現行データから抜き取った 4,000 項目の 91.6% が 1991 年版とほぼ同文（類似度 0.95 以上）で、後年の校正で別物になったわけではない。
  記法（『』による重要語義、《+『with』+『名』》の文型、可算・不可算、〈人〉などの選択制限）は紙の学習英和辞典の体裁そのもの。
- 元になった辞書は特定できておらず、権利者から申し立てがあったという記録も見つからなかった。それでも、
  **宣言しているのが権利者だと確認できない**以上、公開リポジトリに入れる根拠としては弱い。1970〜80 年代の辞書なら著作権は存続している。
- EJDict の本文を取り込んだ派生データも同じ扱いになる（`onfi/ngsl-with-ejdict`、`kizemi/processedData_bsl_nawl_ngsl_tsl`、
  DiQt の「解説」列、2025 年 8 月より前の mGSL）。

### 4.4 和訳の組み立て方

1. 日本語版ウィクショナリーから、英語の品詞と最初の語釈を取る。
2. FreeDict の訳語を、英語の語義ラベルと一緒に足す。
3. JMdict を逆引きし、優先度タグ（ichi1 / news1 / nfXX）・語義番号・語釈内の位置で順位づけして埋める。
4. 日本語 WordNet の概念で語義を分け、外れ値を落とす。
5. 人が TOEIC での語義を選び、学習者向けの短い語釈に整える。行ごとに出典を記録する。
6. `detent-tsl-ja` と突き合わせて、食い違う語を見直す。

できあがった表は CC BY-SA 4.0 のデータとして公開し、EDRDG の謝辞、ウィクショナリーの項目ページへのリンク、NICT と Princeton の表示を付ける。

## 5. 例文

### 5.1 田中コーパスの系統には市販書の例文が入っている

英日対訳の例文集として最も広く使われている田中コーパス（約 15 万組）は、編者によりパブリックドメインと宣言された 2008 年版が今も配布されている。
しかし配布元の EDRDG 自身が「多くの文は教科書に由来するようだ。歌詞や一般書、聖書の一節もある」と書いている。

検証では、DUO 3.0 の例文として第三者の暗記カードに載っている 80 文を探したところ、**2008 年のパブリックドメイン版に 24 文**
（先頭 20 文のうち 16 文）が和訳つきで一字一句そのまま見つかった（例: `#ID=42267`）。暗記カードは書籍そのものではないので割合は目安だが、
含まれていること自体は確かである。編者の宣言で、元の出版社の権利が消えるわけではない。

同じ文は次のものにも入っている。

- EDRDG が配布する現行版（`examples.utf.gz`）と抜粋版（`examples_s.gz`）
- Tatoeba の古い英日対訳（文 ID が 330,000 以下。80 文中 25 文）
- JMdict の例文つき版（`JMdict_e_examp.gz`。80 文中 7 文）
- `marmooo/tanaka-corpus-plus`（CC BY 4.0 と表示）、`marmooo/graded-enja-corpus`（CC BY-SA 4.0 と表示）。どちらも中身は Tatoeba 経由の田中コーパスで、
  上流の CC BY 2.0 FR の表示がない

語の網羅率を最大にするように文を選ぶと、重要語を詰め込んだ単語帳の例文がまさに選ばれる。**この系統の文を自動選択の入力にしない。**
使い方の確認に手元で読む程度にとどめる。Tatoeba を使うなら [`tatoeba`](../sources/tatoeba/SOURCE.md) に書いた条件で新しい投稿だけに絞る。

### 5.2 文の素材として使えるもの

「TOEIC らしさ」の目安として、invoice, refund, schedule, shipment, warranty, attend, conference, deadline, inventory, supervisor
のいずれかで始まる語を含む文の割合を測った。

| ソース | 割合 | ライセンス | 使い方 |
|---|---:|---|---|
| O*NET の職務記述（[`onet`](../sources/onet/SOURCE.md)） | 5.3% | CC BY 4.0 | 動詞＋目的語のコロケーションの採集。主語のない断片 |
| Communication at Work の 8.1・8.2 節（[`communication-at-work`](../sources/communication-at-work/SOURCE.md)） | 約 9% | CC BY 4.0 | 依頼・苦情・返信の文面の手本。本全体は 1.1% |
| OpenStax Introduction to Business 第1版 | 1.8% | CC BY 4.0 | ビジネス用語の定義 577 件と解説文。第1版の枝に限る |
| plainlanguage.gov の文例（[`plainlanguage-gov`](../sources/plainlanguage-gov/SOURCE.md)） | 1.4% | CC0 | 硬い語と平易な語の言い換え 237 組 |
| In the Workplace（Bow Valley College） | 1.3% | CC BY-SA 4.0 | メール・規程・苦情対応の対話。語彙表は辞書由来なので使わない |
| AMI Meeting Parallel Corpus（[`ami-meeting-parallel`](../sources/ami-meeting-parallel/SOURCE.md)） | — | CC BY 4.0 | 会議の言い回しと訳し方。話し言葉そのまま |
| Taskmaster-1 / 2、MultiWOZ | 0.1–0.5% | CC BY 4.0 / MIT | 予約・注文・手配の対話の型（Part 2・3 の手本）。雑音が多い |
| Simple English Wiktionary の例文（[`simple-wiktionary`](../sources/simple-wiktionary/SOURCE.md)） | 0.3% | CC BY-SA 4.0 | 学習者向けの短い例文 25,492 文 |
| 日英中基本文データ（[`jec-basic-sentences`](../sources/jec-basic-sentences/SOURCE.md)） | — | CC BY 3.0 | 単純な文型の対訳 5,304 文 |

どれも「そのまま並べれば TOEIC の例文集になる」ものではない。型や語の組み合わせを採って、文は新しく書く。

### 5.3 先行例

[`ngsl-tsl-flashcards`](../sources/ngsl-tsl-flashcards/SOURCE.md) は、NGSL＋TSL の 4,059 語を 840 文で網羅した公開データで、
検証で公式の語形ファイルを使って数え直しても、NGSL 2,809 語・TSL 1,250 語がすべて含まれ、リスト外の語はなかった。
抜き取り 66 文は「問題なし 59・不自然 7・誤り 0」。ただし AI 生成で人の校閲はなく、TOEIC らしい場面は約3分の1にとどまる。
比較対象や出発点として使える。これを改変して使うと成果物は CC BY-SA 4.0 の改変物になる点に注意。

### 5.4 自作するときの材料

- **目標語の目録**: TSL（必要なら BSL との共通 575 語を優先）、NGSL の上位、熟語は 6 節。
- **網羅の判定**: 各リストの「教材向け」語形ファイルで文中の語形を見出し語に戻す。不規則変化の抜け（won, lives, bases, bore など約 15 件）は
  [`12dicts`](../sources/12dicts/SOURCE.md) の `2of12id.txt` で補い、リスト外の語は [`agid-varcon`](../sources/agid-varcon/SOURCE.md) で処理する。
  「研究向け」語形ファイルは実在しない形を含むので照合に使わない。found・left・rose などは2つの見出し語に属するので、文脈で決める。
- **目標語以外の語をやさしく保つ**: NGSL と [`ngsl-gr`](../sources/ngsl-gr/SOURCE.md) の範囲に収める。
- **語の組み合わせの自然さ**: DANTE のコロケーション、O*NET の職務記述、Google Books Ngram の頻度。
- **やってはいけないこと**: 市販の単語帳の例文や収録語の割り当てを写す、プロンプトに入れる。方式そのもの（重要語を少数の文に詰める）は
  アイデアであり保護されないが、表現と編集は保護される（[licensing.md](licensing.md) 11 節）。

## 6. 熟語・句動詞・コロケーション

1. **目録と英語の語義**: [`dante`](../sources/dante/SOURCE.md)（CC BY 4.0）。句動詞 約 2,900、成句 約 1.3 万、コロケーションの一覧、
   分野ラベル（fin, bus-adm, comm, empl）。用例（`<EX>`）は第三者の文章なので必ず除く。
   照合用に WordNet の複合語動詞 2,829 件、英語版ウィクショナリーの慣用句 10,697 項目・句動詞 5,184 ページ。
2. **順位づけ**: TOEIC に特化した熟語の頻度データはない。Google Books Ngram の出現数（活用形を合算）と、字幕コーパスの統計
   （[`opensubs-collocations`](../sources/opensubs-collocations/SOURCE.md)、上位のみ）で順位をつけ、DANTE の分野ラベルで底上げする。
3. **なじみの薄い表現を落とす**: [`mwe-concreteness`](../sources/mwe-concreteness/SOURCE.md) の「知らなかった評定者の数」。
4. **和訳**: 日本語版ウィクショナリー（成句 981 項目・句動詞 418 項目。正確だが少ない）と日本語 WordNet（複合語動詞 2,829 件中 1,909 件に日本語。要編集）。

字幕で頻度の高い「動詞＋不変化詞」上位 1,000 組のうち、辞書類に載っていたのは 605 組、そのうち日本語の候補があったのは 408 組だった。
in charge of、as a result、deal with、come up with のような基本的な句にも候補がないものがある。
**句動詞の約3分の1と、前置詞句・定型句・コロケーションの大半は和訳を自作する**ことになる。

慣用句（イディオム）はコーパスでの頻度が低い。COCA（5.2 億語）で 100 万語あたり 1 回を超える慣用句は 1,506 件中 16 件という調査がある
（Rafatbakhsh & Ahmadi 2019）。句動詞とコロケーションを優先するのが合理的。

PHaVE List・PHRASE List（Schmitt ら）は内容が最適だがライセンスがなく、使えない。

## 7. 頻度と難易度

- **一般頻度**は [`wordfreq`](../sources/wordfreq/SOURCE.md) だけで足りる（TSL 1,250 語中 1,244 語）。字幕・書籍・ニュース・ウェブを混合しており、
  FrequencyWords（字幕）、Google Books Ngram の上位語リスト、Sharoff の頻度表などは重複になる。
- **品詞別の頻度**が要るなら [`leech-bnc-frequency`](../sources/leech-bnc-frequency/SOURCE.md)（BNC、足切りなし版は TSL の 99.1%）。
- **難易度**は [`nation-bnc-coca`](../sources/nation-bnc-coca/SOURCE.md) の 1,000 語族ごとの段階を主な物差しにする
  （TSL の語は 1〜5 段階に 131 / 205 / 226 / 270 / 145 語、6〜21 段階に 154 語、複合語リストに 101 語）。
  CEFR のラベルは [`cefr-j`](../sources/cefr-j/SOURCE.md)（TSL の 64.8%）と [`octanove-c1c2`](../sources/octanove-c1c2/SOURCE.md)（合わせて 69.8%）、
  残りは [`word-complexity-lexicon`](../sources/word-complexity-lexicon/SOURCE.md)（77.4%）で補う。
- TOEIC での重要度そのものは TSL の順位が唯一の根拠になる。
- 使えないもの: SUBTLEX-US の単体配布、ANC の頻度ファイル、COCA、Kelly、EVP に由来する CEFR ラベル（CEFR-Annotated WordNet など）、
  CEFR-J を丸ごと取り込んで MIT と表示している `Words-CEFR-Dataset`。

## 8. 発音・活用・関連語・音声

- **米国式発音**: [`cmudict`](../sources/cmudict/SOURCE.md)。NGSL の 100%、TSL の 99.0%、BSL の 99.7%。ARPAbet から IPA への変換表は自作する。
- **英国式発音**: 英語版ウィクショナリーの RP 表記を第一候補、[`britfone`](../sources/britfone/SOURCE.md) を第二候補。残りは eSpeak NG（GPL-3.0-or-later）で生成して
  機械出力と明示するか、空欄にする。WikiPron は強勢記号が落ちており、ipa-dict の英国版は eSpeak の出力なので使わない。
- **活用形の照合**: 20 個の活用形（went, children, bought, written, analyses など）で試すと、NGSL / TSL / BSL の教材向け語形ファイルで 19 個が
  正しい見出し語に戻った。抜けは `12dicts` と `agid-varcon` で補う。英米の綴りの違いは VarCon で正規化する。
- **類義語・反意語・語族**: [`open-english-wordnet`](../sources/open-english-wordnet/SOURCE.md)。発音の値だけはウィクショナリー由来なので CC BY として扱わない。
- **音声**: 最も安全なのは音声ファイルを配らず、端末の読み上げ機能（Web Speech API、Android の TextToSpeech、iOS の AVSpeechSynthesizer）を使うこと。
  ファイルを同梱するなら、学習データの連鎖がすべてパブリックドメインである Piper の音声
  （`en_US-ljspeech-high`、`en_US-norman-medium`、`en_US-kristin-medium`、`en_GB-cori-high`）で合成し、合成音声であることを明示する。
  カナダ・オーストラリアの発音で条件のきれいな音声は見つからなかった。Kokoro-82M は重みが Apache-2.0 だが、学習データが非公開で、
  他社の合成音声を含むとされるため、同梱する音声の生成には勧めない。Wikimedia Commons の録音はファイルごとにライセンスが違う。
  Tatoeba の音声は大半が非営利・改変禁止。

## 9. AI 生成データについて

同梱したコミュニティ派生データ（`detent-tsl-ja`、`ngsl-tsl-flashcards`、`phrase-ledger-toeic-words`）と、参照用にした `flashcard-data-tsl`・`oanc-37k`・`mgsl` は、
和訳や例文が LLM の出力であるか、作り方が文書化されていない。ライセンスの表示は作者自身によるもので有効だが、次の点は残る。

- 作者以外の校閲を経ていない。誤りは抜き取りで見つかる程度には少ないが、ゼロではない。
- 生成された文章に、モデルが覚えた辞書や単語帳の文言が混じっていないことは、誰も証明していない
  （`ngsl-tsl-flashcards` は Tatoeba の英文 204 万件との完全一致が 0 件だった）。
- AI 生成物の著作権上の扱いは定まっておらず、付されたライセンスがどこまで効力を持つかもはっきりしない（[licensing.md](licensing.md) 10 節）。

製品に表示する和訳は辞書系のソースから組み立てて出典を行ごとに記録し、AI 生成データは照合・下書き・比較に使う、という分担が無難である。

## 10. 収録しなかったが参考になるもの

| 資源 | ライセンス | 収録しなかった理由 |
|---|---|---|
| Google Books Ngram v3 と、その縮小版 `marmooo/google-ngram-small-en` | CC BY 3.0 | ファイル数が多い（縮小版で 159 個・322 MB）。熟語の頻度づけに使うときに取得する。2013 年の Syntactic N-grams は非営利限定で別物 |
| Princeton WordNet 3.1、GCIDE（GPL-3.0-or-later） | WordNet / GPL | Open English WordNet で足りる。GCIDE は 1913 年の Webster が元で語釈が古い |
| PropBank frames 3.4 | CC BY-SA 4.0 | 動詞＋不変化詞の述語の照合用。用例は新聞コーパス由来なので除く必要がある |
| Sharoff の頻度表、`hermitdave/FrequencyWords`、`orgtre/google-books-ngram-frequency`、Zenodo の語レベル調査データ | CC BY-SA 4.0 / CC BY 3.0 / CC BY 4.0 | wordfreq と重複するか、TSL のカバー率が低い（31〜55%） |
| ESDB（旧 SCOWL）、NIH SPECIALIST Lexicon | 寛容 / 独自条件 | AGID と 12dicts で足りる。SPECIALIST は医学語が大半 |
| OpenStax Introduction to Business 第1版（2018） | CC BY 4.0 | モジュール 153 個の取得が必要。用語集 577 件は有用。現行版と他の OpenStax のビジネス書は 2026 年春に非営利限定へ移行した |
| In the Workplace（Bow Valley College） | CC BY-SA 4.0 | 本文は使えるが、語彙表が市販辞典の定義を写しており、政府文書の許諾転載や写真も含むため、丸ごとは入れられない |
| Taskmaster-1 / 2、MultiWOZ | CC BY 4.0 / MIT | 1 ファイル 5〜66 MB。対話の型の参考 |
| ALT 対訳コーパス（NICT）、FLORES-200 | CC BY 4.0（訳）/ CC BY-SA 4.0 | ニュース・百科事典の長文で TOEIC の場面から遠い。英語側は Wikinews 等の別ライセンスの文章 |
| Wikidata の語彙素 | CC0 | 英語の品詞と語形だけ。日本語の語義はほぼない |
| Moby Thesaurus II | パブリックドメイン | 語義の区別も品詞もない羅列で、学習者に見せるには向かない |
| Lingua Libre / Wikimedia Commons の発音録音 | ファイルごと（CC0 / CC BY-SA 4.0 など） | 1件ずつライセンスと話者の表示が要る。収録語にむらがある |
| COREWO4500（神戸大学 石川研究室） | 「CC BY」（版の記載なし） | 大学入試の語彙で TOEIC との重なりが小さい。和訳は機械翻訳。GSL・NGSL 順位・CEFR の列は第三者のデータ |
| `pikaijeaw/vocab` の統合表、`denicahyawirdani/learn-toeic-konten` | CC BY-SA 4.0 と表示 | 前者はタイ語・品詞の列が別条件の辞書（LEXiTRON）と機械翻訳。後者は辞書パックに Tatoeba の文が出典表示なしで約 6,100 文入っている。作り方の参考にはなる |

## 11. 追加の手がかり（未検証）

網羅性の点検で挙がった候補。ライセンスの文面は1回確認しただけで、中身の検証はしていない。

| 資源 | ライセンス（確認した記載） | 用途 |
|---|---|---|
| In the Loop: A Reference Guide to American English Idioms（米国務省、2010） | 米国政府の著作物としてパブリックドメイン | 約 750 の慣用句に定義と例文。先行する書籍からの改訂なので来歴の確認が要る |
| LanguageTool の英語ルールデータ（`confusion_sets.txt` など） | LGPL-2.1-or-later | 紛らわしい語の組 782（拡張版はさらに 1.1 万）、英米の綴り 4,800 組。Part 5 型の誤答選択肢の素材と、自作文の検査 |
| CEFR-J Grammar Profile | CEFR-J Wordlist と同じ独自条件 | 文法項目 262 件と CEFR-J レベル。例文が文法項目を網羅しているかの点検表 |
| Unicode CLDR | Unicode License v3 | 数・序数・日付・通貨の書き方（米・英・豪・加）と日本語名 |
| Acas（英国）の書式・文例集 | Open Government Licence v3.0 | 採用通知・退職届・推薦依頼など職場の文書のひな形（英国英語） |
| JTF 日本語標準スタイルガイド（翻訳用）第 4.0 版 | CC BY 4.0 | 和訳の表記ルール（漢字・かな、カタカナ、数字）と検査ツール |
| Sudachi 同義語辞書 | Apache-2.0 | 英語の綴りとカタカナ語・和語の対応（receipt / レシート / 領収書）約 1.8 万 |
| ウィキペディアの一覧記事（和製英語、ビジネス略語、英米の語の違い） | CC BY-SA 4.0 | 和製英語の注意、略語（ETA, FYI, HR）の項目 |

## 12. 確認できなかったこと

- **Wayback Machine（web.archive.org）に接続できなかった。** NGSL 旧サイトの英和定義ファイル、ANC 単語頻度準拠英和辞典の配布ページ、
  ライセンス表示の変遷の確認ができていない。
- gnu.org は直接取得できず、FSF のライセンス一覧と GPL FAQ は別経路の取得と公式ミラーとの照合で確認した。
- wordnet.princeton.edu のライセンスページは取得できず、WordNet のライセンス文はデータファイルのヘッダと SPDX の収録文で確認した。
- osf.io、Kaggle、SourceForge、Zenodo、Wikimedia の API はスクリプトからの取得を拒否または制限することがあり、一部は別手段で読んだ。
  Kaggle にある TSL の写しのライセンス表記は読めていない。
- English Vocabulary Profile の現行の利用規約は取得できなかった。
- DANTE のライセンスは、リポジトリ・公式サイト・学会発表要旨で一致しているが、権利者（Foras na Gaeilge）自身のサイトには記載が見つからなかった。
- 「TOEIC」「DUO」の商標登録の状況（J-PlatPat）は調べていない。
- Nation の語族リストは、ライセンスの記載がページ上の1文だけで、ファイル内に表示がない。
- 大きなファイル（DANTE、英語版ウィクショナリーのダンプなど）は一部を抜き取って確認した。

## 13. 次の作業の候補

1. TSL＋NGSL の統合表を作る（順位、品詞、和訳候補、発音、活用形、難易度）。4.4 節の手順をスクリプトにする。
2. TSL 1,250 語の和訳を確定する（辞書系の候補と `detent-tsl-ja` を突き合わせ、人が確認する）。
3. 熟語の目録を DANTE から抽出し、頻度で上位 1,000 件程度に絞る。
4. 網羅率を判定する道具（語形の照合、複合表現の検出、集合被覆）を作る。
5. 例文を書き、既存の文との重複検査と校正にかける。
