# smallvis 文件站（James Melville；R 套件 smallvis 0.0.2.9001，pkgdown 2.2.1）
- URL: https://jlmelville.github.io/smallvis/ （講義連的是首頁；實際內容已搬到 https://jlmelville.github.io/smallvis/package/ ）
- 講義頁: p.41（錨文字：標題中的「t-SNE」）、p.53（錨文字：「See here for more experiments」，以及前面的項目符號）
- 抓取狀態: 部分。首頁 HTTP 200，但只是 "Documentation moved" 頁，以 `<meta http-equiv="refresh">` + JS 轉到 `package/`。讀了：`package/`（套件首頁）、`package/articles/index.html`（文章目錄）、以及與 t-SNE／perplexity／exaggeration／初始化／UMAP 相關的文章：全文讀 `theory.html`、`init.html`（2017-12-07）、`perplexity.html`（2018-02-28）、`optimization.html`；`lexagg.html`（2018-05-12）與 `umap.html`（2017-12-18，2018-03-15 改寫）讀開頭（略過程式碼）與結論；`opt.html`（2017-12-12）與 `optsne.html`（2019-02-25）讀前半與結論，中段實驗細節未逐段讀。圖只看得到標題（各資料集結果圖未渲染）。其餘數十篇（HSSNE、PaCMAP、NCVis 等）未讀。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）

### 網站性質
- "smallvis is an R package for experimenting with neighborhood embedding methods, including t-SNE, LargeVis, and UMAP cost functions"；用 exact gradient、$O(N^2)$，只適合小資料（文中最大用 6,000 點的 MNIST／Fashion 子集）。多數文章標註 "This article retains its original experiments and examples"（即歷史實驗快照）。

### Theory（`theory.html`）：t-SNE、LargeVis、UMAP 的成本與梯度
- 記號：$v_{ij}$ 輸入親和度（列正規化＋對稱化）、$p_{ij}=v_{ij}/\sum v$、$w_{ij}=1/(1+d_{ij}^2)$、$q_{ij}=w_{ij}/Z$，$Z=\sum_{kl}w_{kl}$。
- t-SNE 成本拆解：$C=C_P\underbrace{-\sum_{ij}p_{ij}\log w_{ij}}_{\text{attraction}}+\underbrace{\log\sum_{ij}w_{ij}}_{\text{repulsion}}$。
- t-SNE 梯度：$\frac{\partial C}{\partial y_i}=\frac4N\sum_j\big(v_{ij}-\frac NZ w_{ij}\big)w_{ij}(y_i-y_j)$（因為 $\sum_{kl}v_{kl}=N$）。
- UMAP：輸入 $v_{ij}=\exp[-(r_{ij}-\rho_i)/\sigma_i]$，$\rho_i$ 為到最近鄰的距離，$\sigma_i$ 以二分搜尋使 $\sum_j v_{ij}=\log_2 k$（"similar in spirit to the perplexity calibration"）；對稱化用 fuzzy union $V+V^T-V\circ V^T$；**輸入不做總和正規化，輸出也不正規化**；輸出 $w_{ij}=1/(1+a d_{ij}^{2b})$，a=b=1 時回到 t-SNE kernel，預設約 $a=1.577,b=0.895$（作者 2019-04-08 更正）；成本是 fuzzy set cross-entropy
  $$C_{UMAP}=\sum_{ij}\Big[v_{ij}\log\frac{v_{ij}}{w_{ij}}+(1-v_{ij})\log\frac{1-v_{ij}}{1-w_{ij}}\Big].$$
- "The t-SNE, LargeVis and UMAP gradients all have a similar form based around the difference between the input and output weights, $v_{ij}-w_{ij}$"。

### 初始化（`init.html`）
- 標準做法："start from a small random gaussian distribution, and use 'early exaggeration' for the first 100 or so iterations where the input probabilities are multiplied by 4"。
- 隨機初始化的缺點：可重現性與運氣。替代：scaled PCA（前兩個 PC 縮到與隨機初始化相同的標準差 1e-4，"This prevents large initial distances … which in turn can lead to small gradients and premature convergence"）；Laplacian Eigenmap（並引 Linderman & Steinerberger：early exaggeration 趨近 spectral embedding，"we don't need to use early exaggeration with a spectral initialization" 若理論成立）。UMAP 也用 spectral 初始化。
- 結論："Visually, I'm not sure there's a lot to choose between the different initialization methods … There's definitely not one method that outperforms the others"；建議 `Y_init = "laplacian"` 或 `"spca"`。

### Perplexity（`perplexity.html`）
- "Perplexity is the only free parameter in t-SNE that may need some tweaking. The best way to think of it is as controlling the size of the neighborhood around each point that the embedding attempts to preserve."
- 引 distill："Too low a value will lead to small disconnected clusters, while too large values lead to circular plots with points approximately equally spaced."
- 試 pBIC（Cao & Wang）：$\mathrm{pBIC}=2KL(P\|Q)+\frac{\mathrm{Perp}}{N}\log N$，多數資料集都選 perplexity 5，作者認為不太有用。
- 結論："perplexity doesn't enormously affect the results between values of 5-50, although I would suggest that a value between 20-50 is a better range"；低 perplexity 需要更多迭代；"perplexity is only valid between 1 and N − 1 … It's better to think of perplexity in terms of the fraction of the size of the dataset"；"I suggest starting with a perplexity around 30"。

### 最佳化與 exaggeration
- `optimization.html`：預設最佳化器是 t-SNE 傳統的 delta-bar-delta；範例 `exaggeration_factor = 4, stop_lying_iter = 100`、`eta = 100`。
- `opt.html`（前半與結論）：回顧 SNE 最佳化史；L-BFGS 在 MNIST 上得到 "ugly looking plots, but they are minima"；若用 L-BFGS 建議配 perplexity stepping；"you can just use the standard delta-bar-delta method"。
- `optsne.html`：整理 Belkina et al. 三個建議——$\eta=N/\alpha$（"α is the early exaggeration factor (usually 12 for larger datasets)"）、以 KL 相對變化率峰值結束 early exaggeration、以 $KL_{i-1}-KL_i<KL_i/10000$ 停止。在 smallvis 的小資料上："Results are not very sensitive to the initial learning rate"；"None of the datasets tested here indicated that more time in early exaggeration than 100 iterations was needed"；early stopping 有用。
- `lexagg.html`：late exaggeration（FIt-SNE 論文在 MNIST 最後 250 輪用 12）；在小資料上 4 "clearly way too large"，1.5–2 較合適，效果 "reminiscent of the UMAP"。

### UMAP（`umap.html` 結論）
- "it's definitely in the t-SNE family of dimensionality reduction, but with a different theoretical underpinning"；不需輸出正規化是它能用 SGD 擴展到大資料的關鍵。
- "The UMAP results are remarkable in that they thoroughly resemble the t-SNE results in their broad shapes"；預設 kernel "tends to produce smaller, more well separated clusters"。

## 對教學頁面有用的點
- 講義 p.53 "See here for more experiments" 連到本站是合適的，但首頁已改成轉址頁；頁面若重新連結，建議直接連 `https://jlmelville.github.io/smallvis/package/articles/index.html`。
- 典型值要標出處：本站（小資料）用 exaggeration 4、前 100 輪、eta 100；2008 原文 4／50 輪；BH 2014 與 sklearn 12／250 輪。
- 「PCA 初始化要縮放到很小」的理由（避免初始距離大 → 梯度小 → 過早收斂）可補充講義 p.52。
- perplexity 建議：從 30 開始、5–50 間差異不大、要按資料大小思考——與 distill、Kobak & Berens 一致。
- t-SNE 與 UMAP 差別的數學面可用本站 theory：(1) UMAP 輸入用 $\rho_i$ 平移與 $\log_2 k$ 校準，(2) 對稱化用 fuzzy union，(3) 不做機率正規化，(4) 成本是 cross-entropy（多了 $(1-v)\log\frac{1-v}{1-w}$ 排斥項），(5) 輸出 kernel 有 a、b 參數。
- 文章多為 2017–2019 的歷史快照（站方自註 "retains its original experiments and examples"，現行用法另見 usage guide）；頁面引用實驗結論時注明年份。
