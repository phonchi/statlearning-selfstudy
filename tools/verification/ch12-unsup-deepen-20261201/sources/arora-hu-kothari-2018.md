# An Analysis of the t-SNE Algorithm for Data Visualization（Arora, Hu, Kothari；COLT 2018, PMLR 75）
- URL: http://proceedings.mlr.press/v75/arora18a/arora18a.pdf
- 講義頁: p.53（錨文字：第二個「here」，在 "There are more and more theoretical guarantee for t-SNE. See here and here"）
- 抓取狀態: OK。`curl` HTTP 200，PDF 8 頁（COLT extended abstract），全文讀過。補充：因講義 p.47 演算法框的來源在完整版，另抓 arXiv:1803.01768**v2**（2018-06-06）讀 §2 與 Algorithm 1、§3 Theorem 3.1 前後；完整版**不是**講義連結本身，以下分開標示。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）

### 講義連結的 COLT extended abstract（8 頁）
- 目標：形式化「好的 2D visualization」並證明 t-SNE 在可分群資料上能做到。原文："These are the first provable guarantees on t-SNE for constructing good data visualizations."
- 開頭動機（Fig. 1）：10 個 Gaussian 混合（中心間距 0.5×半徑），random projection（JL）與 PCA 都 "merge distinct clusters into a uniform-looking sea of points"，t-SNE 能分開。
- 定義 1.1 visible cluster：存在點集 P 使同一群內距離 $\|y_i-y_{i'}\|\le\frac12\|y_i-y_j\|$（j 為群外點），允許 ε 比例錯誤。定義 1.2 full visualization：每個 ground-truth cluster 都 visible。
- Remark：此定義是 "a first cut, since ultimately human psychology must come into play"；而且視覺化推得的分群不一定唯一（Fig. 2）："it can be impossible to determine whether a given set of points should be viewed as one cluster or two different smaller clusters"。
- 定義 1.4（γ-spherical、γ-well-separated）：群內距離集中在單一值附近；群間距離平方 $\ge(1+\gamma\log n)\max\{b_\ell,b_{\ell'}\}$；每群至少 $0.1(n/k)$ 點。
- Theorem 1.5（informal）："t-SNE with early exaggeration on input X outputs a full visualization of X with high probability."
- 與 Linderman & Steinerberger 的關係：L&S 只證明同群點會收縮（"shrinkage"），"this does not imply that t-SNE ends up with a visualization as all the clusters could potentially collapse into each other"；本文另外追蹤各群 centroid，證明不同群的 centroid 距離有下界。
- 技術觀點：early exaggeration 階段的 t-SNE 更新 "closely mimicking … the well-studied noisy power method"。
- Corollary 1.6：等權 isotropic Gaussian 混合，中心間距 $\tilde\Omega(d^{1/4})$ 即可；isotropic log-concave 需 $\tilde\Omega(d^{5/12})$。對比 JL 需要 $\Omega(d^{1/2})$。
- Theorem 1.7：兩個同心 Gaussian（變異數比 1.5–10）時仍能 partial visualization（至少一群可見）。
- 作者聲明："We do not advocate for t-SNE over other visualization methods."

### 補充：完整版 arXiv:1803.01768v2（非講義連結，用來核對 p.47）
- §2 定義（式 (1)(2)）：$p_{j|i}=\frac{\exp(-\|x_i-x_j\|^2/2\tau_i^2)}{\sum_{l\ne i}\exp(-\|x_i-x_l\|^2/2\tau_i^2)}$，$p_{ij}=\frac{p_{i|j}+p_{j|i}}{2n}$；$q_{ij}=\frac{(1+\|y_i-y_j\|^2)^{-1}}{\sum_{l\ne s}(1+\|y_l-y_s\|^2)^{-1}}$；梯度 $\frac{\partial f}{\partial y_i}=4\sum_{j\ne i}(p_{ij}-q_{ij})q_{ij}Z(y_i-y_j)$，$Z=\sum_{l\ne s}(1+\|y_l-y_s\|^2)^{-1}$。
- 原文："Letting the step size in the gradient descent method be $\frac h4$, we get the following update rule"
  $$y_i^{(t+1)}=y_i^{(t)}+h\sum_{j\in[n]\setminus\{i\}}\big(\alpha p_{ij}-q_{ij}^{(t)}\big)q_{ij}^{(t)}Z^{(t)}\big(y_j^{(t)}-y_i^{(t)}\big).\quad(3)$$
- **Algorithm 1 t-SNE**（逐行）：
  - Input: Dataset $X\subset\mathbb R^d$, **Gaussian bandwidths $\tau_1,\dots,\tau_n>0$**, exaggeration parameter $\alpha>0$, step size $h>0$, number of rounds $T\in\mathbb N$
  - 1: Compute $\{p_{ij}\}$ using (1)
  - 2: Initialize $y_i^{(0)}$ i.i.d. from the uniform distribution on $[-0.01,0.01]^2$
  - 3: for t = 0 to T−1 do
  - 4: $Z^{(t)}\leftarrow\sum_{i,j\in[n],i\ne j}(1+\|y_i^{(t)}-y_j^{(t)}\|^2)^{-1}$
  - 5: $q_{ij}^{(t)}\leftarrow(1+\|y_i^{(t)}-y_j^{(t)}\|^2)^{-1}/Z^{(t)}$
  - 6: $y_i^{(t+1)}\leftarrow y_i^{(t)}+h\sum_{j\ne i}(\alpha p_{ij}-q_{ij}^{(t)})q_{ij}^{(t)}Z^{(t)}(y_j^{(t)}-y_i^{(t)})$
  - Output: 2D embedding $\mathcal Y^{(T)}$
- 註腳 1："It is suggested in (van der Maaten and Hinton, 2008; van der Maaten, 2014) that early exaggeration (i.e., α > 1) is used in the first 50-250 iterations and then the algorithm switches to α = 1. In this paper we show that the early exaggeration phase of t-SNE already leads to visualization." → Algorithm 1 全程 α 固定、沒有 momentum、沒有第二階段。
- Theorem 3.1 參數：$\tau_i^2=\frac{\gamma}{4}\min_{j\ne i}\|x_i-x_j\|^2$、$h=1$、$k^2\sqrt n\log n\ll\alpha\ll n$，迭代 T 次後 "with probability at least 0.99 over the choice of the initialization" 得到 full visualization。T 的式子在 PDF 文字抽取中版面錯位，無法逐字確認；依 Lemma 3.3（$T=\Theta(\frac{\log(1/\delta\eta)}{\delta\eta})$）與 Lemma 3.4（$\delta=\Theta(\alpha/n)$、$\eta=0.01$）推得約為 $T=\Theta(\frac n\alpha\log\frac n\alpha)$（推論，非原文逐字）。
- Remark（perplexity）：原論文建議 perplexity 5–50，"In practice $\tau_i$ is found by trial and error (e.g. binary search)"；"the sensible choice of N [perplexity] is roughly the cluster size one expects to see"。

## 對教學頁面有用的點
- **講義 p.47 的演算法框出自本文完整版 Algorithm 1**（初始化 $[-0.01,0.01]^2$、Input 的用字、$Z^{(t)}$ 對 $i\ne j$ 全部求和都對得上），不是出自 Linderman & Steinerberger。頁面引用時應標 Arora et al.（arXiv:1803.01768 完整版）。
- **正負號**：原文 $+h\sum(\alpha p_{ij}-q_{ij})q_{ij}Z(y_j-y_i)$ 與講義新版 $-h\sum(\alpha p_{ij}-q_{ij})q_{ij}Z(y_i-y_j)$ **代數上完全等價**，都是梯度下降方向。若舊版是 $+h\sum(\cdots)(y_i-y_j)$，則是梯度上升，錯。
- **因子 4**：原文明說 step size 是 $h/4$，所以框內沒有 4；講義 p.47 也沒有 4，一致。頁面要提醒：p.46 梯度有 4、p.47 更新式沒有 4，是因為 4 被併進 h。
- **與講義的小差異**：講義 Input 寫 "perplexity k"，原文寫 Gaussian bandwidths $\tau_i$（並在 Remark 說實務上用 perplexity 二分搜尋決定）；講義省略第 1 步（計算 $p_{ij}$）與第 5 步（計算 $q_{ij}^{(t)}$）。講義寫 $p_{ij}$ 無上標，正確（P 固定）。
- 理論觀點可寫成：「已有結果證明在群夠分開時，**只跑 early exaggeration 階段**就能把群分開（L&S 證收縮、Arora 等再證不同群不會合併）」，但假設很強（群內距離集中、群間距離夠大、群大小相近）。
- Remark 給 perplexity 一個直觀：合理的 perplexity 約等於「你預期的群大小」——可與 distill 的「群越大 perplexity 要越大」互相呼應。
