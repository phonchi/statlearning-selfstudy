# The art of using t-SNE for single-cell transcriptomics（Kobak & Berens；Nature Communications 10:5416, 2019-11-28）
- URL: https://www.nature.com/articles/s41467-019-13056-x
- 講義頁: p.52（錨文字：「(using init='pca')」，在 "This problem is mitigated by initializing points with PCA (using init='pca')"）
- 抓取狀態: OK。`curl` HTTP 200（open access HTML），全文文字讀過：Abstract、Introduction、Results（global geometry、transcriptomic data、out-of-sample、alignment、large data、UMAP 比較）、Discussion、Methods（loss、optimisation、preprocessing、default parameters、initialisation、multi-scale、learning rate、exaggeration）。圖只讀圖說。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）

### 問題與處方
- 摘要："naive applications often suffer from severe shortcomings, e.g. the global structure of the data is not represented accurately"；處方 "includes PCA initialisation, a high learning rate, and multi-scale similarity kernels; for very large data sets, we additionally use exaggeration and downsampling-based initialisation"。
- 吸引／排斥的白話："all points are repelled from each other; second, each point is attracted to its nearest neighbours"；perplexity "controls the width of the Gaussian kernel … and effectively governs how many of its nearest neighbours each point is attracted to"；實作預設 perplexity 為 30 或 50。
- 預設 t-SNE 的弱點："it often fails to preserve the global geometry of the data. This means that the relative position of clusters on the t-SNE plot is almost arbitrary and depends on random initialisation more than on anything else"；"the larger the data set, the more severe this problem becomes"。

### 評估指標（可借用來談「好」的嵌入）
- KNN：k=10 近鄰保留比例（局部／microscopic）；KNC：k 個最近類中心保留比例（mesoscopic）；CPD：1000 點的成對距離 Spearman 相關（global／macroscopic）。
- 合成資料（15 個 50 維 Gaussian、三大類、n=15,500）：PCA vs 預設 t-SNE —— KNN 0.00 vs 0.13，KNC 1.00 vs 0.23，CPD 0.85 vs 0.51。即 t-SNE 局部好、全域差，PCA 反之。

### 三個改進
- **大 perplexity**：經驗法則取 n 的 1%（合成資料 155、Tasic 資料 238）；KNN 下降、KNC/CPD 上升。最終用 **multi-scale**：perplexity 30 與 n/100 的 $p_{j|i}$ 平均（Methods 式 (11) 近似兩個 Gaussian kernel 之和）。
- **PCA 初始化**："This injects the global structure into the t-SNE embedding which is then preserved during the course of t-SNE optimisation while the algorithm optimises the fine structure"；"KNN did not depend on initialisation, but both KNC and CPD markedly improved"；"PCA initialisation is also convenient because it makes the t-SNE outcome reproducible and not dependent on a random seed"。Methods：前兩個 PC 除以 PC1 標準差再乘 0.0001，"This scaling is important: values used for initialisation should be close to zero, otherwise the algorithm might have problems with convergence"（並致謝 smallvis 的 init 筆記）；固定 PC 正負號以利重現。
- **高 learning rate**："The default learning rate in most t-SNE implementations is η=200 which is not enough for large data sets"；採 ref.15（Belkina et al. opt-SNE）的 $\eta=n/12$（大於 200 時）。Fig. 3：learning rate 只影響 KNN，約在 n/10 飽和；perplexity 控制 KNN 與 KNC 的取捨；PCA 初始化主要改善 CPD。
- **因子 4 的慣例（Methods 原句）**："FIt-SNE (as well as openTSNE) followed the convention of the original and the Barnes-Hut t-SNE implementations and omitted factor 4 in the gradient equation. Some other existing t-SNE implementations such as the one in scikit-learn do include the factor 4. There one would need to use η=n/48 to achieve the same result."

### 大資料（n ≫ 100,000）
- vanilla t-SNE "computationally unfeasible for n ≫ 10,000"；BH "becomes very slow for n ≫ 100,000"；FIt-SNE 1 百萬點、50 維、perplexity 30：四核 29 分鐘。
- 預設參數會讓連續群碎成幾塊；$\eta=n/12$ "prevents cluster fragmentation during the early exaggeration phase and yields a well-converged solution within the default 1000 iterations"。
- 群會「像肥皂泡一樣膨脹相黏」→ 全程用小 exaggeration（1 到約 10，文中用 4）抵消。Methods："While early exaggeration is essentially an optimisation trick, we consider subsequent exaggeration to be a meaningful change of the loss function."
- Downsampling-based initialisation：先在子樣本上做好 t-SNE，再把其餘點放到 k=10 近鄰的位置當初始化。

### 其他
- Out-of-sample：t-SNE 是非參數方法，不建 $f(x)$；可把新點放在 k=10 參考近鄰的中位數位置（並可 bootstrap 估不確定性）。
- 與 UMAP 比較："LargeVis and UMAP use the same attractive forces as t-SNE does, but change the nature of the repulsive forces and use a different, sampling-based approach to optimisation"；FIt-SNE 1.1 比 UMAP 0.3 約快 4 倍（10x Genomics 14 m vs 56 m）；在兩個資料集上 UMAP 三項指標都較低，"in some cases the global structure of UMAP embeddings strongly depended on the random seed"；"UMAP operates on the k-nearest neighbour graph, exactly as t-SNE does, and is therefore not designed to preserve large distances any more than t-SNE"；"its repulsive forces roughly correspond to t-SNE with exaggeration ~4"。
- Methods 的 t-SNE 預設（FIt-SNE，沿用 BH 2014）："1000 iterations with learning rate η=200; momentum 0.5 for the first 250 iterations and 0.8 afterwards; early exaggeration α=12 for the first 250 iterations; initialisation drawn from a Gaussian distribution with standard deviation 0.0001"。
- Methods 寫的 perplexity：$\mathcal P_i=\exp(-\log 2\cdot\sum_{j\ne i}p_{j|i}\log_2 p_{j|i})$（即 $2^{H}$）；"the largest possible perplexity value equal to n−1 corresponding to $\sigma_i^2=\infty$"；"for any given perplexity value $\mathcal P$, all but $\sim\mathcal P$ nearest neighbours of point i will have $p_{j|i}$ very close to zero"。
- 損失拆成吸引＋排斥：$-\sum p_{ij}\log w_{ij}+\log\sum w_{ij}$（式 (7)），第二項 "a repulsive force between any two points i and j, independent of the value of $p_{ij}$"。
- 複雜度：exact $n^2$；BH $O(n\log n)$，約到 n∼100,000；FIt-SNE "lowers computational complexity to O(n)"，"only implemented for 1D and 2D, but not for 3D embeddings"。
- 後處理：t-SNE 結果可以任意旋轉與翻轉，"Caveat: it should not be stretched horizontally or vertically"。

## 對教學頁面有用的點
- 講義 p.52 的 PCA 初始化連到本文是合適的：本文給出「為什麼 PCA 初始化有幫助」（把全域結構注入、之後被保留）與「可重現」兩個理由，並有量化證據（CPD 提升）。頁面可以說：初始化決定群的相對位置，t-SNE 最佳化主要改細部。
- 學習率建議要寫清楚慣例：$\eta=n/12$（12 是 early exaggeration 係數）是在**不含因子 4** 的實作（FIt-SNE、openTSNE、bhtsne）下；sklearn 含因子 4，對應 $n/48$（sklearn `learning_rate='auto'` 即 `max(N/early_exaggeration/4, 50)`）。講義 p.50 只說 "sample size divided by the early exaggeration factor"，沒提這個慣例差。
- 初始化尺度：本文與 FIt-SNE README 都說預設隨機初始化的**標準差** 0.0001；2008 原文 Algorithm 1 寫 $\mathcal N(0,10^{-4}I)$、BH 2014 寫 "variance of $10^{-4}$"（即標準差 0.01）。兩者不同，頁面若寫數字要標出處。
- 「UMAP 保留全域結構比 t-SNE 好」這個常見說法，本文給了反證與保留意見，可放在收合區做平衡。
- 複雜度與 3D 限制（FIt-SNE 只有 1D/2D）可修正講義 p.53 "The flt-tsne or UMAP can be use to give linear scalability" 的寫法：FIt-SNE 是 O(n) 但不支援 3D；UMAP 的漸近複雜度本文未給。
