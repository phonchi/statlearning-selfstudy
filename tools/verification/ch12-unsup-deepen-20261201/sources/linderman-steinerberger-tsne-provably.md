# Clustering with t-SNE, provably（Linderman & Steinerberger；SIAM J. Math. Data Sci. 1(2):313–332, 2019）
- URL: https://epubs.siam.org/doi/pdf/10.1137/18M1216134
- 講義頁: p.46（錨文字：「cost function」）、p.53（錨文字：第一個「here」，在 "There are more and more theoretical guarantee for t-SNE. See here and here"）
- 抓取狀態: 部分。SIAM 出版社 PDF：`curl` 回 HTTP 403（Cloudflare "Just a moment..." 挑戰頁），未讀到出版社版。改讀兩個替代版本：
  1. arXiv:1706.02582**v1**（2017-06-08，arXiv 上唯一版本），PDF 全文 15 頁，全文讀過。
  2. PMC7561036（NIH author manuscript，對應 SIAM 2019 版），經 NCBI E-utilities `efetch db=pmc` 取得 JATS XML 全文（pmc.ncbi.nlm.nih.gov 網頁本身被 reCAPTCHA 擋）。讀了 §1–§4 與 §3.1 公式。
  以下引文若未特別標註，arXiv v1 與 PMC 版文字一致；兩版差異另列。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）

### 記號與公式（§3.1，原文寫法）
- 輸入 $\mathcal X=\{x_1,\dots,x_n\}\subset\mathbb R^d$，嵌入 $\mathcal Y=\{y_1,\dots,y_n\}\subset\mathbb R^s$，"most commonly s = 2 or 3"。
- 條件機率（原文記號寫成 $p_{i|j}$ 但分母用 $\sigma_i$ 與 $\sum_{k\ne i}$，實質就是 vdM 的 $p_{j|i}$）：
  $$p_{i|j}=\frac{\exp(-\|x_i-x_j\|^2/2\sigma_i^2)}{\sum_{k\ne i}\exp(-\|x_i-x_k\|^2/2\sigma_i^2)},\qquad p_{ij}=\frac{p_{i|j}+p_{j|i}}{2n}.$$
- $\sigma_i$："often chosen such that the perplexity of $P_i$ matches a user defined value"；但本文 "We will never deal with these issues: we will assume that the $p_{ij}$ are given"，甚至不假設 Gaussian kernel。
- 低維相似度用**全域**正規化：
  $$q_{ij}=\frac{(1+\|y_i-y_j\|^2)^{-1}}{\sum_{k\ne l}(1+\|y_k-y_l\|^2)^{-1}}.$$
- 目標 $C(\mathcal Y)=KL(P\|Q)=\sum_{i\ne j}p_{ij}\log\frac{p_{ij}}{q_{ij}}$。
- 梯度（"derived in Appendix A of van der Maaten and Hinton (2008)"）：
  $$\frac{\partial C}{\partial y_i}=4\sum_{j\ne i}(p_{ij}-q_{ij})\,q_{ij}Z\,(y_i-y_j),\qquad Z=\sum_{k\ne l}(1+\|y_k-y_l\|^2)^{-1}$$
  原文："where Z is a global normalization constant"。
- 拆成吸引／排斥（"As in van der Maaten (2014)"）：
  $$\frac14\frac{\partial C}{\partial y_i}=\sum_{j\ne i}p_{ij}q_{ij}Z(y_i-y_j)-\sum_{j\ne i}q_{ij}^2Z(y_i-y_j).$$
  "the first and second sums correspond to the sum of all attractive forces and the sum of all repulsive forces"。
- PMC 版多一句負梯度：$-\frac14\frac{\partial C}{\partial y_i}=\sum_{j\ne i}p_{ij}q_{ij}Z(y_j-y_i)-\sum_{j\ne i}q_{ij}^2Z(y_j-y_i)$，並解釋吸引項 "is moving $y_i$ to a weighted average of the other $y_j$"，排斥項 "depends solely on the closeness of points in the embedding space"。
- **Early exaggeration 的寫法**：α **只乘在吸引項的 $p_{ij}$ 上**，排斥項不變：
  $$\frac14\frac{\partial C}{\partial y_i}=\sum_{j\ne i}\alpha p_{ij}q_{ij}Z(y_i-y_j)-\sum_{j\ne i}q_{ij}^2Z(y_i-y_j),$$
  並寫 "a small step-size h > 0 leads to the expression $\frac h4\frac{\partial C}{\partial y_i}=h\sum\alpha p_{ij}q_{ij}Z(y_i-y_j)-h\sum q_{ij}^2Z(y_i-y_j)$"。
- 梯度下降式（§1.3）：$y_i(t+1)=y_i(t)-h\,\frac{\partial C}{\partial y_i(t)}$，**負號**。原文提到標準實作用 "a large (h = 200) stepsize"。
- **本文（兩個版本）都沒有**「Input: …perplexity k…number of rounds T」那種演算法框。講義 p.47 的演算法框實際對應 Arora, Hu, Kothari 完整版 arXiv:1803.01768 的 Algorithm 1（見 `arora-hu-kothari-2018.md`）。

### Early exaggeration 的出處與典型值（§1.3 引文）
- 引 vdM & Hinton (2008)："multiply all of the $p_{ij}$'s by, for example, 4, in the initial stages of the optimization"；"exaggeration of 4 for the first 50 iterations"。
- 引 vdM (2014)："During the first 250 learning iterations, we multiplied all $p_{ij}$-values by a user-defined constant α > 1"；"we fix α = 12 (by contrast, van der Maaten and Hinton (2008) used α = 4)"。

### 主要結果（§1.4、§3.2）
- 原文稱為 canonical setting 的 "$\alpha\sim n/10$ and $h\sim1$" 下（注意：原文的 "standard parameters" 指的是實作常用的 α∼12、h∼200，兩者不同），叢集資料在 early exaggeration 階段**以指數速率**收縮成小球，"without the use of other optimization techniques (such as momentum)"；收斂因子 $\kappa\sim1-\alpha h/n$；"if $\alpha h\gtrsim n$, then convergence of the algorithm breaks down"（PMC 版改寫成 "The restriction αh ≤ n is not artificial, easy experiments show that the algorithm generally fails … as soon as αh ≥ 2n"）。
- 三個假設：(1) 資料成群：同群 $p_{ij}\ge \frac{1}{10n|\pi^{-1}(\pi(i))|}$；(2) 參數：$\frac1{100}\le\alpha h\sum_{j\ne i,\text{same cluster}}p_{ij}\le\frac9{10}$；(3) 初始化 $\mathcal Y\subset[-0.01,0.01]^2$。
- 定理：同一群嵌入點的直徑以 universal rate 指數衰減，直到 $\mathrm{diam}\le c\cdot h\big(\alpha\sum_{j\ne i,\ \text{other clusters}}p_{ij}+\frac1n\big)$（括號範圍依 Remark (2) "that sum to be very close to 0 which would yield a leading term error of ch/n" 判定 h 乘在整個括號外）；Remark (3)：常數 "c ∼ 10 for well-clustered data"。
- 標準實作（α=12, h=200）只在 n 不太大時符合假設 (2)：arXiv v1 §1.4 寫 "roughly, n ≲ 20000"、§3.2 寫 "roughly n ≲ 24000"；PMC 版 §3.2 保留 "roughly, n ∼ 20000"，但刪掉 24000 那句，改寫成 "As the number of points gets larger, the lower bound is violated"。
- 與 spectral clustering 的連結（§4）：取 $\alpha\to\infty,h\to0$（$\alpha h$ 固定）時排斥項消失，更新式變成 $y_i(t+1)=y_i(t)+\sum_{j\ne i}p_{ij}(y_j(t)-y_i(t))$，可看成 Markov chain／power iteration，"All the canonical results from spectral clustering apply"。結論："the early exaggeration phase of t-SNE would be simply a spectral clustering method in disguise"（以 open problem 形式提出，未證明對標準參數成立）。
- 推論 (3)："the number of disjoint clusters in $\mathcal Y$ is a lower bound on the number of clusters in $\mathcal X$ (and, generically, the numbers coincide)"；但 "It is not guaranteed that the embedded clusters in $\mathcal Y$ are disjoint"。
- 推論 (4)：結果與初始化無關，只要初始點在夠小的球內。
- 數值例：隨機初始化的經典 t-SNE 對一條線與 swiss roll 會產生 "topological interlocking"／"knots"；用 $\alpha\sim n/10,h\sim1$ 能還原線並把 swiss roll 收成有序的線（Fig. 2–4）。MNIST 0–5 共 10000 點：「early exaggeration does essentially all the clustering already and the second phase rearranges them」（Fig. 5）。
- 個案（§1.2）：49300 個視網膜細胞的 t-SNE 圖，作者用來說明「群的個數、是否一對一、子結構、穩定性」都難以從圖判斷。

## 對教學頁面有用的點
- **p.47 符號核對**：本文的下降式是 $y_i\leftarrow y_i-h\,\partial C/\partial y_i$，而 $\partial C/\partial y_i\propto\sum(\alpha p_{ij}-q_{ij})q_{ij}Z(y_i-y_j)$。所以講義新版「$-h\sum(\alpha p_{ij}-q_{ij})q_{ij}Z(y_i-y_j)$」**方向正確**（與 Arora 的 $+h\sum(\cdots)(y_j-y_i)$ 等價）。舊版若是 $+h\sum(\cdots)(y_i-y_j)$ 就是上升方向，錯。講義的 h 已吸收因子 4（本文明寫 $\frac h4\partial C/\partial y_i$）。
- **α 乘在哪裡**：只乘 $p_{ij}$（吸引項），排斥項 $q_{ij}^2Z$ 不乘。講義 p.47 寫 $(\alpha p_{ij}-q_{ij})$，與原文一致。
- **Z 的定義**：原文 $Z=\sum_{k\ne l}$ 是**全域**常數。講義 p.47 的 $Z^{(t)}=\sum_{i,j,i\ne j}$ 正確；**講義 p.46 寫 $Z=\sum_{j\ne i}(1+\|y_i-y_j\|^2)^{-1}$（只對 i 那一列求和）與原文不符**。p.45 的 $q_{ij}$ 分母 $\sum_{k\ne i}$ 也與原文的 $\sum_{k\ne l}$ 不符（那是 SNE 條件機率式的正規化）。
- 「early exaggeration 做什麼」：可直接引本文的拆解——放大吸引項，使同群點在早期快速收成小球；理論上 $\alpha h$ 要在 $\sim n/10$ 量級才保證指數收斂，$\alpha h\gtrsim n$ 會發散。
- 「t-SNE 能不能拿來分群？」：本文給的是**有條件**的正面答案（資料夠成群、參數合適時，early exaggeration 階段會把每群收成小球，群數是原資料群數的下界），同時強調圖上群不保證互不重疊、真實資料無 ground truth 時難判讀。這與講義 p.53「Generally, we do not use t-SNE for clustering purpose」不衝突，但頁面可以說清楚「理論保證是在強假設下」。
- 與 PCA／spectral 初始化的連結：本文指出 early exaggeration ≈ spectral 方法，這是 smallvis 推薦 Laplacian Eigenmap 初始化、UMAP 用 spectral 初始化的理論背景之一。
- 引用時請註明讀的是 arXiv v1／PMC author manuscript，不是 SIAM 排版版；頁碼不可直接引用。
