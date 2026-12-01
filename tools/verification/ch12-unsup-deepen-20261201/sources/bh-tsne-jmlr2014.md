# Accelerating t-SNE using Tree-Based Algorithms（van der Maaten；JMLR 15, 2014）
- URL: https://lvdmaaten.github.io/publications/papers/JMLR_2014.pdf
- 講義頁: p.50（錨文字：「Barnes-Hut t-SNE」，在第 5 點 "Angle (not used in the exact method, but use in the Barnes-Hut t-SNE)"）
- 抓取狀態: OK。`curl` HTTP 200，PDF 25 頁（含參考文獻），`pdftotext` 後讀 §3（t-SNE 定義）、§4（tree-based 演算法）、§5.2 實驗設定、§6 結論；實驗結果圖表只讀文字描述。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）

### §3 t-SNE 定義（本文寫法）
- $p_{j|i}=\frac{\exp(-d(x_i,x_j)^2/2\sigma_i^2)}{\sum_{k\ne i}\exp(-d(x_i,x_k)^2/2\sigma_i^2)}$，$p_{i|i}=0$；$p_{ij}=\frac{p_{j|i}+p_{i|j}}{2N}$。
- $\sigma_i$："set in such a way that the perplexity of the conditional distribution $P_i$ equals a predefined perplexity u. As a result, the optimal value of $\sigma_i$ varies per object: in regions of the data space with a higher data density, $\sigma_i$ tends to be smaller than in regions of the data space with lower density. The optimal value of $\sigma_i$ for each input object can be found using a simple binary search … or using a robust root-finding method"。
- $q_{ij}=\frac{(1+\|y_i-y_j\|^2)^{-1}}{\sum_{k\ne l}(1+\|y_k-y_l\|^2)^{-1}}$，"a normalized Student-t kernel with a single degree of freedom"。
- 重尾的理由："The heavy tails of the normalized Student-t kernel allow dissimilar input objects $x_i$ and $x_j$ to be modeled by low-dimensional counterparts $y_i$ and $y_j$ that are too far apart. This is desirable because it creates more space to accurately model the small pairwise distances (i.e., the local data structure)"。
- KL 不對稱："Due to the asymmetry of the Kullback-Leibler divergence, the objective function focuses on modeling high values of $p_{ij}$ (similar objects) by high values of $q_{ij}$ (nearby points in the embedding space)."
- 梯度 (5)：$\frac{\partial C}{\partial y_i}=4\sum_{j\ne i}(p_{ij}-q_{ij})q_{ij}Z(y_i-y_j)$，"$Z=\sum_{k\ne l}(1+\|y_k-y_l\|^2)^{-1}$"。
- 複雜度："evaluation of the joint distributions P and Q is $O(N^2)$"；標準 t-SNE "limited to data sets with only a few thousand input objects"。

### §4 加速
- 吸引項：只算 $\lfloor 3u\rfloor$ 個最近鄰（u = perplexity），其餘 $p_{j|i}=0$；用 vantage-point tree 找精確近鄰，$O(uN\log N)$；吸引力總和 $O(uN)$。
- 梯度拆解 (8)：$\frac{\partial C}{\partial y_i}=4(F_{attr}+F_{rep})=4\Big(\sum_{j\ne i}p_{ij}q_{ij}Z(y_i-y_j)-\sum_{j\ne i}q_{ij}^2Z(y_i-y_j)\Big)$。並註："$q_{ij}Z=(1+\|y_i-y_j\|^2)^{-1}$ can be computed in O(1)"。
- 排斥項：Barnes-Hut 用 quadtree（本文以 2D 說明；結論提到可換成 metric tree 以擴展到較高維），把遠方 cell 的點用質心代表；判準 $\frac{r_{cell}}{\|y_i-y_{cell}\|^2}<\theta$。"higher values of θ lead to faster but coarser approximations"；"when θ = 0 … reduces to naive computation"。同時估計 Z。
- 另有 dual-tree 版本（cell-cell 交互）。
- 結論："The new t-SNE variants run in O(N log N) rather than O(N²), and require only O(N) memory"；"Barnes-Hut t-SNE slightly outperforms dual-tree t-SNE"。實驗建議 θ=0.5（BH）、θ=0.2（dual-tree）。
- 限制："the gradient approximations do not provide any error bounds"；"the algorithms can only be used to embed data in two or three dimensions. Generalizations to higher dimensions are impractical because the size of the tree grows exponentially in the dimensionality of the embedding space"。

### §5.2 實驗設定（常被當成「預設值」引用）
- 初始化："sampling the points $y_i$ from a Gaussian with a variance of $10^{-4}$"。
- 1000 次迭代，"initial step size to 200"，步長用 Jacobs (1988) 調整；momentum 前 250 輪 0.5、之後 0.8。
- perplexity u = 50；先用 PCA 降到 50 維。
- Early exaggeration："During the first 250 learning iterations, we multiplied all $p_{ij}$-values by a user-defined constant α > 1 … this trick enables t-SNE to find a better global structure in the early stages of the optimization by creating very tight clusters of points that can easily move around in the embedding space … this trick becomes increasingly important to obtain good embeddings when the data set size increases … In our experiments, we fix α = 12 (by contrast, van der Maaten and Hinton (2008) used α = 4)."

## 對教學頁面有用的點
- 「α=12、前 250 輪」的出處就是本文 §5.2（2008 原文是 α=4、前 50 輪）。頁面寫典型值時兩組都列並註明出處。
- 梯度拆成吸引＋排斥的寫法，以及 $q_{ij}Z=(1+d_{ij}^2)^{-1}$ 這個恆等式，都可直接引用本文。用這個恆等式可檢查講義 p.46 第一行：講義寫 $4\sum(p_{ij}-q_{ij})q_{ij}(y_i-y_j)(1+\|y_i-y_j\|^2)^{-1}$，等於 $4\sum(p_{ij}-q_{ij})q_{ij}^2Z(y_i-y_j)$，**多了一個 $q_{ij}$**；正確應為 $4\sum(p_{ij}-q_{ij})(y_i-y_j)(1+\|y_i-y_j\|^2)^{-1}$（2008 式 (5)）或 $4\sum(p_{ij}-q_{ij})q_{ij}Z(y_i-y_j)$（本文式 (5)）。p.46 第二行（吸引／排斥拆解）正確。
- **複雜度**：本文支持「exact 為 $O(N^2)$，BH 為 $O(N\log N)$」。講義 p.53 寫 "Barnes-Hut t-SNE which only works for the target dimensionality is smaller than 3" 不精確——原文是 "two or three dimensions"（sklearn 也寫 "3 or less"），應改為「≤ 3」。
- 「σ_i 為何每點不同」：本文一句話講清楚——密集區 σ_i 小、稀疏區 σ_i 大，由 perplexity 二分搜尋決定。
- 角度參數 θ（sklearn 叫 `angle`）的意義與 0.5 預設值可在講義 p.50 第 5 點旁補充。
- 初始化尺度要寫清楚：本文寫「variance $10^{-4}$」（即標準差 0.01）；Kobak & Berens 與 FIt-SNE 寫「standard deviation 0.0001」；2008 Algorithm 1 寫 $\mathcal N(0,10^{-4}I)$。各來源數字不同，頁面不要混成一個值。
