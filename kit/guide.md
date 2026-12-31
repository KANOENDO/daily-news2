# 紙面の書き方

`kit/pages.html` に中身だけを書き、`python3 kit/make.py` で画像とPDFにする。日付、曜日の色、ページ番号、分野アイコン、記事の番号は自動で付く。`style.css` と `illust.json` の既存部分は変えない。

## 部品
- ページの始まり `<!--PAGE 2-->`。1ページ目だけ `<!--PAGE 1 ○○研究室の論文-->`
- イラスト `<i il="rocket"></i>`。名前は下の一覧から選ぶ。記事では `<h3>` の直前、3大ニュースでは `<p class="bd">` の直後に置く
- 太字 `<b>…</b>`。1記事に1か所、いちばん大事な15〜25字
- 編集部のコメント `<p class="c">…</p>`(「編集部」の文字は自動)。1ページ目では `<span class="mk">編集部</span>` を文の前に付ける
- 出典 `<p class="src">媒体名・媒体名</p>`
- グラフ `<chart title="題(単位)" fmt="小数の桁数" unit="%" data="2025年=26.18;2026年=21.30"></chart>`。棒は2〜5個。推移は `type="line"` を足して3〜8個。最後の値が濃い色になる

## 骨組み(…を埋める)
```html
<!--PAGE 1 ○○研究室の論文-->
<section class="lead"><p class="one">ひとことで言うと(35字以内)</p>
<h2 class="ttl">論文名(英語なら和訳も)</h2>
<p class="au">著者<br>掲載先、発表年(所属)</p>
<p class="url"><a href="URL">URL</a><span class="rng">要旨のみ読了</span></p></section>
<section class="flow"><div><span>8字前後</span><i il="…"></i></div><div><span>…</span><i il="…"></i><i ar></i><i il="…"></i></div><div><span>…</span><i il="…"></i></div></section>
<section class="sum"><div><h3>目的</h3><p>…</p></div><div><h3>方法</h3><p>…</p></div><div><h3>結果</h3><p>…</p></div></section>
<section class="charm"><h2>どこが魅力か</h2><ul><li><i il="…"></i><h3>20字以内</h3><p>70字</p></li>(3つ)</ul></section>
<section class="cells"><article class="cell kadai"><i il="target"></i><h3>課題と新しさ</h3><p>…</p></article><article class="cell genkai"><i il="shadow"></i><h3>限界と残された課題</h3><p>…</p></article><article class="cell q"><i il="ask"></i><h3>先生への質問案</h3><p>…</p></article><article class="cell kiso"><i il="…"></i><h3>今日の基礎知識:…</h3><p>…</p></article><article class="cell hint"><i il="idea"></i><h3>考えるヒント:次に何を試せるか</h3><p>…</p></article></section>
<p class="refs">読んだ範囲と補足資料のURL</p>

<!--PAGE 2-->
<section class="bigs"><h2>今日の3大ニュース</h2><div class="g"><article class="big"><h3>見出し(30字以内)</h3><p class="bd"><i il="…"></i>…</p><div class="why"><b>なぜ重要か</b><p>…</p></div><p class="src">…</p></article>(3つ)</div></section>
<section class="sec world"><h2>世界情勢と経済</h2><div class="items"><article class="item"><i il="…"></i><h3>…</h3><p>…</p><p class="c">…</p><p class="src">…</p></article>
<article class="item sched"><i il="cal"></i><h3>これからの日程</h3><table><tr><th>1/4</th><td>…</td></tr></table></article></div></section>

<!--PAGE 3-->
<section class="sec jp"><h2>日本の主要ニュース</h2><div class="items">…</div></section>
<section class="sec eco"><h2>日本の経済情勢</h2><div class="ecow"><div class="idx"><div class="up"><h3>日経平均(12/30終値)</h3><p class="num">61,060.46</p><p class="df">▲ +304.65(+0.50%)</p></div>(3つ。下落は class="dn" と ▼、不明は class="")</div><div class="ecog"><table><tr><th>日付</th><th>日経平均</th><th>前日比</th></tr><tr><td>12/30(水)</td><td>61,060.46</td><td class="up">▲ +304.65</td></tr></table><article class="item"><h3>背景解説</h3><p>…</p><p class="c">…</p></article></div></div></section>
<section class="sec numb"><h2>数字で見る1枚</h2><div class="n3"><article class="item"><i il="number"></i><h3>…</h3><p>…</p><p class="c">…</p><p class="src">…</p></article><chart …></chart><chart …></chart></div></section>

<!--PAGE 4-->
<section class="sec ai"><h2>AIニュース</h2><div class="items">…</div></section>
<section class="sec semi"><h2>半導体・電気電子</h2><div class="items">…</div></section>
<section class="sec spc"><h2>宇宙開発ニュース</h2><div class="items">…</div></section>

<!--PAGE 5-->
<section class="sec base"><h2>野球(DeNA)</h2><div class="two"><article class="item">…</article><div><table>…</table><p class="note">…</p></div></div></section>
<section class="sec mus"><h2>音楽</h2><article class="item">…</article></section>
<div class="duo"><section class="sec nf"><h2>Netflixおすすめ1選</h2><article class="item">…</article></section><section class="sec tr"><h2>お得な旅行情報</h2><article class="item">…</article></section></div>
<section class="sec voc"><h2>今日の英単語3つ</h2><div class="n3"><article class="wd"><i il="…"></i><h3>autonomous</h3><p class="mean">形容詞 <b>自律的な</b></p><p>例文(単語を<b>で囲む)</p><p class="ja">和訳</p><p class="mr"><b>仲間の語</b> …<br><b>よく出る形</b> …</p><p class="src">1ページ 論文の要旨から</p></article>(3つ)</div></section>
```
日曜の1ページ目(復習)は、`lead` の `ttl` を「今週の論文をふり返る」、`url` の行をなしにし、`flow` から後を次に替える。
```html
<section class="rev"><article class="item"><i il="…"></i><h3>論文名(短く)</h3><p>30秒で説明する文</p><p class="src">URL</p></article>(本数分)</section>
<section class="qa"><h3>論文どうしのつながり</h3><p>…</p></section>
<section class="qa"><h2>想定問答</h2><div class="n3"><article class="item"><h3>質問</h3><p>解答例</p></article>(3つ)</div></section>
```

## イラスト一覧(名前=意味)
- **いろいろ** moonland=月着陸機、chip=半導体チップ、drone=ドローン、target=目標・精度、shadow=影・照明、ask=質問、idea=ひらめき、pinhole=ピンホールカメラ、phone=電話会談、talk=対話、capitol=米議会、law=法律と半導体、cal=日程、snow=雪・荒天、yen=税金、basket=食料品、podium=記者会見、pig=給与・貯金、steal=コード流出、inspect=端末の確認、swap=チップの置き換え、read=読み方・学び、fab=製造装置、bars=数の比較、fork=選択肢、plant=工場、bat=バットと球、stage=ステージ、gavel=法廷・判決、fly=飛行機、wait=発表待ち、nikkei=株価と節目の線、truce=期限つきの停戦、council=国連・会議
- **経済・お金** stockup=株価が上昇、stockdown=株価が下落、rate=金利・日銀、fx=為替、price=値上げ・物価、budget=予算・財政、merge=企業の統合、ceo=社長・人事、report=決算・報告書、trade=貿易・関税
- **政治・社会** diet=国会・法案、vote=選挙・採決、court=裁判・判決、defense=防衛・安全保障、summit=首脳会談、ship=海峡・タンカー、quake=地震、typhoon=台風・大雨、heat=暑さ・寒さ、train=鉄道・交通、power=電気料金・電力、health=医療・健康
- **AI・半導体** newmodel=新しいAIモデル、airule=AIの規制、imagegen=画像生成、voice=音声・動画AI、datacenter=データセンター、crypto=暗号・セキュリティ、wafer=ウエハー・SiC、circuit=電気回路・インバータ、expo=展示会・発表
- **宇宙開発** rocket=ロケット打ち上げ、satellite=人工衛星、earth=地球観測、planet=惑星探査、rover=探査車・ローバ、telescope=天文・望遠鏡、astronaut=宇宙飛行士
- **論文ページ** hop=小天体を跳ねるロボット、radiation=放射線と半導体、sar=レーダ観測(SAR)、leg=着陸脚の制御、neuro=脳型センサ・AI、slam=自己位置推定・地図
- **趣味・その他** contract=契約更改、stadium=球場・試合、glove=補強・移籍、guitar=新曲・バンド、ticket=ライブ・チケット、film=映画全般、mystery=ミステリー、love=恋愛・人間ドラマ、horror=ホラー、suitcase=旅行全般、onsen=温泉・宿、word=今日の英単語、number=数字で見る1枚、none=該当なし・更新なし
- **経済・会社** oil=原油、gdp=景気・GDP、ipo=上場、invest=投資・出資、crash=暴落・信用不安、quit=辞任・退任、store=小売・買い物、job=仕事・雇用、house=住宅・不動産、tour=観光・消費、bankcard=支払い・キャッシュレス、closed=休場・お休み
- **政治・国際** dove=停戦・和平、conflict=衝突・攻撃、exchange=捕虜・人の交換、sanction=制裁・禁止、flag=政府・外交、whitehouse=ホワイトハウス、protest=抗議・住民運動、seats=議席・定数、aid=支援・給付、sub=海上防衛・潜水艦、memorial=追悼、map=地域・アジア
- **社会・暮らし** fire=火災、police=事件・警察、car=自動車、ev=電気自動車、school=教育・学校、research=大学・研究、baby=人口・子育て、senior=高齢化・年金、rice=米・農業、meal=食・外食、bear=動物・クマ、virus=感染症、hospital=病院、plane2=空港・運航、bus=バス・道路、newyear=正月・行事、sun=晴れ・天気、rain=雨、water=水・環境、award=受賞・記録
- **AI・IT** chat=対話AI、agent=AIエージェント、gpu=GPU・計算力、cloud=クラウド、code=プログラミング、check=検算・確認、summary=要約、csv=表・データ、interview=面接・練習、pen=文章・添削、translate=翻訳・外国語、game=ゲーム、robot=ロボット、phone5=スマホ・通信
- **半導体・電気** memory=メモリ、litho=露光・微細化、probe=検査・計測、battery=電池、solar=太陽光、motor=モータ、transistor=トランジスタ、optical=光通信、subsidy=補助金・支援策、nuclear=発電所
- **宇宙・論文** iss=宇宙ステーション、pad=発射台、capsule=カプセル帰還、moonbase=月面基地、mars=火星、debris=宇宙ごみ、startrack=恒星センサ・星座、gyro=姿勢制御、airbag=エアバッグ着陸、pathplan=経路計画、optim=最適化、kalman=推定・フィルタ、fpga=FPGA・高速処理、ion=イオンエンジン、lava=地下・溶岩洞、gps=測位・GPS
- **野球・音楽・映像** trophy=優勝・日本一、score=試合結果、pitcher=投手・先発、draft=ドラフト・新人、train2=練習・キャンプ、fan=ファンイベント、soccer=サッカー・他競技、medal=五輪・大会、album=アルバム・配信、tv=テレビ出演、fes=野外フェス、idol=アイドル、action=アクション、spy=スパイ・犯罪、sf=SF・近未来、history=歴史・宮廷、anime=アニメ、comedy=コメディ、medical=医療ドラマ、family=家族・動物映画、quizshow=クイズ・バラエティ、docu=ドキュメンタリー
- **旅行・その他** sale=セール・割引、island=島・海、abroad=海外旅行、hotel=ホテル、mountain=山・自然、castle=街歩き・城、shinkansen=新幹線、ramen=ラーメン、camera=写真、coffee=休憩・カフェ、book2=本・読書、clock=時間・締め切り、party=お祝い・記念

「該当なし」のときは none。どうしても合う絵がない話題だけ、`illust.json` に1日2点まで追加してよい。形式は `"名前":{"name":"意味","cat":"分類","vb":"0 0 48 48","svg":"…"}`。クラスは y=黄、t=淡い色、w=白、s=塗りつぶし。線の色と太さは自動。文字、ロゴ、実在の人物、キャラクターは描かない。追加したらこの一覧にも書く。
