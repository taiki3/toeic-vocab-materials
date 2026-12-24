# オープン英単語素材集

英単語学習アプリ（TOEIC® Listening & Reading Test 対策向け）を作るための、**再配布と改変が許諾された素材**を集めたリポジトリです。
単語帳としてそのまま使えるリストと、単語リストから例文を組み立てるための材料（語義・熟語・頻度・発音・活用形・文例）を、
出典・ライセンスの根拠・ハッシュ値つきで収録しています。

- 調査日: 2026-12-24（ライセンスはすべて配布元の一次情報で確認）
- 収録: 39 ソース（同梱 67 ファイル・約 25 MB、ほかは取得スクリプトで入手）
- TOEIC is a registered trademark of ETS. This repository is not endorsed or approved by ETS.
  （TOEIC は ETS の登録商標です。このリポジトリは ETS の承認・推奨を受けたものではありません。）

## 何を使えばよいか

| 目的 | 使うもの | 補足 |
|---|---|---|
| **単語の土台** | [`ngsl-tsl`](sources/ngsl-tsl/SOURCE.md)（TOEIC 特有の 1,250 語）＋ [`ngsl`](sources/ngsl/SOURCE.md)（基本 2,809 語） | 合計 4,059 語。どちらも頻度順位つき・CC BY-SA 4.0。配布元によれば TOEIC の語彙の 98.5% をカバー。ビジネス寄りに広げるなら [`ngsl-bsl`](sources/ngsl-bsl/SOURCE.md) |
| **和訳（すぐ使う）** | [`detent-tsl-ja`](sources/detent-tsl-ja/SOURCE.md) | TSL 全 1,250 語に品詞・和訳・例文つき。検証した中で和訳の質が最良。ただし AI 生成で第三者の校閲なし |
| **和訳（自分で組む）** | [`jawiktionary`](sources/jawiktionary/SOURCE.md) → [`freedict-eng-jpn`](sources/freedict-eng-jpn/SOURCE.md) → [`jmdict`](sources/jmdict/SOURCE.md) → [`wnja`](sources/wnja/SOURCE.md) | この4つを重ねると TSL の 99.2% に訳語候補が出る。候補を人の手で学習者向けの語釈に整える |
| **例文** | 自作する。先行例は [`ngsl-tsl-flashcards`](sources/ngsl-tsl-flashcards/SOURCE.md) | 4,059 語を 840 文で網羅した公開例。文の素材は [`onet`](sources/onet/SOURCE.md)（職務記述）など。網羅判定には各リストの語形ファイルと [`12dicts`](sources/12dicts/SOURCE.md) |
| **熟語・句動詞** | [`dante`](sources/dante/SOURCE.md) | 句動詞 約 2,900・成句 約 1.3 万に定義と分野ラベル。和訳は `jawiktionary` と `wnja` で一部まかなえ、残りは自作 |
| **頻度・難易度** | TSL の順位 ＋ [`wordfreq`](sources/wordfreq/SOURCE.md) | 難易度の物差しは [`nation-bnc-coca`](sources/nation-bnc-coca/SOURCE.md)、CEFR は [`cefr-j`](sources/cefr-j/SOURCE.md) ＋ [`octanove-c1c2`](sources/octanove-c1c2/SOURCE.md) |
| **発音** | [`cmudict`](sources/cmudict/SOURCE.md)（米） | 英国式は [`enwiktionary`](sources/enwiktionary/SOURCE.md) と [`britfone`](sources/britfone/SOURCE.md)。音声は端末の読み上げ機能を使えば何も再配布せずに済む |
| **類義語・語族** | [`open-english-wordnet`](sources/open-english-wordnet/SOURCE.md) | 類義語・反意語・派生関係。TSL の 98.6% に項目あり |

詳しい調査結果は [docs/research-report.md](docs/research-report.md) にあります。

## 調べてわかった注意点

定番とされている素材のいくつかは、公開リポジトリに入れる根拠が弱いと判断して収録していません。

1. **EJDict-hand（「パブリックドメインの英和辞書」）は収録していません。** 現在のメンテナは CC0 を宣言していますが、
   元データ `ejdic` の作者は不明で（EJDict 自身の README）、改訂版を作った人のページには
   「既存の辞書を書き写したものが外部に流出してしまったものらしい」という伝聞が残っています。
   権利者による許諾が確認できません。代わりに JMdict・ウィクショナリー・日本語 WordNet から和訳を組み立てます。
2. **田中コーパスと、Tatoeba の古い英日対訳は例文の供給源にしません。** 市販の単語帳の例文がそのまま含まれていることを確認しました。
   語の網羅率で文を選ぶと、まさにそうした文が選ばれてしまいます。派生データ（JMdict の例文つき版など）も同じです。
3. **NGSL / TSL 公式の英英定義ファイルは同梱していません。** リスト本体（語と頻度）は問題ありませんが、
   定義文の一部が市販の学習者用辞典とほぼ同文でした。
4. **GitHub や Hugging Face の「TOEIC 単語リスト」の大半は市販書由来です。** MIT や CC0 のラベルが付いていても、
   収録語の選択や例文が書籍から起こされたものは使えません。来歴を確認できたのは TSL とその派生だけでした。

使わないほうがよいものの一覧と理由は [docs/avoid-list.md](docs/avoid-list.md) にまとめています。

## ライセンスの扱い

このリポジトリのコードと文書は GPL-3.0-or-later です。**`sources/` 以下の第三者データは GPL にしておらず、それぞれ元のライセンスのまま**
収録しています（GPLv3 第5条の「集積物」）。各ディレクトリの `SOURCE.md` にライセンスの根拠と帰属表示、[`LICENSES/`](LICENSES/) に全文、
[`ATTRIBUTION.md`](ATTRIBUTION.md) に帰属表示の一覧、[`REUSE.toml`](REUSE.toml) にパスごとのライセンスがあります。

| 区分 | 該当 | アプリでの扱い |
|---|---|---|
| **A 寛容** | パブリックドメイン、CC0、CC BY 4.0、MIT / BSD、WordNet 型 | 表示・通知を保てば GPLv3 の成果物に取り込める |
| **B 継承** | CC BY-SA 4.0（NGSL / TSL、JMdict、ウィクショナリーなど） | CC BY-SA 4.0 のまま同梱する。加工したデータも CC BY-SA 4.0。GPLv3 へは一方向互換（バージョン3のみ） |
| **C 同梱のみ** | CC BY 2.x / 3.0、CC BY-SA 2.x、独自の利用条件 | GPL には取り込めない。元ライセンスのまま独立したディレクトリに置くか、参照だけにする |

主要な素材が CC BY-SA 4.0 なので、**自分で作る統合単語帳は CC BY-SA 4.0 で公開する**のが素直です。
データはコードに埋め込まず、実行時に読み込む別ファイルにしておくと扱いが明確になります。
考え方の詳細（GPL との互換性、帰属表示の書き方、商標、AI 生成物の扱い）は [docs/licensing.md](docs/licensing.md) を参照してください。

## 収録物一覧

「同梱」はこのリポジトリに入っているファイル、「要取得」は大きい・更新が頻繁・参照専用のいずれかの理由で入れていないファイルです。
位置づけの「参照のみ」は、ライセンス上は使えるが品質または来歴に留保があるものです。

<!-- BEGIN SOURCES TABLE -->
### 単語リスト

| ID | 内容 | ライセンス | 区分 | 位置づけ | 収録 |
|---|---|---|---|---|---|
| [`ngsl-tsl`](sources/ngsl-tsl/SOURCE.md) | **TOEIC Service List (TSL) 1.2**<br>TOEIC 対策教材 約150万語のコーパスから抽出した、NGSL に含まれない TOEIC 特有の 1,250 語。コーパス内の頻度順位つき。公式ページによれば NGSL の 2,809 語と合わせて TOEIC の語彙の 98.5% をカバーする。 | CC BY-SA 4.0 | B 継承 | 中核 | 同梱 4 件 (118 KB)<br>要取得 1 件 (58 KB) |
| [`ngsl`](sources/ngsl/SOURCE.md) | **New General Service List (NGSL) 1.2**<br>一般英語の基本 2,809 語（Cambridge English Corpus の 2.73 億語から頻度で選定、2023年4月版）。TSL の土台になる層で、公式ページによれば単独で TOEIC の語彙の 94% をカバーする。頻度順位つき。 | CC BY-SA 4.0 | B 継承 | 中核 | 同梱 5 件 (245 KB)<br>要取得 2 件 (3.6 MB) |
| [`ngsl-bsl`](sources/ngsl-bsl/SOURCE.md) | **Business Service List (BSL) 1.2**<br>ビジネス文書 6,400 万語のコーパスから抽出した、NGSL に含まれないビジネス英語 1,744 語（頻度順位と3段階の帯つき）。TSL と 575 語が共通で、その共通部分は優先度の高い語として使える。 | CC BY-SA 4.0 | B 継承 | 補助 | 同梱 4 件 (170 KB) |
| [`ngsl-nawl`](sources/ngsl-nawl/SOURCE.md) | **New Academic Word List (NAWL) 1.2**<br>学術英語 2.88 億語のコーパスから抽出した、NGSL に含まれない学術語 957 語。TOEIC との関係は薄いが、公式ファイルの中で唯一、品詞と日本語訳の入った表（要取得）がある。 | CC BY-SA 4.0 | B 継承 | 補助 | 同梱 4 件 (83 KB)<br>要取得 1 件 (70 KB) |
| [`ngsl-spoken`](sources/ngsl-spoken/SOURCE.md) | **New General Service List – Spoken (NGSL-S) 1.2**<br>話し言葉での頻度順に並べた 721 語（うち 697 語は NGSL の語、残りは数詞）。リスニング向けの例文に使う語を選ぶときの目安になる。 | CC BY-SA 4.0 | B 継承 | 補助 | 同梱 4 件 (67 KB) |
| [`ngsl-gr`](sources/ngsl-gr/SOURCE.md) | **New General Service List – Graded Reader (NGSL-GR) 1.0**<br>NGSL の頻度順位を約 5,000 語まで延長した一覧（5,050 語）。TSL の 743 語・BSL の 1,194 語を含むので、TSL / BSL の語に一般的な頻度の順序を与えたり、例文の「目標語以外の語」をやさしく保つ目安に使える。 | CC BY-SA 4.0 | B 継承 | 補助 | 同梱 1 件 (67 KB) |

### コミュニティ派生データ（和訳・例文つき）

| ID | 内容 | ライセンス | 区分 | 位置づけ | 収録 |
|---|---|---|---|---|---|
| [`detent-tsl-ja`](sources/detent-tsl-ja/SOURCE.md) | **Detent 単語データ（TSL 1.2 日本語版）**<br>TSL 1.2 の全 1,250 語に、品詞・短い和訳・複数の語義・英文例・その和訳を付けた表。検証した TSL＋和訳データの中で和訳の質が最も高かった（抜き取り 60 語すべて TOEIC の語義として適切）。 | CC BY-SA 4.0 | B 継承 | 補助 | 同梱 5 件 (252 KB)<br>要取得 1 件 (188 KB) |
| [`ngsl-tsl-flashcards`](sources/ngsl-tsl-flashcards/SOURCE.md) | **NGSL 1.2 + TSL 1.2 全4,059語 網羅フラッシュカード**<br>NGSL＋TSL の 4,059 語すべてを、リスト外の語を使わずに 840 文（各 15–38 語）へ詰めた英文と和訳。やろうとしている「重要語を少数の文で網羅する」方式の先行例で、検証でも網羅率 100% を再現できた。 | CC BY-SA 4.0（データ）/ MIT（スクリプト、未収録） | B 継承 | 補助 | 同梱 4 件 (1.5 MB) |
| [`phrase-ledger-toeic-words`](sources/phrase-ledger-toeic-words/SOURCE.md) | **印帳 多益單字資料集（Stamp Ledger TOEIC Vocabulary Dataset）**<br>NGSL / TSL / BSL / NAWL を土台にした 6,730 語に、品詞と短い英文例（約 8,300 文、職場の場面が中心）を付けた表。語義は繁体字中国語。英文例と品詞を参照・再利用する用途に向く。 | CC BY-SA 4.0 | B 継承 | 補助 | 同梱 4 件 (941 KB) |
| [`flashcard-data-tsl`](sources/flashcard-data-tsl/SOURCE.md) | **FlashCard-Data（TSL の4択クイズ用データ）**<br>TSL 1,250 語を頻度順に 50 語ずつ 25 ファイルに分け、各語に和訳1つと誤答選択肢3つを付けた JSON。4択クイズの形の参考と、和訳の照合用。 | CC BY-SA 4.0（README の記載のみ） | B 継承 | 参照のみ | 要取得 28 件 (217 KB) |

### 英和・語義

| ID | 内容 | ライセンス | 区分 | 位置づけ | 収録 |
|---|---|---|---|---|---|
| [`wnja`](sources/wnja/SOURCE.md) | **日本語 WordNet 2.1（Japanese WordNet）**<br>Princeton WordNet 3.0 の概念（synset）に日本語の語・定義・例文を対応させた辞書。57,885 概念に日本語の語、67,064 の日本語定義、35,359 の例文。TSL の見出し語の 94.7% に候補がある。語義ごとに日本語が分かれているので、和訳の候補出しと語義の切り分けに使う。 | 日本語 WordNet ライセンス（WordNet 型の寛容ライセンス） | A 寛容 | 中核 | 同梱 2 件 (4.4 MB)<br>要取得 4 件 (20.5 MB) |
| [`freedict-eng-jpn`](sources/freedict-eng-jpn/SOURCE.md) | **FreeDict English–Japanese (eng-jpn) 2026.12.07**<br>英語版ウィクショナリーの訳語表から作られた英和辞書（40,269 項目、TEI XML）。英語の品詞と「どの語義の訳か」を示す英語ラベルが付いているので、語義の対応づけがしやすい。TSL の 75.8% を収録。 | CC BY-SA 4.0 | B 継承 | 補助 | 同梱 1 件 (1.6 MB) |
| [`jmdict`](sources/jmdict/SOURCE.md) | **JMdict（英語語釈版）**<br>日本語→英語の大規模辞書（約 22 万項目・英語語釈 44.7 万件）。英語語釈を逆引きすると英→日の訳語候補が得られ、TSL の見出し語の 94.1% に届く。来歴が最も明確な大規模ソースで、和訳づくりの背骨になる。 | CC BY-SA 4.0（EDRDG ライセンス。追加条件あり） | B 継承 | 中核 | 要取得 1 件 (10.2 MB) |
| [`jawiktionary`](sources/jawiktionary/SOURCE.md) | **日本語版ウィクショナリーの英語項目（kaikki.org 抽出データ）**<br>英単語を日本語で解説した項目（72,720 項目・58,236 語）を機械可読にしたもの。英語の品詞ごとに短い日本語の語釈が並ぶ、来歴の明確なソースでは唯一の形式。TSL の 80.1% に項目がある。英語の成句 981 項目・句動詞 418 項目の和訳も含む。 | CC BY-SA 4.0（GFDL とのデュアル。CC BY-SA 4.0 を選ぶ） | B 継承 | 中核 | 要取得 1 件 (63.6 MB) |
| [`mgsl`](sources/mgsl/SOURCE.md) | **mGSL（marmooo's General Service List）**<br>Google Books の頻度順に並べた英語の見出し語 31,327 語に、短い和訳を1–3個付けた一覧。TSL の 98.4% を含み、和訳の第2の意見や頻度順位の参考になる。 | CC BY-SA 4.0（頻度は Google Books Ngram 由来＝CC BY 3.0） | B 継承 | 参照のみ | 要取得 4 件 (1.6 MB) |
| [`oanc-37k`](sources/oanc-37k/SOURCE.md) | **OANC_37k（3.7万語の和訳・例文つきリスト）**<br>Open American National Corpus に出てくる語形 37,308 個に、推定 CEFR レベル・和訳・英文例・その和訳を付けた表。条件が最もゆるい（表示不要・改変可）英和データで、和訳や例文の下書き・照合に使える。 | ODC-PDDL 1.0（パブリックドメイン提供） | A 寛容 | 参照のみ | 要取得 3 件 (5.0 MB) |

### 例文・文章

| ID | 内容 | ライセンス | 区分 | 位置づけ | 収録 |
|---|---|---|---|---|---|
| [`jec-basic-sentences`](sources/jec-basic-sentences/SOURCE.md) | **日英中基本文データ（JEC Basic Sentence Data）v1-3**<br>日本語の基本文 5,304 文と、その英訳・中国語訳。大学と研究機関が作成した、来歴の明確な日英対訳文。単純な文型の手本になる（TSL の語は 906 文・436 語に出てくる）。 | CC BY 3.0 Unported | C 同梱のみ | 補助 | 同梱 1 件 (416 KB) |
| [`onet`](sources/onet/SOURCE.md) | **O\*NET 31.1 Database（職務記述）**<br>米国の職業データベースのうち、職務内容を1文で記述した 18,838 件と 1,016 職種の説明。「schedule appointments」「match order forms with invoices」のような職場の動詞＋目的語の実例が豊富で、調べた英文ソースの中で TOEIC 的な語の密度が最も高かった（5.3%）。 | CC BY 4.0 | A 寛容 | 補助 | 同梱 2 件 (3.6 MB) |
| [`plainlanguage-gov`](sources/plainlanguage-gov/SOURCE.md) | **plainlanguage.gov「Use simple words and phrases」（硬い語→平易な語の対照表）**<br>米国政府の平易な英語ガイドラインにある「Don't say \| Say」表（237 組。accomplish → carry out, do など）。硬い語と平易な語の言い換えの組で、TOEIC Part 7 型の言い換え問題や語注の素材になる。 | CC0 1.0（米国内はパブリックドメイン） | A 寛容 | 補助 | 同梱 2 件 (7 KB) |
| [`tatoeba`](sources/tatoeba/SOURCE.md) | **Tatoeba（英語–日本語の対訳文）**<br>ボランティアによる例文と翻訳のコレクション（英日の対応 約 28 万組）。短い日常文が中心。条件つきで使えるが、古い部分に市販書由来の文が混じっているため、絞り込みが必須。 | CC BY 2.0 FR（一部の英文は CC0 1.0） | C 同梱のみ | 参照のみ | 要取得 4 件 (40.3 MB) |
| [`ami-meeting-parallel`](sources/ami-meeting-parallel/SOURCE.md) | **AMI Meeting Parallel Corpus（会議の英日対訳）**<br>製品企画会議の書き起こし（英語）に、職業翻訳者の日本語訳を付けた 24,000 組。来歴の明確な英日対訳のうち、職場の会議を扱う唯一のもの。会議で使う言い回しとその訳し方の参考になる。 | CC BY 4.0 | A 寛容 | 参照のみ | 要取得 5 件 (6.4 MB) |
| [`simple-wiktionary`](sources/simple-wiktionary/SOURCE.md) | **Simple English Wiktionary（kaikki.org 抽出データ）**<br>やさしい英語で書かれた辞書（62,247 項目）。平易な英英定義と、学習者向けの短い例文 25,492 文を含む。NGSL 公式の英英定義ファイルが使えない代わりの、来歴の明確な英英定義の供給源になる。 | CC BY-SA 4.0（GFDL とのデュアル） | B 継承 | 補助 | 要取得 1 件 (4.5 MB) |
| [`communication-at-work`](sources/communication-at-work/SOURCE.md) | **Communication at Work（ビジネス文書の教科書）**<br>メール・依頼状・クレーム対応・報告書などの書き方を扱う大学教科書（約 21 万語）。依頼・苦情・返信の文面の手本として、8.1 節と 8.2 節は TOEIC 的な語の密度が高い（約 9%）。 | CC BY 4.0（「特記なき限り」。一部の節は非営利限定の文章を含む） | A 寛容 | 参照のみ | 要取得 1 件 (2.0 MB) |
| [`voa-word-book`](sources/voa-word-book/SOURCE.md) | **VOA Learning English Word Book**<br>英語学習者向け放送で使う基本語 約 1,540 語の、やさしい英語による定義集（品詞つき）。平易な定義文の書き方の手本になる。語彙はニュース寄りで、TOEIC との重なりは小さい。 | パブリックドメイン（米国政府の著作物。VOA 制作分のみ） | A 寛容 | 参照のみ | 要取得 1 件 (13.9 MB) |

### 熟語・コロケーション

| ID | 内容 | ライセンス | 区分 | 位置づけ | 収録 |
|---|---|---|---|---|---|
| [`dante`](sources/dante/SOURCE.md) | **DANTE（Database of ANalysed Texts of English）**<br>プロの辞書編集者がコーパスから作った英語の語彙データベース（見出し語 4.2 万、句動詞 約 2,900、成句 約 1.3 万、複合語 約 2.1 万）。語義ごとに短い定義・文型・コロケーション・分野ラベル（fin, bus-adm, comm, empl など）が付く。熟語・句動詞・コロケーションの目録を作るときの最良の土台。 | CC BY 4.0 | A 寛容 | 中核 | 同梱 3 件 (23 KB)<br>要取得 1 件 (132.4 MB) |
| [`enwiktionary`](sources/enwiktionary/SOURCE.md) | **英語版ウィクショナリー（kaikki.org 抽出データ）**<br>英語版ウィクショナリーを機械可読にしたもの。慣用句 10,697 項目（定義つき）、句動詞 5,184 ページ、前置詞句 3,171 ページのほか、各語の IPA（米・英）、活用形、派生語、類義語、日本語訳（一部）を含む。熟語の目録と英国式発音の供給源。 | CC BY-SA 4.0（GFDL とのデュアル。CC BY-SA 4.0 を選ぶ） | B 継承 | 補助 | 要取得 2 件 (46.6 MB) |
| [`mwe-concreteness`](sources/mwe-concreteness/SOURCE.md) | **Concreteness ratings for 62,000 English multiword expressions**<br>英語の複合表現（複合語・句動詞・慣用句など）約 6.2 万件の具体性評定。「評定者のうち何人がその表現を知らなかったか」（N_Unknown）の列があり、母語話者にもなじみの薄い表現を落とすフィルタとして使える。 | CC BY 4.0（OSF プロジェクトのライセンス設定） | A 寛容 | 補助 | 要取得 1 件 (2.9 MB) |
| [`opensubs-collocations`](sources/opensubs-collocations/SOURCE.md) | **opensubs-collocations（字幕コーパスのコロケーション統計）**<br>映画・ドラマ字幕 約 1 億行から抽出した英語の2語の組 15,000 件（動詞＋前置詞／副詞、形容詞＋名詞、動詞＋名詞が各 5,000）と、出現数・PMI。話し言葉での句動詞・コロケーションの頻度順位の目安になる。 | CC BY 4.0（公開者による表示） | A 寛容 | 参照のみ | 要取得 2 件 (1.7 MB) |

### レベル・頻度

| ID | 内容 | ライセンス | 区分 | 位置づけ | 収録 |
|---|---|---|---|---|---|
| [`wordfreq`](sources/wordfreq/SOURCE.md) | **wordfreq（英語の語頻度データ）**<br>Wikipedia・字幕・ニュース・書籍・ウェブなど複数のコーパスを混合した英語の語頻度（32 万語形）。TSL の 1,250 語中 1,244 語を含み、TOEIC 特有語を一般的な頻度で順位づけするのにこれ1つで足りる。 | CC BY-SA 4.0（データ）/ Apache-2.0（コード） | B 継承 | 中核 | 同梱 2 件 (1.4 MB) |
| [`octanove-c1c2`](sources/octanove-c1c2/SOURCE.md) | **Octanove Vocabulary Profile C1/C2 (ver 1.0)**<br>CEFR-J（A1–B2）を補う C1・C2 レベルの語彙 2,136 項目（見出し語×品詞）。invoice・itinerary・refurbish（C1）、consignment（C2）など、CEFR-J に無い TOEIC 語の一部にレベルを与えられる。 | CC BY-SA 4.0 | B 継承 | 補助 | 同梱 2 件 (47 KB) |
| [`word-complexity-lexicon`](sources/word-complexity-lexicon/SOURCE.md) | **Word-Complexity Lexicon**<br>頻出 15,180 語について、人が付けた難しさの評定（1〜6 の平均値）。TSL の 77.4% を含むので、CEFR のリストに無い語の難易度の目安になる。 | MIT | A 寛容 | 補助 | 同梱 3 件 (211 KB)<br>要取得 1 件 (512 KB) |
| [`cefr-j`](sources/cefr-j/SOURCE.md) | **CEFR-J Wordlist Version 1.6**<br>日本の英語教育向けに作られた CEFR レベルつき語彙表（見出し語×品詞 7,801 項目、A1〜B2）。TSL の 64.8% にレベルを与えられる。和訳はない。 | 独自の利用条件（引用を条件に研究・教育・商用とも無償。改変可） | C 同梱のみ | 補助 | 要取得 2 件 (1.3 MB) |
| [`leech-bnc-frequency`](sources/leech-bnc-frequency/SOURCE.md) | **Word Frequencies in Written and Spoken English（BNC 頻度表）**<br>British National Corpus（1億語）の見出し語×品詞ごとの頻度表。足切りなしの完全版は TSL の 99.1% を含み、各見出し語の主な品詞を決めるのに使える（wordfreq には品詞がない）。 | CC BY-SA 2.0 UK: England & Wales | C 同梱のみ | 補助 | 要取得 4 件 (4.7 MB) |
| [`nation-bnc-coca`](sources/nation-bnc-coca/SOURCE.md) | **BNC/COCA word family lists（Paul Nation）**<br>英語の語族（word family）を頻度順に 1,000 語族ずつ 25 段階に分けたリスト（25,000 見出し語・派生形 約 5 万）。TSL の 98.6% がどこかの段階に入るので、難易度の主な物差しになる（invoice は 7k、itinerary は 8k、payroll は 6k）。 | CC BY-SA 4.0（配布ページの記載。ファイル内に表示なし） | B 継承 | 補助 | 要取得 1 件 (587 KB) |

### 発音

| ID | 内容 | ライセンス | 区分 | 位置づけ | 収録 |
|---|---|---|---|---|---|
| [`cmudict`](sources/cmudict/SOURCE.md) | **CMU Pronouncing Dictionary（CMUdict）**<br>北米英語の発音辞書（13.5 万行、ARPAbet 表記・強勢つき）。NGSL の 100%、TSL の 99.0%、BSL の 99.7% の見出し語と、その活用形の 9 割前後を収録。米国式発音（IPA）の主な供給源。 | BSD 2条項型 | A 寛容 | 中核 | 同梱 5 件 (3.5 MB) |
| [`britfone`](sources/britfone/SOURCE.md) | **Britfone 3.0.1（英国式発音辞書）**<br>英国式（RP）発音の IPA 辞書（16,204 行）。手作業で整えられた公開の RP リストとしてはほぼ唯一のもの。NGSL の 99.7% を含むが、TSL は 80.6%、BSL は 83.7% にとどまる。 | MIT | A 寛容 | 補助 | 同梱 3 件 (430 KB) |

### 活用・見出し語化・綴り

| ID | 内容 | ライセンス | 区分 | 位置づけ | 収録 |
|---|---|---|---|---|---|
| [`agid-varcon`](sources/agid-varcon/SOURCE.md) | **AGID（活用形データベース）と VarCon（英米の綴り対応）**<br>AGID は英語 10.4 万語の活用形の表（`word V\|N\|A: 過去 \| 過去分詞 \| -ing \| -s`）、VarCon は米・英・加・豪の綴りの対応表（3.2 万行）。文中の語形を見出し語へ戻す処理（網羅率の計算）と、綴りの正規化に使う。 | 寛容な通知型ライセンス（MIT / HPND 相当） | A 寛容 | 補助 | 同梱 4 件 (4.1 MB) |
| [`12dicts`](sources/12dicts/SOURCE.md) | **12dicts 6.0.2（Alan Beale）**<br>12 種類の辞書の見出し語を突き合わせて作った、手で確認された語のリスト集。同梱の `2of12id.txt` は品詞つきの活用形表（4.0 万見出し語）で、NGSL 公式の語形ファイルにある不規則変化の抜け 14 件中 12 件を補える。 | パブリックドメイン（編者による提供。謝辞を希望） | A 寛容 | 補助 | 同梱 2 件 (1.1 MB)<br>要取得 1 件 (1.9 MB) |

### 類義語・語彙関係

| ID | 内容 | ライセンス | 区分 | 位置づけ | 収録 |
|---|---|---|---|---|---|
| [`open-english-wordnet`](sources/open-english-wordnet/SOURCE.md) | **Open English WordNet 2026**<br>Princeton WordNet 3.1 を引き継いで保守されている英語の語彙ネットワーク（13.6 万項目）。類義語・反意語・派生関係（語族）・定義・例文を含み、TSL の見出し語の 98.6% に項目がある（類義語あり 82.5%、派生関係あり 64.8%、反意語あり 17.4%）。関連語の注記づくりに使う。 | CC BY 4.0 ＋ WordNet ライセンス | A 寛容 | 中核 | 要取得 3 件 (10.8 MB) |
<!-- END SOURCES TABLE -->

## 使い方

Python 3.9 以上の標準ライブラリだけで動きます。

```sh
# 同梱ファイルのハッシュを照合する
python3 tools/fetch_sources.py --verify

# 「要取得」のファイルを downloads/<id>/ に取得する（Git の管理対象外）
python3 tools/fetch_sources.py --include-on-demand            # すべて（約 400 MB）
python3 tools/fetch_sources.py --only jmdict --include-on-demand   # 1つだけ

# 随時更新されるファイル（JMdict など）を取り直して、記録を更新する
python3 tools/fetch_sources.py --only jmdict --include-on-demand --force --update-lock

# sources.json を編集したあと、SOURCE.md・ATTRIBUTION.md・REUSE.toml・この表を作り直す
python3 tools/build_docs.py
```

- [`sources.json`](sources.json) が唯一の原本です。取得元 URL、ライセンスの根拠（引用と URL）、SHA-256、サイズ、注意点を記録しています。
- 同梱ファイルは原本のままです（文字コードも変換していません）。**TSL の CSV は cp1252** なので、UTF-8 として読むと `café` などで失敗します。
  ファイルごとの癖（`#N/A`、Excel 由来の `TRUE` / `FALSE`、コメント行など）は各 `SOURCE.md` に書いてあります。
- JMdict は EDRDG のライセンスにより、最新版へ更新する手順を用意することが求められます。上の `--force --update-lock` がそれに当たります。

## まだ作る必要があるもの

オープンな素材だけでは埋まらない部分です。

- **学習者向けの和訳。** 辞書系のソースから出るのは訳語の候補で、TOEIC での語義の選択・並べ替え・品詞の対応づけは人の作業です。
- **例文とその和訳のすべて。** TOEIC の場面（オフィス、出張、会議、通知文）に合った文を大量に供給できるオープンな対訳コーパスは見つかりませんでした。
- **熟語の選定と和訳。** 目録（DANTE）と頻度はありますが、ビジネス向けに絞った熟語リストと、その日本語訳の大半は自作になります。
- **TSL の 1,250 語を超える範囲の TOEIC 頻度。** TOEIC 型の文章のオープンなコーパスがないため、一般頻度と分野ラベルで代用します。

AI で和訳や例文を作る場合の注意（市販書の文をプロンプトに入れない、既存文との重複検査、人による校正、生成過程の記録）は
[docs/licensing.md](docs/licensing.md) の 10 節にあります。収録した AI 生成データ（`detent-tsl-ja`、`ngsl-tsl-flashcards` など）も、
作者以外の校閲を経ていない点は同じです。

## 名前について

ETS のガイドラインは、ETS の商標を第三者の製品名・ブランド名・ドメイン名に使うことを認めていません（説明文での言及は可）。
アプリ名には TOEIC を入れず、説明文に「TOEIC® Listening & Reading Test 対策向け」と書き、冒頭の表示を添える形を勧めます。
このリポジトリ名に `toeic` が入っている点も、アプリを公開する前に見直すのが安全です（GitHub は改名後も旧 URL を転送します）。

## 調査の方法

1. 10 の観点（TOEIC 特化リスト、NGSL 系列、頻度・レベル、英和辞書、例文コーパス、熟語、発音・活用・音声、日本語圏の資源、データセット配布サイト、法務）で
   候補を洗い出し（143 件）。
2. 有望な候補を 9 つの束に分け、別の担当が配布元のライセンス文面を取り直して、来歴の反証と中身の抜き取り確認を実施（98 件を判定）。
3. 判定が割れたものは厳しいほうを採用。公開文書に書いた主要な指摘は、さらに一次情報で再確認。

本リポジトリの記述は実務上の整理であり、法的助言ではありません。
