# 論文の在庫

上から順に使う。使ったら行頭の [ ] を [x] にして日付を書く。各担当の未使用が2本以下になったら、時間のある日に探して足す(題名、URL、要点を自分の言葉で3行以内)。
「要点」は下調べのメモなので、紙面を書く前にURLをWebFetchで開いて確かめる。開けない日は、このメモの範囲だけで書き、読んだ範囲を「要旨のみ」とする。

## 福田
- [x] 2026-12-31 高精度月着陸のためのクレータで構成する線分情報を用いた位置推定手法とその評価 https://doi.org/10.2322/astj.JSASS-D-17-00012
- [x] 2026-12-31 SLIM画像照合航法のクレータマップ(石田貴行、福田盛介ほか8名、航空宇宙技術24巻、2025年) https://www.jstage.jst.go.jp/article/astj/24/SLIM/24_JSASS-D-24-00048/_article/-char/ja (DOI 10.2322/astj.24.s113)
  要点: 照合の「お手本」になる地図をどう作るか。複数の月周回衛星の地形データから標高と反射率の地図を作成。着陸時に7領域で計14回の照合を実施。衛星画像と比べてクレータの再現性を評価し、実際の着陸画像とも比較した。
- [x] 2027-01-02 小型月着陸実証機SLIMの開発と運用結果(坂井真一郎、福田盛介ほか、航空宇宙技術24巻、2025年) https://doi.org/10.2322/astj.24.s3
  要点: プロジェクト全体の総説。要旨は未読。要旨ページを開いて確かめる。
- [ ] 画像航法および自律誘導制御によるピンポイント月着陸(植田聡史、福田盛介ほか、第18回宇宙科学シンポジウム、2018年) https://jaxa.repo.nii.ac.jp/record/8288/files/SA6000118113.pdf (全文)
  要点: 軌道、誘導、画像照合、障害物検知の全体像。動力降下は軽い計算の多項式誘導則で誤差を補正。クレータは主成分分析の第一主成分との相関で検出し、線分や三角形の位置関係で照合。推力85・100・105%の軌道を比較。初期速度±50m/sの違いは慣性飛行の時間を-13.56秒、+6.93秒と変えて吸収。画像航法の誤差の数値は本文にない。
- [ ] SLIM画像航法の開発進捗報告(石田貴行、福田盛介ほか、第16回宇宙科学シンポジウム、2016年) https://jaxa.repo.nii.ac.jp/record/8767/files/SA6000046134.pdf (全文)
  要点: クレータ抽出(主成分分析)と、三角形を進化的計算で照合する方法。「かぐや」の地形から作ったCGを地図に使う。C言語からFPGAに実装して回路規模と速度を評価する環境を整備。具体的な数値結果は示されていない。
- [ ] 月小型実験機SLIMの画像航法(福田盛介、小林大輔ほか、スペース・エンジニアリング・コンファレンス、2010年) https://www.jstage.jst.go.jp/article/jsmesec/2009.18/0/2009.18_55/_article/-char/ja
  要点: 構想段階の論文。約400kgの小型機。動力降下は地形の画像照合、高度約3.5km以下の垂直降下は影などで障害物を検出して回避。後の実機と比べると面白い。
- [ ] SLIMピンポイント月着陸における誘導航法制御の開発およびフライト結果(伊藤琢博、福田盛介ほか、航空宇宙技術24巻、2025年) https://doi.org/10.2322/astj.24.s103
  要点: 要旨は未読。開いて確かめる。

## 吉光
- [x] 2027-01-01 小惑星探査ロボットMINERVA-IIの運用状況(吉光徹雄、久保田孝、ロボティクス・メカトロニクス講演会、2019年) https://www.jstage.jst.go.jp/article/jsmermd/2019/0/2019_2P1-T01/_article/-char/ja
  要点: はやぶさ2に載せた2台の小型ローバ。2018年9月に高度約50mから小惑星リュウグウへ投下し、自律的な表面探査を始めた。ロボットによる小惑星表面の探査として世界初。補足に2019年の「Hopping performance of asteroid rover MINERVA-II」 https://www.jstage.jst.go.jp/article/jsmemovic/2019.16/0/2019.16_A112/_article/-char/en
- [ ] Operation result of small hopping rover LEV-1 onboard SLIM lunar landing mission(吉光徹雄、大槻真嗣ほか10名、国際宇宙会議IAC-24、2024年) https://iafastro.directory/iac/archive/browse/IAC-24/A3/IP/84476/ (要旨)
  要点: 質量約2.1kgの跳ねるローバ。1つの車輪で姿勢と跳ぶ向きを制御。母機に頼らず自律で動き、地球へ直接送信。107分間動作し、7回の跳躍を確認。世界初の月面アマチュア無線局。
- [ ] 次世代小天体探査ローバにおける移動メカニズム(吉光徹雄ほか5名、ロボティクス・メカトロニクス講演会、2012年) https://www.jstage.jst.go.jp/article/jsmermd/2012/0/2012__1A2-L11_1/_article/-char/ja (DOI 10.1299/jsmermd.2012._1A2-L11_1)
  要点: はやぶさ2用ローバの跳躍機構。初代ミネルバの考え方を受け継ぎ、行き先の表面環境が違うためアクチュエータの構成を変えて新しく設計した。
- [ ] 気球を用いた距離測定実験の提案(吉光徹雄、冨木敦、久保田孝、発表年は記載を確認できず) https://jaxa.repo.nii.ac.jp/record/18480/files/SA6000044006.pdf (全文)
  要点: ローバの位置を知るため、母船との電波の往復時間から距離を測る。データ通信のすき間に符号を送り、返ってきた符号との位相差から時間を求める。MINERVA-II用の小型通信機を気球に載せてGPSの距離と比べる計画。提案段階で実験結果はない。
- [ ] 超小型月面探査ローバの開発(吉川健人、大槻真嗣、吉光徹雄ほか) https://cir.nii.ac.jp/crid/1390285300169731200?lang=en
  要点: SLIMから分離する探査機LEVの開発状況。月面の数m上で放出される。発表年と掲載先はページで確かめる。

## 小林
- [ ] Scaling Trends of Digital Single-Event Effects: A Survey of SEU and SET Parameters and Comparison With Transistor Performance(小林大輔、IEEE Trans. Nuclear Science 68巻2号、2021年) https://doi.org/10.1109/TNS.2020.3044659 全文: https://scispace.com/pdf/scaling-trends-of-digital-single-event-effects-a-survey-of-4m7xdw8ngw.pdf
  要点: 微細化で放射線による誤動作がどう変わったかを、文献の179組のデータで整理した総説。誤動作に必要な電荷は寸法とともに約5桁減り、近年は約0.5fCで下げ止まり。寸法約200nm付近から、一時的なパルスの幅がクロック周期を超えて問題になり始めた。集めた値は補正しておらず、傾向として読むべきとしている。
- [ ] 放射線が電子デバイスに与えるシングルイベント効果(小林大輔、高温エレクトロニクス研究会、2009年) https://jaxa.repo.nii.ac.jp/records/17557
  要点: 初学者向けの解説。接合に流れる過渡電流、デジタル回路の電圧パルス、記憶の反転という順に説明する。要旨ページで確かめる。
- [ ] Understanding the Difference in Soft-Error Sensitivity of Back-Biased Thin-BOX SOI SRAMs to Space and Terrestrial Radiation(C.-H. Chung、小林大輔ほか) https://jaxa.repo.nii.ac.jp/records/46232
  要点: 薄い絶縁膜を持つSOI型メモリで、宇宙と地上の放射線への弱さがなぜ違うか。要旨は未読。
- [ ] Resistance-Based Modeling for Soft Errors in SOI SRAMs Caused by Radiation-Induced Potential Perturbation Under the BOX(小林大輔、廣瀬和之ほか) https://jaxa.repo.nii.ac.jp/records/29948
  要点: 絶縁膜の下の電位の乱れが起こす誤動作を、抵抗を使ったモデルで説明する。要旨は未読。
- [ ] 放射線を使わずにソフトエラー耐性を見分ける研究(小林大輔、科研費20H02217、2020〜2022年度) https://kaken.nii.ac.jp/en/grant/KAKENHI-PROJECT-20H02217
  要点: 論文ではなく研究課題の報告。メモリがデータを保てる最低電圧などの簡単な電気測定から、誤動作の起こりやすさを予測する式を作った。
