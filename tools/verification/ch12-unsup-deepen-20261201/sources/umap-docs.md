# UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction（umap-learn 0.6.0 documentation 首頁）
- URL: https://umap-learn.readthedocs.io/en/latest/
- 講義頁: p.53（錨文字：「UMAP」，在 "The flt-tsne or UMAP can be use to give linear scalability"）
- 抓取狀態: OK（僅首頁）。`curl` HTTP 200，頁面標題 "… — umap 0.6.0 documentation"。首頁本身只有簡介、三個假設、論文出處、安裝與目錄；目錄中的子頁（How UMAP Works、Basic Parameters、Performance、FAQ 等）未讀。t-SNE 與 UMAP 的數學差異另見 `smallvis-site.md`（theory、umap 文章），實證比較見 `kobak-berens-2019.md`。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- "Uniform Manifold Approximation and Projection (UMAP) is a dimension reduction technique that can be used for visualisation similarly to t-SNE, but also for general non-linear dimension reduction."
- 三個假設（原文）：
  1. "The data is uniformly distributed on Riemannian manifold;"
  2. "The Riemannian metric is locally constant (or can be approximated as such);"
  3. "The manifold is locally connected."
- "From these assumptions it is possible to model the manifold with a fuzzy topological structure. The embedding is found by searching for a low dimensional projection of the data that has the closest possible equivalent fuzzy topological structure."
- 論文：McInnes, Healy, "UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction", arXiv 1802.03426, 2018。
- 安裝：`conda install -c conda-forge umap-learn` 或 `pip install umap-learn`。
- 目錄可見的功能：Transforming New Data（`transform`）、Inverse transforms、Parametric (neural network) Embedding、Supervised／semi-supervised、Using UMAP for Clustering、Outlier detection、DensMAP（"Better Preserving Local Density"）、AlignedUMAP、Precomputed k-nn、Performance Comparison、Exploring the UMAP Parameter Space；Basic UMAP Parameters 小節為 `n_neighbors`、`min_dist`、`n_components`、`metric`。

## 對教學頁面有用的點
- 「UMAP 和 t-SNE 差在哪」首頁能支持的只有：(1) UMAP 不只用於視覺化，"also for general non-linear dimension reduction"（可降到 >3 維）；(2) 理論出發點是 Riemannian manifold 與 fuzzy topological structure，不是機率分布配對。更細的差異（輸入 $\rho_i$ 平移、fuzzy union 對稱化、無正規化、cross-entropy 成本、a/b kernel、SGD 負取樣）請引 smallvis theory；「UMAP 保留全域結構較好」的說法要搭配 Kobak & Berens 的保留意見。
- 講義 p.53 "UMAP on the other hand can be used as a preprocessing methods" 可由目錄中的 transform（新資料投影）、parametric embedding、"Using UMAP for Clustering" 支持；實際例子見 `umap-clustering.md`。
- 講義 p.53 說 UMAP 有 "linear scalability"：首頁沒有給複雜度；Performance 頁未讀，**此點未驗證**。頁面不宜直接寫「UMAP 是線性複雜度」。
- DensMAP 的存在本身說明「UMAP 預設也不保留局部密度」，與 t-SNE 的密度問題類似。
