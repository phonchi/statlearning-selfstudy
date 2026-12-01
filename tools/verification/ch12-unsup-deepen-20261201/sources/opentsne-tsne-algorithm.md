# How t-SNE works（openTSNE 1.0.0 documentation，Pavlin Poličar）
- URL: https://opentsne.readthedocs.io/en/latest/tsne_algorithm.html
- 講義頁: p.53（錨文字：標題「Caveats」）
- 抓取狀態: OK。`curl` HTTP 200，Sphinx 靜態頁（標題 "How t-SNE works — openTSNE 1.0.0 documentation"，© 2023），全文讀過；圖只讀圖說。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 定義：$p_{j|i}=\frac{\exp(-\|x_i-x_j\|^2/2\sigma_i^2)}{\sum_{k\ne i}\exp(-\|x_i-x_k\|^2/2\sigma_i^2)}$；頁面寫 "These conditional probabilities are then typically symmetrized"，式子為 $p_{ij}=\frac{p_{j|i}+p_{i|j}}{2}$（**沒有除以 n**，與 2008 原文的 $2n$ 不同，見下）。
- $q_{ij}=\frac{(1+\|y_i-y_j\|^2)^{-1}}{\sum_{k\ne l}(1+\|y_k-y_l\|^2)^{-1}}$，"The t-distribution has fatter tails, allowing some distances to be less faithfully preserved in the embedding."
- $C=KL(P\|Q)=\sum_{ij}p_{ij}\log\frac{p_{ij}}{q_{ij}}$；梯度 $\frac{\partial C}{\partial y_i}=4\sum_{j\ne i}(p_{ij}-q_{ij})(y_i-y_j)(1+\|y_i-y_j\|^2)^{-1}$。
- σ_i："It is unlikely that one single value of $\sigma_i$ is optimal for all data points because the density of the data is likely to vary. In dense regions, a smaller value of $\sigma_i$ is usually more appropriate than in sparser regions."
- Perplexity：$\mathrm{Perplexity}(p_i)=2^{H(p_i)}$，$H=-\sum p_{j|i}\log_2 p_{j|i}$（頁面求和下標誤寫成 $\sum_i$）。"Perplexity can be thought of as a continuous analogue to the k nearest neighbours, to which t-SNE will attempt to preserve distances. More concretely, the bandwidths $\sigma_i$ are set such that each Gaussian kernel fits k nearest neighbors within one standard deviation of the probability density."
- 加速：
  - 梯度改寫為 $\frac{\partial C}{\partial y_i}=4\Big(\sum_{j\ne i}p_{ij}q_{ij}Z(y_i-y_j)-\sum_{j\ne i}q_{ij}^2Z(y_i-y_j)\Big)$，$Z=\sum_{k\ne l}(1+\|y_k-y_l\|^2)^{-1}$；"splits the gradient into two parts which can be interpreted as the attractive and repulsive forces"。
  - 吸引項：只取 $\lfloor3\cdot\text{Perplexity}\rfloor$ 個近鄰（"points further than 3σ have nearly infinitesimally small probabilities"）；再改用 approximate nearest neighbors。
  - 排斥項 Barnes-Hut：quad-tree，判準 $\frac{r_{cell}}{\|y_i-y_{cell}\|^2}<\theta$，"Typically, θ is set somewhere between 0.2 to 0.8"；建樹 $O(N)$，查詢平均 $O(N\log N)$。
  - Interpolation-based（FIt-SNE）：把排斥力計算移到等距格點，Toeplitz 結構可用 FFT；每格只用 3 個插值點避免 Runge phenomenon；"The computational complexity, therefore, reduces to O(N) with respect to N"。小 N 時反而較慢（例：60 個點卻有 225 個插值點）。
- 最佳化兩階段："The early exaggeration phase is first run for typically 250 iterations with a large value of exaggeration … Skipping this phase may result in larger clusters being split into several smaller clusters which can be scattered in the embedding."；之後 normal regime "typically run for 750 iterations"。
- 嵌入到低維的限制（tetrahedron 例）："there is no way to properly preserve the distances while trying to project this simple tetrahedron into two dimensions"；"In all embeddings, distances between clusters of points can be completely meaningless"；"t-SNE's objective is very clear - to preserve local neighborhoods. If a set of points cluster together on a t-SNE plot, we can be fairly certain that these points are close to each other. Nothing else can be said with certainty."
- 對 UMAP："UMAP … promises to better preserve global structure in addition to local neighborhoods. As we have demonstrated, this is simply not possible if the intrinsic dimensionality of the data is much higher."

## 對教學頁面有用的點
- 講義 p.51 的 perplexity 說法 "the continuous analogy to the k number of nearest neighbors for which we will preserve distances" 幾乎逐字取自本頁；講義 p.53 的 Caveats 也連到本頁。
- 本頁的 tetrahedron 例子是回答「為什麼 t-SNE 圖上的群間距離不可信」的好例子：內在維度 > 2 時根本不可能保距；再搭配 distill 的實驗。
- 「群在圖上靠在一起 → 原空間也近；反之無法推論」這個不對稱結論可以直接寫進頁面。
- 早期誇大的作用（不做會讓大群裂成幾個散落的小群）可補充講義 p.49。
- **需留意的錯誤**：本頁 $p_{ij}=(p_{j|i}+p_{i|j})/2$ 少了除以 n（2008 原文、BH 2014、Kobak & Berens、L&S、Arora 都是 $2n$），照本頁寫 $\sum_{ij}p_{ij}=n$ 而非 1；頁面引用公式時以 2008 原文為準。$H$ 的下標也有筆誤。
- 本頁梯度保留因子 4，但 openTSNE 程式的 learning rate 慣例不含 4（見 Kobak & Berens Methods 與 sklearn 文件），兩件事不要混淆。
- 複雜度：BH $O(N\log N)$、FIt-SNE 對 N 為 $O(N)$，可支持講義 p.53 的複雜度敘述。
