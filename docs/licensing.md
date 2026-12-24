# ライセンスと権利関係の整理

GPL で公開するリポジトリに第三者の語彙データを入れるときの考え方をまとめたものです。
2026-12-24 時点で一次情報（各ライセンス本文、Creative Commons・FSF・EDRDG・ETS の公式ページ、条文・判決文）を読んで整理しました。
実務上の整理であり、法的助言ではありません。判断が割れる箇所はその旨を書いています。

## 先に結論

1. **コードは GPL、データは元のライセンスのまま。** 第三者データを「GPL に変える」必要はありません。
   GPLv3 第5条は、独立した著作物を同じ媒体に並べただけの「集積物（aggregate）」には GPL が及ばないと定めています。
   このリポジトリも `sources/<id>/` ごとに元のライセンスを保ったまま同梱しています。
2. **自分で作る統合単語帳は CC BY-SA 4.0 で出すのが素直。** NGSL/TSL や JMdict、Wiktionary など主要な素材が CC BY-SA 4.0 なので、
   それらを加工・結合したデータは CC BY-SA 4.0 を引き継ぎます。
3. **「全部 GPL」にしたい場合の逃げ道はある。** CC BY-SA 4.0 は GPLv3 に一方向互換なので、BY-SA 4.0 素材の改変物は GPLv3 で出せます。
   ただし対象は GPL の**バージョン3のみ**で、GPLv2 は不可、「v3 以降（or later）」も BY-SA 由来部分には自動では及びません。
4. **データはビルド時にコードへ埋め込まず、実行時に読み込む別ファイルにする。** 実行ファイルに焼き込むと「集積物」と言いにくくなります。
5. **アプリ名・リポジトリ名に「TOEIC」を入れない。** ETS のガイドラインは製品名・ブランド名・ドメイン名への使用を認めていません（説明文での言及は可）。

## 区分（このリポジトリでの扱い）

| 区分 | 該当ライセンス | 扱い |
|---|---|---|
| **A 寛容** | パブリックドメイン、CC0、CC BY 4.0、MIT / BSD / Apache-2.0、WordNet 型ライセンス、GPL-3.0 | 表示・通知を保てば GPLv3 の成果物に取り込める。Apache-2.0 は GPLv3 とのみ互換（GPLv2 不可） |
| **B 継承** | CC BY-SA 4.0 | CC BY-SA 4.0 のまま同梱。改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ） |
| **C 同梱のみ** | CC BY 2.x / 3.0、CC BY-SA 2.x / 3.0、独自の利用条件（引用条件つき無償利用など） | 再配布・改変はできるが GPL には取り込めない。元ライセンスのまま独立ディレクトリで同梱するか、参照のみにする |
| **X 不可** | NC（非営利）、ND（改変禁止）、研究・教育目的限定、個人利用限定、ライセンス表記なし、市販書・商用辞書由来 | 収録しない。[avoid-list.md](avoid-list.md) を参照 |

## 各論

### 1. CC BY-SA 4.0 → GPLv3 の一方向互換

Creative Commons は 2015-10-08 に GPLv3 を BY-SA 4.0 の互換ライセンスに指定しました。

> GPLv3: The GNU General Public License version 3 was declared a “BY-SA–Compatible License” for version 4.0 on 8 October 2015. Note that compatibility with the GPLv3 is one-way only, which means you may license your contributions to adaptations of BY-SA 4.0 materials under GPLv3, but you may not license your contributions to adaptations of GPLv3 projects under BY-SA 4.0.
>
> — <https://creativecommons.org/share-your-work/licensing-considerations/compatible-licenses/>

- 改変物を GPLv3 のプロジェクトに入れた場合、**両方のライセンスが適用され**ます。下流の利用者は GPLv3 の方式で両方の条件を満たせます（BY-SA 4.0 第2条(a)(5)(B)）。
- 互換指定は GPL の**バージョン3だけ**です。CC の解説は "You must specify version 3 of the GPL when redistributing a GPL project into which BY-SA 4.0 content is adapted." と明記しています
  （<https://wiki.creativecommons.org/wiki/ShareAlike_compatibility:_GPLv3>）。将来版を認めるには GPLv3 第14条の代理人指定が要ります。
- CC 自身がこの仕組みを "not for general use"（コンテンツとコードが融合する特殊な場面向け）と位置づけています。単語リストなら BY-SA 4.0 のまま置くほうが単純です。
- GPLv2 のみのプロジェクトでは BY-SA 素材は使えません。

### 2. CC BY（表示）のバージョン差

- **CC BY 4.0**: FSF のライセンス一覧は "It is compatible with all versions of the GNU GPL" としています（<https://www.gnu.org/licenses/license-list.html#ccby>）。出典表示と変更の明示を保てば取り込めます。
- **CC BY 3.0 / 2.x**: 現行の FSF 一覧に項目がなく、2007 年版の一覧は CC BY 2.0 を GPL と非互換としていました。
  2.0 の条文には「本ライセンスの条件を変更・制限する条件を課してはならない」「サブライセンス不可」という定めがあります。
  保守的に、**GPL のファイルには混ぜず別ファイルで同梱**する扱いにしています。
- **Tatoeba**（CC BY 2.0 FR）はこれに当たります。同梱するなら文ごとに作者を表示する必要があります。CC0 のサブセットだけを使う手もあります。

### 3. CC BY-SA 3.0

BY-SA 3.0 は改変物を「同じ要素を持つ後のバージョン」（= 4.0）で出すことを認めますが、CC は「ライセンスは積み重なる（stack）」と説明しており、
元の素材には 3.0 が適用され続けます。CC は BY-SA 3.0 について "Currently, no non-CC licenses have been designated as compatible with BY-SA 3.0." としているので、
**3.0 → 4.0 → GPLv3 という経路は当てにできません**（CC がこの二段階を明示的に判断したわけではなく、コミュニティには通るという見解もあります）。
BY-SA 3.0 のデータ（UniMorph、京都フリー翻訳タスクなど）は別ライセンスのファイルとして置くか、使わないのが安全です。

### 4. CC0・パブリックドメイン・米国政府著作物

- CC0 とパブリックドメインは GPL と両立します（FSF）。取り込んだ後も、その部分はパブリックドメインのままです。
- 米国連邦政府職員の職務著作は米国内では著作権がありません（17 U.S.C. §105）。ただし国外での保護を放棄したものではないため、
  全世界向けの CC0 宣言がある資料（plainlanguage.gov のリポジトリなど）のほうが確実です。
- 日本法では著作者人格権は譲渡できず（著作権法59条）、包括的な放棄の有効性にも議論があります。CC0 は「放棄 → だめなら許諾 → だめなら不行使の約束」という三段構えでこれに対処しています。
- **「パブリックドメイン」というラベル自体は証拠になりません。** 誰が宣言したのか、その人が権利者なのかを確認します（EJDict がこの論点に当たります。[research-report.md](research-report.md) 参照）。

### 5. ODbL

FSF は ODbL を自由なライセンスだが GPL とは非互換としています。ODbL のデータを GPL や CC BY-SA のデータに混ぜることはできません。
今回の収録物に ODbL の素材はありません（`michmech/lemmatization-lists` は ODbL 表記ですが、元データが研究・教育目的限定のため不採用）。

### 6. 個別ライセンス

- **JMdict / EDICT（EDRDG）**: CC BY-SA 4.0 に加えて EDRDG 独自の条件があります。アプリでは About / Sources などの画面で謝辞を表示すること
  （起動画面だけでは不十分）、そしてデータを最新版へ定期的に更新する手順を用意することが求められます
  （<https://www.edrdg.org/edrdg/licence.html>）。本リポジトリでは `tools/fetch_sources.py` が更新手順に当たります。
- **Princeton WordNet / 日本語 WordNet**: 著作権表示と許諾文をすべての複製に残すことを条件とする寛容なライセンスです。
  SPDX に `WordNet` として登録されています。大学名・機関名を宣伝に使うことは禁じられています。
- **CMUdict**: 2条項 BSD 型。著作権表示を残せば GPL と両立します。

### 7. リポジトリの構成

> Inclusion of a covered work in an aggregate does not cause this License to apply to the other parts of the aggregate.
>
> — GPLv3 第5条

- FSF の FAQ も、GPL のプログラムと別ライセンスの著作物を一緒に配布すること自体は認めています。境界は "ultimately judges will decide" とされる灰色領域で、
  同じ実行ファイルに含めると一体と見られやすくなります。
- 実例として、0 A.D.（コード GPLv2+、アート CC BY-SA 3.0）や Tagaini Jisho（GPLv3+ のアプリに JMdict を同梱）があります。実務の例であって、適法性の保証ではありません。
- 推奨構成: コードに SPDX ヘッダ、`LICENSES/` にライセンス全文、`REUSE.toml` でパスごとのライセンスを宣言、`ATTRIBUTION.md` に帰属表示、
  アプリ内に About / Sources 画面。上流データは無改変で置き、取得元 URL・取得日・ハッシュを記録します（本リポジトリの `sources.json`）。
- GPL のコードを Apple の App Store で配布することについて FSF は規約との衝突を指摘しています。自分が著作権者であるコードには影響しませんが、
  第三者の GPL コードを含める場合は注意が必要です。

### 8. 単語リストは著作物か

- 単語そのもの、語義という事実、頻度という事実は保護されません。保護されうるのは**選択・配列の創作性**と、**例文や解説の表現**です。
- 米国: Feist 判決（事実は保護されず、編集物の著作権は独自の選択・配列に限られる）。
- 日本: 編集著作物（著作権法12条）、データベースの著作物（12条の2）。「アメリカ語要語集」事件（東京地判昭和59年5月14日、東京高判昭和60年11月14日）では、
  約3,000項目の用語集が編集著作物と認められた一方、見出し語の部分的な重なりだけでは侵害とされず、選ばれた例文の流用が侵害とされました。
- EU には創作性を問わないデータベース権（sui generis 権、15年）があります。日本にはありません。
- 含意: **市販の単語帳（金のフレーズ、DUO 3.0 など）の収録語の選択・配列・例文を写すのは危険**です。
  公開ライセンスのあるコーパス由来リスト（TSL など）を土台に独自に組み立てるのが安全です。

### 9. 「TOEIC」の商標

TOEIC は ETS の登録商標で、日本では IIBC が実施・運営しています。ETS の第三者向けガイドライン（<https://www.ets.org/legal/trademarks.html>）より:

> Neither ETS trademarks nor their translations or transliterations can be used in your company or brand name, product name, domain name, trademark, trademark application, trademark description or identification of goods or services, social media username or website, or advertising keyword.

同ガイドラインが指定する表示:

> TOEIC is a registered trademark of ETS. This product is not endorsed or approved by ETS.

- アプリ名・ブランド名には使わず、説明文で「TOEIC® Listening & Reading Test 対策向け」のように**記述的に言及**します（ETS も "XYZ COMPANY PREPARATION FOR THE TOEFL® TEST" 型の題名を正しい例として挙げています）。
- 上の表示を README、アプリの起動画面または About 画面、ストアの説明文に入れます。ETS / IIBC のロゴ、「公式」という表現、実際の試験問題は使いません。
- 商標法上は記述的・指名的な使用は許容されますが（商標法26条1項2号・6号）、ガイドラインは権利者の方針として法より厳しめです。
  ストア審査では提携を誤認させる名称が拒絶されることがあります。迷う場合は ETS が事前確認を受け付けています（trademarks@ets.org）。
- **このリポジトリ名 `toeic-vocab-materials` も、アプリ公開前に TOEIC を含まない名前へ変えることを勧めます**（GitHub は改名後も旧 URL を転送します）。
- 出典表示としての「TOEIC Service List」は原題なので、そのまま記載します。

### 10. AI が生成した例文・和訳

- 米国著作権局（2025年1月の報告書 Part 2）: "Copyright does not extend to purely AI-generated material"。プロンプトだけでは創作的関与として不十分。
- 文化庁「AI と著作権に関する考え方について」（2024年3月）: 指示がアイデアにとどまる場合は著作物性を否定、人の創作的な加筆・修正には保護が及ぶ。
- したがって AI 生成のままの例文は著作権で保護されない可能性が高く、GPL や CC BY-SA を付けても効力が及ぶのは人が創作的に関与した部分
  （編集、語の割り当ての設計、全体の編集）に限られます。ライセンス表記自体は可能です。
- 侵害リスクは別問題です。生成物が既存の著作物に似ていれば依拠が推認されえます。**市販書の例文をプロンプトに入れない**、既存文との重複検査をする、人の手で校正する、生成過程を記録する、が実務上の備えになります。

### 11. 「DUO 方式」は使ってよいか

- 「重要語を重複なく最少数の文に詰める」という方式自体はアイデアで、著作権の保護対象ではありません
  （米国 17 U.S.C. §102(b)、日本ではアイデア・表現二分論。語呂合わせ単語集の事件で東京地裁は「特定の英単語を語呂合わせにしようとすること自体はアイデア」と述べています）。
- 写してはいけないのは DUO 3.0 の**表現と編集**です。560 本の例文とその和訳、収録語・熟語の選択と各文への割り当て・配列、解説、レイアウト、音声、そして「DUO」の名称。
- 宣伝で「DUO 式」「DUO 風」と名乗るのは商標・不正競争の面で避け、方式を一般的な言葉で説明します。

### 12. 帰属表示の書き方

CC BY / BY-SA 4.0 では、作者、著作権表示、ライセンス表示、出典へのリンクを保ち、変更した場合はその旨を示します（第3条(a)）。
「題名・作者・出典・ライセンス」の4点を書き、加工した場合は変更内容を添えるのが定石です。方法は媒体に応じた合理的なものでよく、
アプリなら About / Credits 画面とリポジトリの `ATTRIBUTION.md` の組み合わせで足ります。

記載例:

```text
TOEIC Service List (TSL) 1.2 by Charles Browne and Brent Culligan,
https://www.newgeneralservicelist.com/toeic-service-list, licensed under CC BY-SA 4.0
(https://creativecommons.org/licenses/by-sa/4.0/). Modified: reformatted; Japanese glosses added.
```

NGSL プロジェクトは学術的な引用形式（APA）も別途示しているので、論文や解説で触れるときはそちらも使います。

## 主な一次情報

- Creative Commons — Compatible Licenses: <https://creativecommons.org/share-your-work/licensing-considerations/compatible-licenses/>
- Creative Commons Wiki — ShareAlike compatibility: GPLv3: <https://wiki.creativecommons.org/wiki/ShareAlike_compatibility:_GPLv3>
- Creative Commons Wiki — License Versions: <https://wiki.creativecommons.org/wiki/License_Versions>
- FSF — Various Licenses and Comments about Them: <https://www.gnu.org/licenses/license-list.html>
- FSF — GPL FAQ（MereAggregation）: <https://www.gnu.org/licenses/gpl-faq.html#MereAggregation>
- EDRDG Licence: <https://www.edrdg.org/edrdg/licence.html>
- ETS Trademark Guidelines: <https://www.ets.org/legal/trademarks.html>
- 著作権法（e-Gov 法令検索）: <https://laws.e-gov.go.jp/law/345AC0000000048>
- Feist Publications v. Rural Telephone Service, 499 U.S. 340: <https://www.law.cornell.edu/supremecourt/text/499/340>
- U.S. Copyright Office — Copyright and Artificial Intelligence, Part 2: <https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf>
- 文化庁「AI と著作権に関する考え方について」: <https://www.bunka.go.jp/seisaku/bunkashingikai/chosakuken/pdf/94037901_01.pdf>
- REUSE Specification: <https://reuse.software/spec/>
