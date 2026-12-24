# 使わないほうがよいもの一覧

調査で見つかったが、GPL で公開するリポジトリには入れられない（または入れるべきでない）素材の一覧です。
「無料で配布されている」「GitHub で MIT や CC0 のラベルが付いている」ことと、再配布・改変が許諾されていることは別です。
以下は 2026-12-24 時点で配布元の一次情報を確認した結果です。経緯と根拠の詳細は [research-report.md](research-report.md) にあります。

## 1. 権利が明確に留保されているもの

| 素材 | 配布元の条件 | 補足 |
|---|---|---|
| IIBC / ETS の公式教材（公式TOEIC L&R 英単語、公式ボキャブラリーブック、IIBC 研究報告の付録語彙表） | 市販書籍。研究報告にも再利用の許諾はない | 無料の公式単語リストは存在しない。自作リストの妥当性確認に読む程度にとどめる |
| 市販の単語帳（金のフレーズ、銀のフレーズ、DUO 3.0、ターゲット1900、Hackers TOEIC Vocabulary、Barron's 600 Essential Words など） | 全権利留保 | 収録語の選択・配列・例文・和訳を写さない。GitHub にこれらを書き起こしたリポジトリが多数あるが、ラベルにかかわらず使えない |
| Oxford 3000 / 5000 | © Oxford University Press。規約上いかなる権利も付与されない | GitHub・Kaggle の「MIT」「Apache-2.0」付きコピーも同じ |
| English Vocabulary Profile（Cambridge） | オープンライセンスの表記なし（独自の利用規約。規約ページは調査時点で取得できず、文言は未確認） | EVP 由来の CEFR レベルを付けたデータセットも避ける |
| COCA 頻度データ（wordfrequency.info） | 購入組織の外への配布禁止 | 無料の上位 5,000 語サンプルも改変・再ライセンスの許諾はない |
| 英辞郎 | 事前の文書許諾なしに複製・配布・転載・製品への組み込み不可 | <https://www.eijiro.jp/kiyaku.htm> |
| Weblio 英和・和英辞典 | 複製・翻案・再利用を禁止 | 画面の語義を書き写すのも不可 |
| Academic Collocation List（Pearson） | All rights reserved | 無料でダウンロードできるがオープンではない |

## 2. 無料だがオープンライセンスではないもの

| 素材 | 配布元の条件 | 補足 |
|---|---|---|
| ALC SVL12000（新SVL12000） | 個人学習のみ。改変・販売・再配布を禁止 | SVL レベルを埋め込んだ派生データ（例: `kantan-ej-dictionary`）も避ける |
| JACET8000 / 新JACET8000 | 個人の研究目的のみ。商用は要相談、無断使用厳禁 | 同じファイル内のセンター試験・英検の語彙範囲シートも同条件 |
| GENE95 辞書 | 「PDS ではありません。著作権を保有します」。再配布は要連絡 | 作者に連絡が取れないため許諾を得られない |
| AnkiWeb の共有デッキ | 既定ライセンスは個人学習のみ。再配布・公開は不可 | デッキ説明に別途オープンライセンスの明記があり、かつ出所が確かな場合だけ検討対象 |
| PHaVE List / PHRASE List（Schmitt ら） | ライセンス表記なし。元論文も非オープンアクセス | 内容は TOEIC 向きだが定義・例文は写せない。自作リストの網羅性の確認に使う程度 |
| NGSLT / NAWLT（NGSL 語彙レベルテスト） | ライセンス表記なし（第三者の著作） | NGSL 公式サイトにあるが、リスト本体の CC BY-SA 表記の対象外。リンクにとどめる |
| Lingua Eruditio の語彙集（NGSL の和訳・品詞・IPA、TSL の品詞・IPA） | ライセンス表記なし（「free」とあるのみ） | NGSL の共著者のサイト。参照して品詞の照合に使う程度にとどめる。作者の書面の許諾があれば使える |
| 中條清美氏の TOEIC 語彙リスト | 「Freely available」とあるのみ | 学術的に良質だが再配布・改変の許諾がない。使うなら作者の許諾が必要 |
| SUBTLEX-US | 配布ページにライセンス表記なし。大学サイトの規約は無断配布と商用の複製を禁じている | `wordfreq` が作者から個別に許諾を得て同梱している。使うなら `wordfreq` 経由で |
| ANC（American National Corpus）の頻度ファイルと OANC | 頻度ファイルはライセンス表記なし。OANC 本体は「無制限」と紹介されているが、同梱の利用許諾書は実質的な改変版の再配布に許可を求めている | 文章やファイルは写さない。OANC から自分で語を数えた結果だけなら公開できる |
| 旧ドメイン `newgeneralservicelist.org` | NGSL プロジェクトとは無関係の第三者が運営 | 公式 FAQ が警告している。古い記事や README のリンクから落とさない。正規は `newgeneralservicelist.com` |

## 3. 非営利限定（NC）・改変禁止（ND）・研究目的限定

GPL は利用目的を制限できないため、これらは同梱できません。

| 素材 | ライセンス |
|---|---|
| Business Scene Dialogue コーパス（BSD） | CC BY-NC-SA 4.0。内容は TOEIC にぴったりだが使えない |
| Kelly project 英語語彙リスト | CC BY-NC-SA 2.0 |
| Business Word List（Konstantakis 2007） | 掲載誌が CC BY-NC-ND 4.0 |
| MUSE 対訳辞書（en-ja） | CC BY-NC 4.0 |
| PanLex | CC BY-NC-SA 4.0（古いダンプに付いた「CC0」表記は公式ページで確認できない） |
| JParaCrawl | 研究目的限定 |
| TED Talks 対訳（TED2020 など） | CC BY-NC-ND 4.0 |
| Tatoeba の音声 | 英語音声の 98% が CC BY-NC-ND 3.0。ライセンス欄が空のものは再利用不可 |
| Tatoeba Challenge の学習データ | CC BY-NC-SA 4.0 |
| OpenStax の教科書（現行版） | 2026 年春に全タイトルが CC BY-NC-SA 4.0 へ移行。移行前の CC BY 4.0 版は法的には使えるが、出版社の意向に反するので勧めない（Introduction to Business 第1版だけは今も CC BY 4.0 と表示されている） |
| Business Communication for Success、Business Writing For Everyone など Pressbooks のビジネス文書教科書 | CC BY-NC-SA |
| Google Books Syntactic N-grams（2013 年版） | CC BY-NC-SA 3.0（通常の Ngram データは CC BY 3.0 で別物） |
| MorphoLex-en / EFLLex / UCREL USAS の複合語辞書 / SCoRE 例文コーパス | いずれも NC |
| Coqui XTTS-v2（音声合成） | モデルと出力の商用利用を禁止 |

## 4. ライセンス表示はオープンだが、中身の来歴に問題があるもの

ライセンスを付けた人が、その中身の権利者だと確認できないものです。

### 4.1 広く使われている定番

| 素材 | 表示 | 問題 |
|---|---|---|
| **EJDict-hand**（`kujirahand/EJDict`） | CC0 / パブリックドメイン | 元データ `ejdic` の作者は不明（EJDict 自身の README）。`ejdic` を改訂した PrepTutorEJDIC のページ（2003 年）は、Jim Breen 氏からの情報として「既存の辞書を書き写したものが外部に流出してしまったものらしい」（英語版では a transcription of a commercial dictionary）と伝え、出自・作者は不明のままとしている。現行データの 9 割以上が 1991 年版とほぼ同文。権利者による許諾が確認できない。発音表（`pronunciation.tsv`）は別の出所なので切り離せる |
| **田中コーパス**（2008 年のパブリックドメイン版を含む）と **Tatoeba の古い英日対訳** | パブリックドメイン / CC BY 2.0 FR | 学生が出所を記録せずに入力した文の集まりで、市販の単語帳の例文がそのまま含まれている（DUO 3.0 の例文とされる 80 文のうち 24〜25 文を確認）。歌詞や聖書の一節もある。編者の宣言では元の出版社の権利は消えない |
| 田中コーパスの派生: `marmooo/tanaka-corpus-plus`、`marmooo/graded-enja-corpus`、JMdict の例文つき版（`JMdict_e_examp.gz`） | CC BY 4.0 / CC BY-SA 4.0 / CC BY | 中身は同じ文。前2者は上流（CC BY 2.0 FR）と違うライセンスを表示し、Tatoeba のクレジットもない |
| **NGSL / TSL / NAWL / NGSL-Spoken の英英定義ファイル** | CC BY-SA 4.0（ページ単位） | リスト本体は問題ないが、定義文の一部が市販の学習者用辞典とほぼ同文（NGSL-Spoken は抜き取り 29 件中 11 件）。NAWL の定義ファイルは日本語訳の列だけ使う |
| Mozilla Common Voice の英文プロンプト集 | CC0 | 「投稿された文」に、P. G. Wodehouse の小説（米国ではパブリックドメインだが日本では 2045 年まで保護）の文が 1,500 行以上含まれる。Wikipedia から抜いた文も出典なしで CC0 とされている。行ごとの出所が記録されていないので、きれいな部分だけを取り出せない |
| ANC単語頻度準拠 英和辞典（Jam Systems） | 「無料」（配布サイトは消滅） | 語釈の大半が GENE95（著作権留保）と一致する。派生の `kantan-ej-dictionary` と、2025 年 8 月より前の mGSL も同じ |
| DiQt（旧 BooQs）の NGSL / TSL / BSL / NAWL 和訳つき CSV | CC BY-SA 4.0（配布記事に記載） | 「解説」列は EJDict 由来。例文の約 15% はクレジットのない別コーパス（京都関連 Wikipedia 対訳、法令翻訳など）由来とみられる。現行のダウンロードは要ログイン |
| NTREX-128、FLORES-200、ALT の英語側 | CC BY-SA 4.0 / CC BY 4.0 | 訳文は表示どおりだが、英語の原文は新聞記事（研究目的限定）や Wikinews / Wikipedia の文章で、別の条件が付く |
| MAGPIE（慣用句コーパス） | CC BY 4.0 | 各レコードに British National Corpus の文が入っている。BNC の利用許諾は抜粋の公開を禁じている |
| Kokoro-82M（音声合成） | Apache-2.0 | 学習データが非公開で、他社の合成音声を含むとされる。同梱する音声の生成には勧めない |

### 4.2 再配布者が付けたラベル

| 素材 | 表記 | 実態 |
|---|---|---|
| `RealKai42/qwerty-learner` の `TOEIC.json` ほか | リポジトリは GPL-3.0 | README 自身が「辞書データは各種辞書をクロールしたもの」と説明。他のアプリにも転用されているので注意 |
| `kknono668/toeic-vocab-tw`（Hugging Face、1.1 万語） | CC BY-SA 4.0 | 複合表現の 79% が、市販の対策書を書き起こしたとみられる別のリスト（韓国語、Day 順の配列）と一字一句一致し、「A be followed by B」のような書籍の表記が残る。試験文の断片（`camelectronics` など）も見出し語になっている |
| `perng/VocabCity` | MIT | 収録語の一部が Barron's 600 Essential Words の課の順に並ぶ。日本語訳は約6件に1件が誤り |
| `lpmi-13/machine_readable_wordlists` | CC0 | 中身は NC-ND の論文付録（Business Word List など）や Nation・Coxhead のリストを機械可読化したもの |
| 市販書由来の TOEIC リスト（`JLXYwjw/toeicvocabulary`、`sonstd/toeic_words` ほか多数） | MIT / なし | README に金のフレーズ等が出典と書かれているか、書籍の配列のまま。MIT はコードにしか及ばない |
| `onfi/ngsl-with-ejdict`、`kizemi/processedData_bsl_nawl_ngsl_tsl` | CC BY-SA 4.0 / なし | 和訳は EJDict の本文（前者は括弧を機械的に削って崩れている）。後者は DiQt のデータの無断再配布でライセンスもない |
| ECDICT | MIT | ネット上の単語ファイル・クロールした発音記号・Collins 星・Oxford 3000 フラグ・COCA 順位の寄せ集め |
| Someya の見出し語化リスト（`e_lemma.txt`）とその派生（`michmech/lemmatization-lists`、spaCy の `en_lemma_lookup`、ECDICT の `lemma.en.txt`） | ODbL / MIT | 原典は「研究・教育目的に限り自由」。代わりに AGID・12dicts・WordNet を使う |
| `Maximax67/Words-CEFR-Dataset`（cefrpy） | MIT | CEFR-J Wordlist を丸ごと含む。レベルの推定値も粗い |
| CEFR-Annotated WordNet（Hugging Face） | CC BY 4.0 | レベルは English Vocabulary Profile の語義別レベルを LLM で WordNet に写したもの |
| Hugging Face / Kaggle の「Oxford 由来」「CEFR 付き」語彙データ | CC BY-SA / Apache-2.0 / MIT など | 元リスト（Oxford、EVP）の権利者による許諾ではない |
| Simple English Wiktionary の Academic Word List / BNC 頻度ページ | サイト全体は CC BY-SA | 第三者（Coxhead、Nation）のリストを載せているだけで、許諾の記録がない |
| `englishidioms`（PyPI）など熟語データセット | 各種 | 市販の熟語辞典（McGraw-Hill）から起こしたと明記されているものがある |
| JESC（日英字幕コーパス） | CC BY-SA 4.0 | 映画・ドラマ字幕をクロールしたもので、元の台詞の権利は処理されていない |
| Paul Raine 氏の NGSL / TSL 補足データ（品詞・IPA・16 言語の語義） | 記事本文は CC BY-SA 4.0 | 作者自身が後のコメントで「非営利の教育目的のみ」と述べている。語義の欄には市販の多言語辞書から抽出した痕跡（発音表記の残り、分野ラベル）がある |
| `pikaijeaw/vocab` の `toeic_vocab.csv` | CC BY-SA 4.0 | タイ語と品詞の列は別条件の辞書（LEXiTRON）と機械翻訳。きれいなのは公式リスト由来の列と CMUdict の発音だけ |
| `denicahyawirdani/learn-toeic-konten` の `kamus.json` | CC BY-SA 4.0 | 例文の半分（約 6,100 文）が Tatoeba の文で、文 ID も作者名もない |
| `marmooo/wncc-en` | CC BY 4.0 | 中身は Google Books Ngram（CC BY 3.0）で、Google のクレジットがない |

## 5. 部分的にしか使えないもの

| 素材 | 使える部分 | 使えない部分 |
|---|---|---|
| DANTE | 見出し語・定義・文型・ラベル・コロケーション（CC BY 4.0） | 用例（`<EX>`）。ウェブや新聞から取った第三者の文章 |
| 英語版ウィクショナリー | 執筆者が書いた語釈と用例（CC BY-SA 4.0） | 出版物からの引用（quotation）。リンクされた音声は1件ごとに別ライセンス |
| Communication at Work | 6.1・7.1・8.1・8.2 節（CC BY 4.0） | 非営利限定の教科書を転用した 12 の節 |
| In the Workplace（Bow Valley College） | 著者が書いた本文（CC BY-SA 4.0） | 語彙表（市販辞典の定義）、政府文書の許諾転載、写真 |
| plainlanguage.gov のリポジトリ | `_pages/guidelines/`（CC0） | `_pages/resources/` の第三者の著作 |
| VOA Learning English | VOA の筆者だけが書いた文章（パブリックドメイン） | 通信社の記事を元にしたもの、図版、ロゴ |
| 12dicts | 語のリスト（パブリックドメイン） | `2+2+3frq` / `2+2+3cmn`（COCA 由来の頻度）、`2of5core`（出版社の重要語マーク） |
| Open English WordNet | 類義語・定義など（CC BY 4.0） | 発音の値（ウィクショナリー由来なので CC BY-SA として扱う） |

## 6. 判断の目安

1. 配布元（作者・出版社）のページ、`LICENSE` ファイル、データセットカードに**明示のライセンス**があるか。ブログの「自由に使えます」は根拠にならない。
2. ライセンスを付けた人が**その中身を作った人**か。語の選択、和訳、例文、レベル付けのそれぞれについて出所をたどる。
3. NC / ND / 「研究・教育目的」「個人利用」の文言がないか。
4. 市販書の痕跡がないか。課や Day の順の並び、「A be followed by B」のような表記、試験文の断片は書籍や模試から起こした印。
5. 「米国でパブリックドメイン」は日本でもそうとは限らない（Project Gutenberg の作品など）。
6. バージョン（CC BY-SA 3.0 か 4.0 か、など）。[licensing.md](licensing.md) の区分表を参照。
