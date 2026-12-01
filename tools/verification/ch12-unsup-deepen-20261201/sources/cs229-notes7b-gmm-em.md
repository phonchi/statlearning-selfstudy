# CS229 Lecture notes: Mixtures of Gaussians and the EM algorithm（Andrew Ng）
- URL: https://cs229.stanford.edu/notes2021fall/cs229-notes7b.pdf
- 講義頁: p.96（錨文字：投影片上印出的 URL，在「Mixture models」下）
- 抓取狀態: OK（`curl` 下載 PDF，HTTP 200，53,600 bytes，4 頁；PDF CreationDate 2019-05-07（dvips）；`pdftotext -layout` 全文讀完）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 模型：$z^{(i)}\sim\text{Multinomial}(\phi)$（$\phi_j\ge0$，$\sum_j\phi_j=1$），$x^{(i)}\mid z^{(i)}=j\sim\mathcal N(\mu_j,\Sigma_j)$；$z^{(i)}$ 是 latent（未觀測）變數。
- 對數概似：$\ell(\phi,\mu,\Sigma)=\sum_{i=1}^n\log\sum_{z^{(i)}=1}^k p(x^{(i)}\mid z^{(i)};\mu,\Sigma)p(z^{(i)};\phi)$；令導數為 0 無閉式解。
- 若 $z^{(i)}$ 已知，MLE 為 $\phi_j=\frac1n\sum_i1\{z^{(i)}=j\}$、$\mu_j=\frac{\sum_i1\{z^{(i)}=j\}x^{(i)}}{\sum_i1\{z^{(i)}=j\}}$、$\Sigma_j$ 為該群樣本共變異數，幾乎等同 Gaussian discriminant analysis（$z$ 扮演類別標籤）。
- EM：
  - E-step：$w_j^{(i)}:=p(z^{(i)}=j\mid x^{(i)};\phi,\mu,\Sigma)=\frac{p(x^{(i)}\mid z^{(i)}=j;\mu,\Sigma)\phi_j}{\sum_{l=1}^k p(x^{(i)}\mid z^{(i)}=l;\mu,\Sigma)\phi_l}$（Bayes rule）。
  - M-step：$\phi_j:=\frac1n\sum_iw_j^{(i)}$、$\mu_j:=\frac{\sum_iw_j^{(i)}x^{(i)}}{\sum_iw_j^{(i)}}$、$\Sigma_j:=\frac{\sum_iw_j^{(i)}(x^{(i)}-\mu_j)(x^{(i)}-\mu_j)^\top}{\sum_iw_j^{(i)}}$——與已知 $z$ 時的公式相同，只是指示函數換成 $w_j^{(i)}$。
- 「The EM-algorithm is also reminiscent of the K-means clustering algorithm, except that instead of the "hard" cluster assignments $c^{(i)}$, we instead have the "soft" assignments $w_j^{(i)}$. Similar to K-means, it is also susceptible to local optima, so reinitializing at several different initial parameters may be a good idea.」
- 「soft」指猜測值是 [0,1] 的機率；「hard」指單一最佳猜測（{0,1} 或 {1,…,k}）。收斂保證留待下一份講義（general EM）。

## 對教學頁面有用的點
- 提供講義 p.64 與 p.96「mixture models」的完整 EM 公式，可放收合區。
- 與 K-means 的對照（hard vs soft、都有 local optima、需多次初始化）與 se489459 筆記一致；但本講義**沒有**寫 $\Sigma=\sigma^2I$、$\sigma\to0$ 的極限推導，那部分要引 se489459（jkpate／Bishop PRML 9.3）或 sklearn。
- 指出「若知道 $z$ 就是 GDA」，可把非監督的 GMM 與第 4 章 LDA／QDA 連起來。
