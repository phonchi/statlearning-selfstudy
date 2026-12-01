# Spectral Methods（smallvis 文件，James Melville）
- URL: https://jlmelville.github.io/smallvis/spectral.html （已搬到 https://jlmelville.github.io/smallvis/package/articles/spectral.html ）
- 講義頁: p.96（附錄 Additional topics，"Spectral clustering" 項下，錨文字：網址本身）
- 抓取狀態: 部分。原網址 HTTP 200，但是 "Documentation moved" 轉址頁（meta refresh 到 `package/articles/spectral.html`）。新網址全文約 56 KB 文字：讀了開頭、Preliminaries、Degree matrix、Graph Laplacians、Eigenvectors／Eigenvalues、Laplacian Eigenmaps、Spectral Clustering and Normalization、Further Reading；Diffusion Maps 與 Truncated SVD 章節只略讀標題。原文寫於 2017-12，2021-12 有大幅增補。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 定位："This page is just to remind me of the definitions of matrices and the algorithmic procedures, not anything to do with theoretical properties"；與 smallvis 的關係是 spectral 初始化（`Y_init = "laplacian"`／`"normlaplacian"`）以及 "the attractive part of most of the cost functions approximates a spectral method"。
- 圖的建構：資料視為全連接無向圖，權重矩陣 W（affinity／kernel matrix）；常用 Gaussian（heat kernel）$w_{ij}=\exp(-r_{ij}^2/\sigma)$。也可用變動頻寬或只保留每列 k 個最大值再對稱化（會失去 PSD）。
- Degree matrix $d_{ii}=\sum_j w_{ij}$；需 $d_{ii}>0$；若圖不連通，"you get one zero Laplacian eigenvalue per connected component"。
- Laplacians（沿用 von Luxburg 命名）：
  - Unnormalized：$L=D-W$
  - Symmetrized normalized：$L_{sym}=D^{-1/2}LD^{-1/2}=I-D^{-1/2}WD^{-1/2}$
  - Random walk normalized：$L_{rw}=D^{-1}L=I-D^{-1}W=I-P$，$P=D^{-1}W$ 為 random walk transition matrix（列和為 1）。
- 特徵值：Laplacian 最小特徵值為 0；正規化 Laplacian 特徵值在 [0,2]；$L_{sym}$ 與 $L_{rw}$ 特徵值相同，特徵向量 $v_{rw}=D^{-1/2}v_{sym}$；P 的特徵值為 $1-\lambda$（順序反轉）。命名陷阱："first" k 個特徵向量指最小特徵值，"top" 指最大特徵值。
- Laplacian Eigenmaps：解 $Lv=\lambda Dv$，等價於 $L_{rw}v=\lambda v$；丟掉常數向量 $v_1$，2D 時取第 2、3 小的特徵向量作座標。
- Spectral clustering（von Luxburg 三種）：unnormalized（L 的前 k 個特徵向量）、Shi–Malik（$L_{rw}$）、Ng–Jordan–Weiss（$L_{sym}$，之後列向量正規化到單位長）。"The spectral clustering approach isn't quite as simple as 'do Laplacian Eigenmaps, then run k-means on that coordinate space'. All these approaches keep the first eigenvector rather than discarding it." von Luxburg 的結論是應用正規化 Laplacian；作者建議 "use the eigenvectors of $L_{rw}$"。
- Further Reading："The connection between t-SNE and spectral clustering is discussed in detail in Clustering with t-SNE, provably"；並提 Elastic Embedding 論文把 t-SNE 與 Laplacian Eigenmaps 連起來。

## 對教學頁面有用的點
- 附錄 p.96 把本頁放在 "Spectral clustering"，但本頁定位是「矩陣定義與步驟備忘」，不談理論保證；頁面收合區可據此寫一個最小版 spectral clustering 步驟：建 kNN／Gaussian 圖 → 正規化 Laplacian → 取前 k 個特徵向量（不丟第一個）→（NJW 需列正規化）→ k-means。
- 與 t-SNE 段的橋樑：L&S 證明 early exaggeration 在 $\alpha\to\infty,h\to0$ 的極限是 power iteration（$y\leftarrow Py$ 型），即 spectral 方法；本頁的 $P=D^{-1}W$、$L_{rw}=I-P$ 正好提供這個連結所需的記號。
- 「圖不連通 → 每個連通分量一個 0 特徵值」是解釋 spectral clustering 為何能分群的最直觀事實，可引用。
- 命名陷阱（first vs top eigenvectors、兩種 normalized Laplacian）值得在頁面註一句，避免學生查不同教材時混淆。
- Diffusion Maps 與 Truncated SVD 段落未細讀，不據以撰寫。
