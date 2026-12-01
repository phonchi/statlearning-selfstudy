# Visualizing Data using t-SNE（van der Maaten & Hinton；JMLR 9:2579–2605, 2008）——補充來源，非講義連結
- URL: https://www.jmlr.org/papers/volume9/vandermaaten08a/vandermaaten08a.pdf
- 講義頁: 無直接連結（講義 p.42–p.47 的 SNE／t-SNE 公式與 p.43 的 KL 例子實質出自本文；Linderman & Steinerberger、Arora et al.、BH 2014、Kobak & Berens 都以本文為原始定義）。為核對 p.42–p.47 的公式與正負號而讀。
- 抓取狀態: OK。`curl` HTTP 200，PDF 27 頁；讀 §2（SNE）、§3.1–3.4（symmetric SNE、crowding、Student-t、optimization）、Algorithm 1；Appendix A（梯度推導）只以關鍵字檢索看到定義片段，未逐行核對推導。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）

### SNE（§2）
- 條件機率 $p_{j|i}=\frac{\exp(-\|x_i-x_j\|^2/2\sigma_i^2)}{\sum_{k\ne i}\exp(-\|x_i-x_k\|^2/2\sigma_i^2)}$，$p_{i|i}=0$；低維 $q_{j|i}$ 用固定變異數 $1/\sqrt2$ 的 Gaussian。註腳 2：低維用同一變異數只造成縮放，但 "by using the same variance for every datapoint in the low-dimensional map, we lose the property that the data is a perfect model of itself"。
- 成本 $C=\sum_i KL(P_i\|Q_i)=\sum_i\sum_j p_{j|i}\log\frac{p_{j|i}}{q_{j|i}}$。
- **KL 不對稱的後果**（原句）："there is a large cost for using widely separated map points to represent nearby datapoints (i.e., for using a small $q_{j|i}$ to model a large $p_{j|i}$), but there is only a small cost for using nearby map points to represent widely separated datapoints. This small cost comes from wasting some of the probability mass in the relevant Q distributions. In other words, the SNE cost function focuses on retaining the local structure of the data in the map"。
- **為何每點有自己的 σ_i**："It is not likely that there is a single value of $\sigma_i$ that is optimal for all datapoints in the data set because the density of the data is likely to vary. In dense regions, a smaller value of $\sigma_i$ is usually more appropriate than in sparser regions."
- **Perplexity**："SNE performs a binary search for the value of $\sigma_i$ that produces a $P_i$ with a fixed perplexity that is specified by the user." 定義
  $$\mathrm{Perp}(P_i)=2^{H(P_i)},\qquad H(P_i)=-\sum_j p_{j|i}\log_2 p_{j|i}.$$
  "The perplexity can be interpreted as a smooth measure of the effective number of neighbors. The performance of SNE is fairly robust to changes in the perplexity, and typical values are between 5 and 50." 註腳 3："Note that the perplexity increases monotonically with the variance $\sigma_i$."
- SNE 梯度："$\frac{\delta C}{\delta y_i}=2\sum_j(p_{j|i}-q_{j|i}+p_{i|j}-q_{i|j})(y_i-y_j)$"，彈簧比喻（"All springs exert a force along the direction $(y_i-y_j)$"）。
- SNE 的最佳化更新式（§2，原文照錄）：$\mathcal Y^{(t)}=\mathcal Y^{(t-1)}+\eta\frac{\delta C}{\delta\mathcal Y}+\alpha(t)(\mathcal Y^{(t-1)}-\mathcal Y^{(t-2)})$。初始化 "sampling map points randomly from an isotropic Gaussian with small variance"；早期另加 Gaussian noise 做類似 simulated annealing。

### Symmetric SNE（§3.1）
- 直接用 $p_{ij}=\frac{\exp(-\|x_i-x_j\|^2/2\sigma^2)}{\sum_{k\ne l}\exp(\cdot)}$ 的問題："causes problems when a high-dimensional datapoint $x_i$ is an outlier … the values of $p_{ij}$ are extremely small for all j, so the location of its low-dimensional map point $y_i$ has very little effect on the cost function"。
- 解法：$p_{ij}=\frac{p_{j|i}+p_{i|j}}{2n}$，"This ensures that $\sum_j p_{ij}>\frac1{2n}$ for all datapoints $x_i$, as a result of which each datapoint $x_i$ makes a significant contribution to the cost function."
- "The main advantage of the symmetric version of SNE is the simpler form of its gradient"：$\frac{\delta C}{\delta y_i}=4\sum_j(p_{ij}-q_{ij})(y_i-y_j)$（低維仍為 Gaussian 時）。

### Crowding problem（§3.2）
- 例："in ten dimensions, it is possible to have 11 datapoints that are mutually equidistant and there is no way to model this faithfully in a two-dimensional map"；體積隨 $r^m$ 增長，"the area of the two-dimensional map that is available to accommodate moderately distant datapoints will not be nearly large enough compared with the area available to accommodate nearby datapoints"。
- 後果：中等距離的點被放得太遠，各自產生很小的吸引力，但數量多，"crushes together the points in the center of the map, which prevents gaps from forming between the natural clusters"。"the crowding problem is not specific to SNE"（Sammon mapping 也有）。
- UNI-SNE（Cook et al. 2007）加均勻背景造成輕微排斥，但最佳化麻煩。

### Student-t（§3.3）
- "In the low-dimensional map, we can use a probability distribution that has much heavier tails than a Gaussian … This allows a moderate distance in the high-dimensional space to be faithfully modeled by a much larger distance in the map and, as a result, it eliminates the unwanted attractive forces between map points that represent moderately dissimilar datapoints."
- "Student t-distribution with one degree of freedom (which is the same as a Cauchy distribution)"，
  $$q_{ij}=\frac{(1+\|y_i-y_j\|^2)^{-1}}{\sum_{k\ne l}(1+\|y_k-y_l\|^2)^{-1}}.\quad(4)$$
  選自由度 1 的理由：$(1+\|y_i-y_j\|^2)^{-1}$ 在大距離近似反平方律，"makes the map's representation of joint probabilities (almost) invariant to changes in the scale of the map for map points that are far apart"。
- t-SNE 梯度（式 (5)，Appendix A 推導）：
  $$\frac{\delta C}{\delta y_i}=4\sum_j(p_{ij}-q_{ij})(y_i-y_j)(1+\|y_i-y_j\|^2)^{-1}.$$

### 最佳化（§3.4、Algorithm 1）
- Algorithm 1 "Simple version of t-SNE"：輸入 perplexity Perp、迭代數 T、learning rate η、momentum α(t)；"sample initial solution $\mathcal Y^{(0)}$ from $\mathcal N(0,10^{-4}I)$"；更新行原文為 "set $\mathcal Y^{(t)}=\mathcal Y^{(t-1)}+\eta\frac{\delta C}{\delta\mathcal Y}+\alpha(t)(\mathcal Y^{(t-1)}-\mathcal Y^{(t-2)})$"（**加號**）。
- Early exaggeration（原句）："multiply all of the $p_{ij}$'s by, for example, 4, in the initial stages of the optimization. This means that almost all of the $q_{ij}$'s, which still add up to 1, are much too small to model their corresponding $p_{ij}$'s. As a result, the optimization is encouraged to focus on modeling the large $p_{ij}$'s by fairly large $q_{ij}$'s. The effect is that the natural clusters in the data tend to form tight widely separated clusters in the map. This creates a lot of relatively empty space in the map, which makes it much easier for the clusters to move around relative to one another in order to find a good global organization."
- 論文所有圖的設定："exaggeration of 4 for the first 50 iterations (note that early exaggeration is not included in the pseudocode in Algorithm 1). The number of gradient descent iterations T was set 1000, and the momentum term was set to α(t) = 0.5 for t < 250 and α(t) = 0.8 for t ≥ 250. The learning rate η is initially set to 100 and it is updated after every iteration by means of the adaptive learning rate scheme described by Jacobs (1988)."
- 另提 "early compression"（加 L2 懲罰讓點起初靠近原點）。

## 對教學頁面有用的點
- **正負號來源（p.47 舊版 +h 的可能出處）**：本文 §2 與 Algorithm 1 的更新式都寫成「$+\eta\,\delta C/\delta\mathcal Y$」，但梯度式 (5) 的方向是 $(y_i-y_j)$；照字面做是梯度**上升**。這是原文的符號瑕疵（後續 L&S 寫 $y_i(t+1)=y_i(t)-h\,\partial C/\partial y_i$、Arora 寫 $+h\sum(\cdots)(y_j-y_i)$，都是下降方向）。頁面應寫成下降式，並可加註「2008 原文更新式的加號應理解為沿負梯度方向」。此判斷屬推論（由式 (5) 的方向推得），原文本身沒有勘誤說明。
- **講義 p.43 的 KL 例子**：$0.8\ln(0.8/0.2)=1.109$、$0.2\ln(0.2/0.8)=-0.277$，用自然對數，算術正確；這是單一項的貢獻（整體 KL ≥ 0）。它正好對應本文 "large cost … small cost" 的不對稱說法。
- **講義 p.43 的 SNE 梯度** $2\sum_j(y_i-y_j)(p_{j|i}-q_{j|i}+p_{i|j}-q_{i|j})$ 與本文一致。
- **講義 p.46 "perplexity is proportional to σ" 不精確**：本文只說 "increases monotonically with the variance $\sigma_i$"，不是正比。另外，講義說 $p_{j|i}\ne p_{i|j}$ 是 "due to perplexity"；原文的對稱化動機是 outlier 問題與較簡單的梯度，$p_{j|i}\ne p_{i|j}$ 的直接原因是每點 σ_i 不同、且各自按列正規化。
- **講義 p.45 "It also alleviate the outlier problem"**：本文處理 outlier 的是 **P 的對稱化**（§3.1），不是 Student-t。Student-t 的作用是緩解 crowding 與最佳化困難。p.45 右下的「有／無 outliers 時 normal 與 t 分布擬合」圖講的是 t 分布做參數估計時的穩健性，與 t-SNE 的機制不同，頁面若沿用要說明是類比。
- **講義 p.45 的 $q_{ij}$ 分母 $\sum_{k\ne i}$ 與本文式 (4) 的 $\sum_{k\ne l}$ 不同**；本文是全域正規化。
- Early exaggeration 的直觀解釋可以直接引本文那段原句（$q_{ij}$ 總和仍為 1，於是被迫只照顧大的 $p_{ij}$ → 群變緊、群間留白、群容易整體移動）。
- 典型值對照：本文 α=4／前 50 輪、η=100（自適應）、T=1000、momentum 0.5→0.8；BH 2014 改 α=12／前 250 輪、初始步長 200。
