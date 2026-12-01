# FFT-accelerated Interpolation-based t-SNE（FIt-SNE；KlugerLab GitHub README）
- URL: https://github.com/KlugerLab/FIt-SNE
- 講義頁: p.53（錨文字：「flt-tsne」，在 "The flt-tsne or UMAP can be use to give linear scalability"）
- 抓取狀態: OK。repo 頁 HTTP 200；README 以 `raw.githubusercontent.com/KlugerLab/FIt-SNE/HEAD/README.md` 取得全文讀過。GitHub API：最後 push 2021-09-13、最近 commit 2021-04-16、未封存、610 stars。未讀 Nature Methods 論文本身。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 由 bhtsne（Barnes-Hut 實作）改寫，兩處加速：
  1. "Computation of the N-body Simulation: Instead of approximating the N-body simulation using Barnes-Hut, we interpolate onto an equispaced grid and use FFT to perform the convolution, dramatically reducing the time to compute the gradient at each iteration of gradient descent."
  2. "Computation of Input Similarities: Instead of computing nearest neighbors using vantage-point trees, we approximate nearest neighbors using the Annoy library"；近似近鄰 "has a smoothing effect"，若要找很小的群可改用 vantage-point tree。
- 功能（含出處）：
  - Early exaggeration：引 Linderman & Steinerberger，"appropriately choosing the early exaggeration coefficient can lead to improved embedding of swissrolls and other synthetic datasets"。
  - Late exaggeration："Increasing the exaggeration coefficient late in the optimization process can improve separation of the clusters"；Kobak & Berens 建議在 early exaggeration 後立刻開始。
  - Initialization："initializing t-SNE with the first two principal components (scaled to have standard deviation 0.0001) results in an embedding which often preserves the global structure more effectively than the default random normalization"。
  - Variable degrees of freedom："decreasing the degree of freedom (df) of the t-distribution (resulting in heavier tails) reveals fine structure that is not visible in standard t-SNE"（Kobak et al. 2019）。
  - Perplexity combination："small perplexity values uncover local structure while larger values reveal global structure"；多個 perplexity 組合得到 multi-scale embedding。
  - Learning rate：引 Belkina et al. (2019) "highlight the importance of increasing the learning rate when embedding large data sets"。
- README 本身**沒有寫複雜度數字**。複雜度 O(N)（對 N）見 openTSNE 說明頁與 Kobak & Berens Methods；Kobak & Berens 另指出 FIt-SNE "only implemented for 1D and 2D, but not for 3D embeddings"。
- 引用：Linderman, Rachh, Hoskins, Steinerberger, Kluger (2019) Nature Methods。

## 對教學頁面有用的點
- 講義 p.53 的錨文字「flt-tsne」是 **FIt-SNE**（F-I-t，"FFT-accelerated Interpolation-based t-SNE"）的誤拼，頁面應改正名稱。
- 「線性擴展」：FIt-SNE 的排斥力計算對 N 是 O(N)（依 openTSNE 頁、Kobak & Berens）；README 未直接給數字。講義把 UMAP 也說成 "linear scalability"，本 README 不支持也不否定這點。
- README 列出的參數（PCA 初始化、late exaggeration、df、perplexity 組合、learning rate）正好是講義 p.49–p.52 參數討論的延伸，可放收合區作「實務上還能調什麼」。
- README 對初始化尺度的寫法（PCA 前兩軸縮到標準差 0.0001）與 Kobak & Berens 一致。
- repo 自 2021 年後沒有新 commit（GitHub API）；README 致謝的貢獻者包含 openTSNE 作者 Pavlin Poličar 與 Dmitry Kobak。頁面若要推薦可用的 Python 套件，需另找來源比較現況，本 README 不提供。
