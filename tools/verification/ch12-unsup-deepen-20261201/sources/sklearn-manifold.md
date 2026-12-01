# 2.2. Manifold learning（scikit-learn 1.9.1 User Guide）
- URL: https://scikit-learn.org/stable/modules/manifold.html
- 講義頁: p.96（附錄 Additional topics，"Manifold learning" 項下，錨文字：網址本身）。另外講義 p.40、p.41、p.49、p.50、p.52 的多句文字實質取自本頁（見下）。
- 抓取狀態: OK。`curl` HTTP 200，頁面標題 "2.2. Manifold learning — scikit-learn 1.9.1 documentation"。讀了 Introduction、Isomap、LLE（開頭與複雜度）、Spectral Embedding、t-SNE 全節、Tips on practical use；MLLE、Hessian、LTSA、MDS 只略讀。另讀 API 頁 `sklearn.manifold.TSNE`（同版本）的參數說明以核對預設值。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）

### 概論
- "Manifold learning is an approach to non-linear dimensionality reduction. Algorithms for this task are based on the idea that the dimensionality of many data sets is only artificially high."
- "Manifold Learning can be thought of as an attempt to generalize linear frameworks like PCA to be sensitive to non-linear structure in data."
- 方法清單：Isomap、LLE、Modified LLE、Hessian Eigenmapping、Spectral Embedding、LTSA、MDS、t-SNE。
- Isomap："seeks a lower-dimensional embedding which maintains geodesic distances between all points"；三階段：近鄰搜尋 $O[D\log(k)N\log N]$、最短路徑（Dijkstra $O[N^2(k+\log N)]$ 或 Floyd–Warshall $O[N^3]$）、部分特徵分解 $O[dN^2]$。
- LLE："a series of local Principal Component Analyses which are globally compared to find the best non-linear embedding"。
- Spectral Embedding：sklearn 實作 Laplacian Eigenmaps；"points close to each other on the manifold are mapped close to each other in the low dimensional space, preserving local distances"；$L=D-A$ 或 $L=D^{-1/2}(D-A)D^{-1/2}$。

### t-SNE 節（原句多被講義採用）
- "t-SNE converts affinities of data points to probabilities … This allows t-SNE to be particularly sensitive to local structure and has a few other advantages over existing techniques: Revealing the structure at many scales on a single map; Revealing data that lie in multiple, different, manifolds or clusters; Reducing the tendency to crowd points together at the center."
- "While Isomap, LLE and variants are best suited to unfold a single continuous low dimensional manifold, t-SNE will focus on the local structure of the data and will tend to extract clustered local groups of samples"。
- KL 非凸："multiple restarts with different initializations will end up in local minima … it is sometimes useful to try different seeds and select the embedding with the lowest KL divergence"。
- 缺點："computationally expensive"；"The Barnes-Hut t-SNE method is limited to two or three dimensional embeddings"；隨機性；"Global structure is not explicitly preserved. This problem is mitigated by initializing points with PCA (using init='pca')."
- 五個最佳化參數：perplexity、early exaggeration factor、learning rate、maximum number of iterations、angle。
- Perplexity："defined as $k=2^{(S)}$ where S is the Shannon entropy of the conditional probability distribution. The perplexity of a k-sided die is k, so that k is effectively the number of nearest neighbors t-SNE considers"；"As dataset sizes get larger more points will be required … larger perplexities may be required. Similarly noisier datasets will require larger perplexity values"。
- Early exaggeration："During early exaggeration the joint probabilities in the original space will be artificially increased by multiplication with a given factor. Larger factors result in larger gaps between natural clusters in the data. If the factor is too high, the KL divergence could increase during this phase. Usually it does not have to be tuned."
- Learning rate："If it is too low gradient descent will get stuck in a bad local minimum. If it is too high the KL divergence will increase during optimization. A heuristic suggested in Belkina et al. (2019) is to set the learning rate to the sample size divided by the early exaggeration factor. We implement this heuristic as learning_rate='auto' argument."
- Angle："Larger angles imply that we can approximate larger regions by a single point, leading to better speed but less accurate results."
- Barnes-Hut：梯度計算 $O[dN\log N]$，exact 為 $O[dN^2]$；"The Barnes-Hut implementation only works when the target dimensionality is 3 or less"；"Barnes-Hut only works with dense input data"；BH 可處理數十萬點，exact 只能處理數千點。
- 提醒："failing to visualize well separated homogeneously labeled groups with t-SNE in 2D does not necessarily imply that the data cannot be correctly classified by a supervised model"。

### Tips on practical use
- "Make sure the same scale is used over all features. Because manifold learning methods are based on a nearest-neighbor search, the algorithm may perform poorly otherwise."（建議 StandardScaler）
- 用重建誤差選輸出維度；"noisy data can 'short-circuit' the manifold, in essence acting as a bridge between parts of the manifold that would otherwise be well-separated"。

### TSNE API 預設（同版本 API 頁）
- `TSNE(n_components=2, perplexity=30.0, early_exaggeration=12.0, learning_rate='auto', max_iter=1000, init='pca', method='barnes_hut', angle=0.5, …)`。
- learning_rate：通常在 [10, 1000]；"many other t-SNE implementations (bhtsne, FIt-SNE, openTSNE, etc.) use a definition of learning_rate that is 4 times smaller than ours. So our learning_rate=200 corresponds to learning_rate=800 in those other implementations. The 'auto' option sets the learning_rate to max(N / early_exaggeration / 4, 50)"；1.2 版起預設改為 'auto'。
- init："PCA initialization … is usually more globally stable than random initialization"；1.2 版起預設改為 'pca'。
- perplexity："Consider selecting a value between 5 and 50 … The perplexity must be less than the number of samples."
- angle："not very sensitive to changes in this parameter in the range of 0.2 - 0.8"。
- 建議先用 PCA（或 TruncatedSVD）降到約 50 維。

## 對教學頁面有用的點
- **講義來源追溯**：p.40／p.50 "Make sure the same scale is used over all features…"（Tips 節）、p.41 第 3–4 點（"particularly sensitive to local structure … structure at many scales"、"global structure is not explicitly preserved"）、p.49–p.50 五個參數的描述、p.52 "mitigated by initializing points with PCA (using init='pca')"，都幾乎逐字取自本頁。頁面改寫時可直接標 sklearn User Guide。
- **講義 p.53 的 BH 維度限制應改為「≤ 3」**：本頁原文 "only works when the target dimensionality is 3 or less"，講義寫 "smaller than 3"。"dense dataset" 一詞指輸入須為 dense 矩陣（sparse 只能用 exact 或先降維），講義措辭可能被誤讀成「資料要密集」。
- **講義 p.53 "O(Mn²)" 與本頁 $O[dN^2]$ 一致**（M、d 為輸出維度）。
- **學習率慣例**：講義 p.50 的 heuristic 在 sklearn 實際是 $\max(N/\alpha/4,50)$，因為 sklearn 的梯度含 4。頁面若給 sklearn 範例，數字要對應 sklearn 的定義。
- 「群在 2D t-SNE 不分開 ≠ 不可分類」這句可放在「t-SNE 不是分類能力檢驗」的提醒中。
- sklearn 現行預設（perplexity 30、early_exaggeration 12、init='pca'、learning_rate='auto'、max_iter 1000）可作為頁面 Python 範例的依據；注意 `n_iter` 已改名 `max_iter`（1.5 版）。
