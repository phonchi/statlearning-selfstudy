第 12 章成稿審查意見（依嚴重度排序）
整體結構完整、頁序對齊講義、verify_unsup.log（44/44）與兩組元件演算法核對皆通過，且頁面上未出現「指稱講義有錯」的字句。以下列出仍須修訂之項目：
──────
嚴重

1. 【嚴重 · 數學敘述寫反】manifold 正文（unsup_b.py L253–254）
• 原句：「對稱化還有一個好處：即使 xᵢ 是離群點、p_{j|i} 都很小，∑ⱼ pᵢⱼ > 1/(2n)，每一點對目標都有一定的貢獻，它的位置仍會被好好決定。」
• 問題：條件機率 p_{j|i} 逐列正規化且 σᵢ 依 perplexity 調整，無論 xᵢ 是不是離群點，恆有 ∑{j≠i} p{j|i} = 1，並不會「都很小」。對離群點 xᵢ 真正很小的是其他點把它挑為鄰居的機率
p_{i|j}；正是因為 p_{j|i} 那一列總和保證為 1，對稱化 pᵢⱼ = (p_{j|i} + p_{i|j})/(2n) 才保證 ∑ⱼ pᵢⱼ = 1/(2n) (1 + ∑ⱼ p_{i|j}) ≥ 1/(2n)（有限距離下嚴格大於）。原句因果寫反。
• 建議改法：改為「即使 xᵢ 是離群點、其他點挑中它的機率 p_{i|j} 都很小，由於 ∑ⱼ p_{j|i} = 1，對稱化後仍有 ∑ⱼ pᵢⱼ > 1/(2n)，每一點對目標都有基本貢獻，位置仍會被決定。」
2. 【嚴重 · 互動元件飽和失效】manifold 新元件 w07fx（unsup_b.py L330、L521、L549–555）
• 原句：「先在第 0 步把 α 從 12 拉到 1 再拉回來：只有綠箭頭會變長變短，紅箭頭不動。」／JS：const k = 55 / ref; ... if (L > 150) { ... cut = true; }
• 問題：以預設點 i=0、第 0 步驗證，ref 取自 α = 1 時的最大力，使 k = 55/ref 讓紅箭頭固定為 55 px，但 α = 1 時綠箭頭已達 52.8 px；當 α 拉到 3 時綠箭頭便達 158.4 px 撞上 150
px 上限被截短（α = 4 時橘箭頭 161.0 px 也撞頂）。結果在 α = 3 ∼ 12（佔滑桿八成以上區間），綠箭頭與橘箭頭完全凍在 150 px
不動且重疊，直接違反正文的操作指引；且截短後轉為虛線（stroke-dasharray: 5 3），元件圖說「三支箭頭」卻完全未說明虛線代表截短。此外，因 f1 計算時帶入 w07fxH，k = 55 / ref
會把步長 h 抵銷，導致切換步長 1／2／5／10 時畫面上的三支箭頭長度毫無變化。
• 建議改法：改以 α = 12（或以基準 h = 5 固定參考量）決定縮放基準，例如將 k 改約為 12 / ref（使 α = 1 時紅、綠箭頭約 12 px，α = 12 時綠箭頭平順拉長到約 145 px
而不撞頂），並只在極端點才觸發上限截短，同時在「三支箭頭」卡片加一句說明「過長時以虛線截短」。
3. 【嚴重 · 違反來源規則與定案】exercises 正文（unsupervised_learning.html exercises 節）
• 原句：「需要完整解答時，可查閱下面2個站。🔗 ISLP 解答（Mohamed-Badry） 🔗 ESL 解答（YuhangZhou88）」
• 問題：兩個非講義／非官方的第三方外部連結仍留在 exercises 正文（<div class="sol-links">），違反來源規則（其他來源只放收合或不放）與 synthesis.md 第 1
節「練習區的第三方解答連結移入收合」的定案。
• 建議改法：將這兩個第三方解答連結移入 <details> 收合框中（或在 unsup_deepen.py 包進該節的收合）。
4. 【嚴重 · 題庫數學記號未轉譯】bankquiz 第 6 題（data/questions_zh/ch12.json L89）
• 原句：「若某點的條件鄰居機率剛好平均分在 8 個點上、其餘為 0，它的 perplexity 2^{H(Pᵢ)} 是多少？」
• 問題：題庫採純文字／HTML（不經 MathJax $ 解析），題幹卻直接寫了原始 LaTeX 語法 2^{H(Pᵢ)}，建置後的 unsupervised_learning.html 直接呈現字面上的大括號與脫字號。
• 建議改法：改為 HTML 上標 2<sup>H(Pᵢ)</sup>（與其他章題庫如 ch4.json 的 e<sup>−0.5</sup> 一致），或改寫為「它的 perplexity（2 的 H(Pᵢ) 次方）是多少？」。
──────
中

5. 【中 · 違反英文去留契約】prologue 收合（unsup_a.py L89）與 manifold 收合（unsup_b.py L408）
• 原句：prologue：「講義引用 Geoffrey Hinton："The brain has about 10¹⁴ synapses and we only live for about 10⁹ seconds. So we have a lot more parameters than data. This
motivates the idea that we must do a lot of unsupervised learning." 意思是：……」／manifold：「文件自承這個做法 "somewhat controversial"」
• 問題：違反 STYLE_CONTRACT.md §6「講義與課本的英文敘述一律用中文轉述，不保留英文原句；達到一個句子或子句長度的英文敘述一律翻成中文」。
• 建議改法：刪除英文原句，直接以中文轉述 Hinton 的話（保留 10¹⁴ 與 10⁹ 數字）；manifold 的 "somewhat controversial" 改為「在學界仍有爭議」。
6. 【中 · 數學條件不精確】density 收合（unsup_c.py L371）
• 原句：「minPts 取 2 時，DBSCAN 的群等於 single linkage 樹在高度 ε 切下去的結果。」
• 問題：在 minPts = 2（含自身）下，與所有其他點距離皆大於 ε 的孤立點鄰域僅有 1 點（小於 2），DBSCAN 會將其標為雜訊（-1），而 single linkage 在高度 ε
切割會將每個孤立點各自留成單點群。兩者只有在「大小 ≥ 2 的非單點群」上完全對應（若要連單點群都完全等價，需取 minPts = 1）。
• 建議改法：改為「minPts 取 2 時，DBSCAN 找出的非單點群（大小 ≥ 2）與 single linkage 樹在高度 ε 切出的結果相同，差別在單點會被 DBSCAN 標成雜訊。」
7. 【中 · 正文夾帶非講義／非 Lab 內容】density 正文（unsup_c.py L343–344）
• 原句：「實作裡還有 min_samples，決定估計局部密度時看第幾個近鄰（scikit-learn 預設與 min_cluster_size 相同）；它愈大，判定雜訊愈保守。」
• 問題：講義 p.84–85 只提 min_cluster_size，課程 Lab（儲存格 147–149）用的是外部 hdbscan 套件而非 sklearn.cluster.HDBSCAN，也未介紹
min_samples。依來源規則，這句不應放在正文。
• 建議改法：移入同節收合 w07-detail-density（並可順帶說明外部 hdbscan 與 scikit-learn 實作的差異，這在舊版曾有提醒）。
8. 【中 · 矩陣維度前提未交代】scaling 正文（unsup_a.py L422–424）
• 原句：「實務上通常直接對資料矩陣做奇異值分解（SVD）X = UDVᵀ。代進去：


XᵀX   VDUᵀUDVᵀ       D²
S = ─── = ──────── = V  ────  Vᵀ = VΛVᵀ,
n       n           n
」
• 問題：完整 SVD 中 D ∈ ℝ^{n×p} 一般不是方陣，轉置後應為 V(DᵀD)Vᵀ；寫成 D² 僅在 n ≥ p 的薄 SVD（D 為 p × p 對角矩陣）才合法。
• 建議改法：補一句前提，如「取精簡 SVD（n ≥ p 時 D 為 p × p 對角矩陣；一般情形 D² 寫作 DᵀD）」。
9. 【中 · 收合內容高度重複】density 收合（unsup_c.py L375–381 與沿用的 w07-detail-density-lab）
• 原句：w07-detail-hdbscan-lab：「讀圖時同時看哪些點被留在群裡、哪些被標成雜訊（黑色），不要只比群數。」緊接著 w07-detail-density-lab 末段：「後續 Lab 在不同密度資料上變更
eps／min_samples，再比較 HDBSCAN 的 min_cluster_size。讀圖時同時看哪些點被保留、哪些點標成雜訊，不能只比較群數。」且該收合中段完整重複 practical 收合 w07-detail-cluster-
metrics 已寫過的 ARI 與輪廓係數公式 sᵢ = (bᵢ - aᵢ)/ max(aᵢ, bᵢ)。
• 建議改法：將 w07-detail-density-lab 與 w07-detail-hdbscan-lab 整併為單一「原 Lab：DBSCAN 與 HDBSCAN」收合，刪除重複的 HDBSCAN 結尾句與輪廓係數重寫（改連向 practical
的評估指標收合）。
10. 【中 · 題庫與正文測驗重複且漏考 HDBSCAN】bankquiz 第 8 題（data/questions_zh/ch12.json L123）vs density 的 qDb（unsup_c.py L348）
• 原句：qDb：「minPts = 4（含自身）。A 的 ε 圓裡有 5 點；B 的圓裡只有 2 點，但 B 落在 A 的圓裡；C 的圓裡只有它自己。三點分別是什麼？」／題庫第 8 題：「minPts =
4（含自己）。A 的 ε 鄰域內有 5 點；B 的鄰域內只有 2 點，但 B 落在 A 的鄰域內；C 的鄰域內只有自己。三點分別是？」
• 問題：兩題條件、數字、選項結構幾乎逐字相同，且未落實 synthesis.md 第 5 節要求第 8 題涵蓋「HDBSCAN 的動機」（目前整份 8 題題庫完全未考 HDBSCAN）。
• 建議改法：保留 qDb 考三種點判定，將題庫第 8 題改考「DBSCAN 面對不同密度群的困難與 HDBSCAN 改用密度階層／min_cluster_size 的動機」（或考邊界點不往外擴張與走訪順序依賴）。
11. 【中 · 舊詞彙卡與新版正文矛盾】cards（data/flashcards_zh/ch12.json L95–96）
• 原句：第 24 張卡「連結方式（Linkage）」：「四種常見的是 complete（取最大）、single（取最小）、average（取平均）、centroid（比兩群心的距離）。」
• 問題：新版 hclust 正文與速查表已改為五種 linkage（含 Ward），且新增了第 36 張「Ward 連結」卡，舊卡仍稱「四種常見」造成前後矛盾（違反 STYLE_CONTRACT.md §9.
2「同一概念的正文、自測回饋、詞彙卡、題庫必須同步修訂」）。
• 建議改法：將第 24 張卡更新為五種（補入 Ward：合併後群內平方和增加量最少）。
12. 【中 · 元件讀數標示易誤解】manifold 新元件 w07fx（unsup_b.py L560、L571）
• 原句：階段：early exaggeration（第 1／50 步）（此時 步數 為 0）；箭頭放大倍率：× 30939.7 px
• 問題：(1) 還沒開始迭代時，步數 顯示 0、標題寫「第 0 步」，階段 卻寫「第 1／50 步」，會讓學生以為已跑 1 步；(2) k 的單位其實是「像素／座標單位」，而在第 0 步畫布已放大到
12480 px／座標單位，k=30939.7 相對畫布其實只放大約 2.5 倍，印成「箭頭放大倍率 × 30939.7 px」極易誤導。
• 建議改法：第 0 步階段改寫為「early exaggeration（0／50 步）」或「early exaggeration（前 50 步）」；倍率欄改為「箭頭相對畫布倍率」並顯示 × (k / ppu)（例如 × 2.
5），單位與直覺就完全一致。

──────
輕

13. 【輕 · 術語與用語未統一】全章多處
• 原句：kmeans 收合 L129「常態分配」、正文多處「分布」（10 處）vs STYLE_CONTRACT.md §6 術語表與詞彙卡「分佈」；pve 收合 L357–359「偏誤」（4 處）vs 術語表「偏差」；hclust
收合 L251「64 個畫素」vs pca 收合 L170–171「像素」（4 處）；manifold 正文 L253「離群點」vs 全頁其餘處「離群值」（13 處）。
• 建議改法：全章與詞彙卡統一為 分佈（或統一 分布 並對齊詞卡）、偏差、像素、離群值（DBSCAN 專用名詞維持「雜訊點」）。
14. 【輕 · 未啟用死碼與潛在重複 id】manifold（unsup_b.py L179–182）
• 原句：unsup_b.py 定義了 dim_detail = detail("w07-detail-intrinsic-dim", ...)，卻未放進 L417–421 的 return 中（該 id 已由 unsup_a.py L169 在 pca 使用）。
• 建議改法：確認內在維度收合留在 pca（對齊講義 p.7），刪除 unsup_b.py 未使用的 dim_detail，避免日後誤串接導致重複 id。
15. 【輕 · 初始化機率條件可更明確】kmeans 收合（unsup_c.py L79）
• 原句：「隨機初始化時，K 個中心剛好各落在不同真實群的機率約為 K!/Kᴷ」
• 問題：這是「隨機抽 K 個點當初始群心」（且各群樣本數相近）時的機率，與正文演算法 12.2 步驟 1（隨機替每個點分派群號再算平均）是不同初始化方式。
• 建議改法：改為「若以隨機挑選 K 個點當初始群心，在各群大小相近時，它們剛好各落入不同真實群的機率約為 K!/Kᴷ」。
16. 【輕 · Provenance 含內部驗證語氣】density 元件（unsup_c.py L321–322）
• 原句：「核心點與群的判定已用 scikit-learn DBSCAN 核對。」
• 問題：依 STYLE_CONTRACT.md §13，對值／核對紀錄不宜放學生可見文字。
• 建議改法：刪去後半句，保留「本站構造的 37 點示意資料（兩個密盤、兩個橋點、原點、一個稀疏群、兩個孤點）。」
17. 【輕 · 頂部公式列與速查總表漏列新重點】tools/pages.py 與 reference（unsup_c.py L518–535）
• 原句：頂部公式列仍為「PCA｜負荷量與得分｜PVE｜Scree plot｜Biplot｜矩陣補全｜K-means｜階層式分群｜Dendrogram」；w07-detail-reference 頂部比較表只有 PCA、K-
means、階層式分群、DBSCAN 四欄。
• 建議改法：頂部公式列補上 t-SNE 與 DBSCAN／HDBSCAN；速查比較表補上 t-SNE 一欄，與下方已補齊的 t-SNE 公式對齊。
18. 【輕 · 少量細節遺漏】manifold（unsup_b.py L281–286）與 practical
• 說明：(1) manifold 演算法框步驟 2 直接使用 qᵢⱼ^{(t)} 卻未在框內補一行 qᵢⱼ^{(t)} = (1 + ‖yᵢ^{(t)} - yⱼ^{(t)}‖²)⁻¹/Z^{(t)}，建議補上使演算法框自足；(2) Lab 儲存格
132–136（相關係數距離需至少 3 個特徵、fastcluster）與儲存格 78–79／96–99（openTSNE、PHATE）目前完全未在收合中點出，可視篇幅於 practical 與 manifold 收合各補 1–2 句。
19. 【輕 · 詞彙卡公式括號與譯名】cards（data/flashcards_zh/ch12.json L127–128）
• 原句：「Rayleigh Quotient：對稱矩陣 S 與非零向量 v 的比值 vᵀSv／vᵀv。」
• 建議改法：分母補括號寫成 vᵀSv／(vᵀv) 避免運算優先序歧義；標題可視全站習慣改為「瑞利商（Rayleigh Quotient）」。

──────
總結：需修改