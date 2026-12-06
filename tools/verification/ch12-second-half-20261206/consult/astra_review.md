1. 嚴重｜第 9 節「『階層』是一個假設」，Q19｜本次新增。 原句「切線高度 $h_1<h_2$ 時」中的小於號被 HTML 解析成標籤開頭。用 HTML5 解析成稿，這一段的可見文字真的停在「切線高度
$h_1」，後面的包含關係、K-means 對照，以及原有的國籍與性別例子全都消失。請將小於號寫成 &lt; 或在公式中使用 \lt，並以頁面上能讀到完整例子為驗收條件。成稿第 2108 行
(unsupervised_learning.html:2108)

2. 中｜第 8 節 K-means++ 與同名詞彙卡，Q13｜本次新增。 原句「Lab 那一行每次用的是 K-means++ 挑初始群心」後接「每一點被選為下一個群心的機率是
D(xᵢ)²/∑ⱼD(xⱼ)²」，會讓學生把原始演算法當成 Lab 的精確實作。原版的三個機率是 1/222、100/222、121/222，原論文的 8(ln K+2) 期望界也正確。scikit-learn 預設用 greedy
K-means++，每一步依該分布抽數個候選，再留下目標值最低的候選。建議將公式與定理明確標為「原版」，接著用一句說明 Lab
的差異；「以免選到離群值」也宜改為「不固定選最遠點，遠端離群值仍可能被抽中」。成稿第 2056 行 (unsupervised_learning.html:2056) · 詞彙卡 (data/flashcards_zh/ch12.json:167) ·
原論文定理 3.1 (https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf) · scikit-learn 1.6 說明
(https://scikit-learn.org/1.6/modules/generated/sklearn.cluster.KMeans.html)

3. 中｜第 7 節 t-SNE，Q1–3｜既有正文與新增收合衝突。 正文仍寫「只適用於二維或三維的嵌入」，漏掉一維；參數表的「計算條件機率時考慮的近鄰數」也容易讓學生再次以為原始 t-SNE 已經截取 k
個近鄰。建議正文改為「scikit-learn 的 Barnes–Hut 實作支援一至三維嵌入」，參數表改為「perplexity 描述有效鄰居數」。新增收合中的兩個近鄰數確認無誤：原論文取 ⌊3u⌋，scikit-learn
1.6.1 取 min(n-1,⌊3u+1⌋)。稀疏輸入和 PCA 初始化的區別也正確。成稿第 1721 行 (unsupervised_learning.html:1721) · 成稿第 1820 行 (unsupervised_learning.html:1820) · Barnes–Hut
原論文 (https://www.cs.cornell.edu/courses/cs6241/2020sp/readings/vanderMaaten-2014-trees.pdf#page=6) · scikit-learn 1.6.1 原始碼
(https://raw.githubusercontent.com/scikit-learn/scikit-learn/1.6.1/sklearn/manifold/_t_sne.py)

4. 中｜第 8 節群內變異與一維算例，Q8–12｜本次新增。 「右邊的平方和除以 |Cₖ|-1，就是各特徵……的樣本變異數」少了「固定一個特徵」及 |Cₖ|≥2 兩個條件。固定 j 才得到 sₖⱼ²；跨特徵加總得到
的是各變異數之和。單點群的 W(Cₖ)=0，樣本變異數無定義。後面的「目標是 1+1+25+9=36」則換成了按目前指派與目前中心計算的平方距離和。36→12→4 算得正確，但最終兩群的 ISLP 目標 ∑ₖ W(Cₖ)
是 8。建議在算例前定義使用哪個目標，並在結尾用 4 與 8 對照，正好回答學生對兩式的疑問。變異數段落 (unsupervised_learning.html:1963) · 一維算例 (unsupervised_learning.html:1978)

5. 中｜第 9 節 single／complete 算例與新增題庫，Q22–23｜本次新增。 正解寫「single 一群；complete 三群：{0, 1}、{2, 3}、{4}」。群數正確，成員不唯一。 四對相鄰點的距離都等於 1；若先
合併 {1,2}，接著合併 {3,4}，同一高度會切出 {0},{1,2},{3,4}。題目既然只問幾群，正解留「single 一群、complete 三群」即可，正文分組前加「例如」。另將「一棵樹可以給出任何想要的群
數」限定為按合併步數取群；這個例子用 single linkage 水平切樹，就會從五群直接跳成一群。新增題庫 (data/questions_zh/ch12.json:140) · 正文算例 (unsupervised_learning.html:2189) ·
既有切樹說明 (unsupervised_learning.html:2092)

6. 中｜第 8 節選 K 與新增題庫，Q14–15｜本次新增。 收合標題「目標值一定隨 K 下降」省掉了最重要的兩個限定：全域最佳值、單調不增。內文與題庫的「最小值永遠落在最大的 K」還容易被讀成唯
一解；例如資料為 0,0,1,1，K=2,3,4 的最佳值都為 0。建議改為「增加 K 時，全域最佳值不會上升，實際跑出的值可能上升」。Q14 的原理已回答，再補一句「講義 p.67 右圖從 3 群增到 4 群時降
幅仍大，4 群之後曲線明顯變平」，學生就能直接讀懂圖上的箭頭，無須另報估讀數字。選 K 收合 (tools/enrich/unsup_c.py:142) · 題庫解說 (data/questions_zh/ch12.json:183)

7. 中｜第 10 節 HDBSCAN 原 Lab，Q27｜本次新增。 「四次都是兩群，雜訊依序是 28、48、78、96 點」就文中指明的 scikit-learn 重跑而言正確。但收合標為「原 Lab」，下方程式用的是另一套
hdbscan.HDBSCAN。兩套件雖然都讓未指定的 min_samples 跟隨 min_cluster_size，scikit-learn 計入觀測點自己，Lab
套件不計。同一參數直接照抄，學生可能重現不了這四個數字。建議在數字旁標明實作差異，並指出講義 p.85 右下圖用 100，Lab 第四組用 50。兩張圖可以比較趨勢，不能逐點對數字。成稿第 2324
行 (unsupervised_learning.html:2324) · scikit-learn 的兩套實作對照 (https://scikit-learn.org/1.6/modules/generated/sklearn.cluster.HDBSCAN.html)

8. 中｜第 11 節「替分群算 p 值」，Q31｜既有段落。 「這些方法都要先選定虛無模型」把前面的兩種方法混在一起。固定行列總數的 Monte Carlo
檢定需要虛無模型，而且文中使用的整體群內誤差檢驗的是整份分群；clusterboot 的一般 bootstrap
是重抽觀測、比較個別群的成員重疊度，得到穩定度，不會直接給出該群的顯著性。建議用這兩句分別收尾，學生才知道「群比隨機情況緊密」和「重抽後仍找得回來」各在回答什麼。成稿第 2494 行
(unsupervised_learning.html:2494) · clusterboot 官方說明 (https://search.r-project.org/CRAN/refmans/fpc/html/clusterboot.html)

9. 中｜第 10 節「DBSCAN 的長處與短處」，Q26｜既有說明仍不完整。 表格寫「對子樣本也大致穩定」及「很有效率，能處理的資料量比大多數分群方法大」。講義 p.83
的子抽樣穩定性帶有重新調整參數的條件：抽掉資料後，同一半徑內的點會變少，原本的核心點可能失去資格。建議正文補回此條件；既有收合再用一句解釋效率來自半徑近鄰查詢，而當半徑太大、幾
乎每點都是鄰居時，scikit-learn 的記憶體需求可達 O(n²)。Q26 問到的譜分群關係，後面的收合已有回答。成稿第 2266 行 (unsupervised_learning.html:2266) · scikit-learn DBSCAN 說明
(https://scikit-learn.org/stable/modules/generated/sklearn.cluster.DBSCAN.html)

10. 輕｜第 8 節 Mini-batch K-means，Q16–17｜本次新增。 「群心一直等於『所有分到它的樣本』的平均」對文中等權重、群心未重設的推導成立，1/Nₖ
更新與半平方距離的梯度步也確認無誤。由於同段引用 scikit-learn 預設值，建議在「一直等於」前加上「各筆等權重、群心未被重新指派時」；scikit-learn
預設允許重新指派計數過低的群心。這兩問的答案藏在「scikit-learn 的分群方法比較圖怎麼讀」，建議在既有收合標題加上「Mini-batch K-means」，不必加元件。成稿第 1927 行
(unsupervised_learning.html:1927) · MiniBatchKMeans 說明 (https://scikit-learn.org/1.6/modules/generated/sklearn.cluster.MiniBatchKMeans.html)

11. 輕｜第 8、9 節，有三處開頭與下文打架。 Q5 的「就不能整群貼同一個標籤」下一句卻容許多數決，宜改為「先保留已有標籤，再決定是否替未標記點貼上多數類別」。Q22 的「為什麼 single 容易
長出一個大群，complete 不會？」宜改問「為什麼 single 容易把相隔很遠的點串成一群？」complete 限制直徑，群仍可有很多點。Q20 的「其他 linkage 不會這樣」則宜直接列出 single、
complete、average 與標準歐氏 Ward，以免和下一句承認 median 也會反轉衝突。半監督學習 (unsupervised_learning.html:1919) · 鏈狀效應 (unsupervised_learning.html:2126) · 反轉
(unsupervised_learning.html:2188)

12. 輕｜詞彙卡導言，來源標示｜本次新增卡片後產生。 「詞彙卡整理本章講義與 ISLP 第 12 章中常用的……專有名詞」會讓學生以為 K-means++、Mini-batch K-means 也是講義正文範圍。建議改為「詞
彙卡涵蓋本章核心術語與收合中的延伸方法」，或在這兩張卡正面標「延伸」。卡片、題庫與三個指定延伸主題目前都位於收合中，位置符合來源規則；未見新增文字不當指稱講義有錯。詞彙卡導言
(unsupervised_learning.html:2615)

其餘確認無誤。 19 項數值檢查重跑全數通過。另依 Lab 資料重算，DBSCAN 四組雜訊數確為 20、107、0、4；scikit-learn HDBSCAN 四組確為 28、48、78、96，雜訊都來自較稀疏的生成群。centroid
反轉題的合併高度確為 2、1.8，正解與解說一致。新增的 5 張詞彙卡、3 題題庫均已出現在成稿，資料內容一致。33 問中，最影響實際閱讀的是 Q19 的段落消失；其餘需補條件或改善位置者如上，未見
另一題整個主題缺漏。

需修改