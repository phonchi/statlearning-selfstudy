# Spectral clustering（Wikipedia）
- URL: https://en.wikipedia.org/wiki/Spectral_clustering
- 講義頁: p.83（錨文字：「spectral clustering」，句子「DBSCAN can be seen as special (efficient) variant of spectral clustering」）
- 抓取狀態: OK（`curl` 取 `action=raw`，HTTP 200；revid 1388620852，2026-11-29T02:10:14Z；正文全讀，References 未讀）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 定義：用 similarity matrix 的 spectrum（eigenvalues）先降維，再在低維空間分群。輸入是對稱矩陣 $A$，$A_{ij}\ge0$。
- Laplacian：$L=D-A$，$D_{ii}=\sum_jA_{ij}$。相關的 eigenvectors 是最小幾個 eigenvalues 對應者（除去值為 0 的那個）。mass-spring 類比：緊密相連的質點在低頻振動模式中一起移動。
- 正規化：symmetric normalized $L^{\text{norm}}=I-D^{-1/2}AD^{-1/2}$（Shi–Malik normalized cuts 用第二小 eigenvalue 的 eigenvector）；random walk $L^{\text{rw}}=D^{-1}L=I-D^{-1}A$；兩者 eigenvector 滿足 $D^{-1/2}v=u$。
- Spectral embedding：取 $n\times k$ 的 eigenvector 矩陣 $V$，每列是一個點的 $k$ 維座標；$k=1$ 時用 Fiedler vector 的正負號二分，可遞迴做階層分群；$k>1$ 時可用任何向量分群法，「e.g., DBSCAN」。
- Basic algorithm：算 $L$（或正規化版）→ 取前 $k$ 小 eigenvalues 的 eigenvectors → 每列當特徵 → 用 k-means 等分群。
- 成本：建 adjacency（RBF 稠密需 $n^2$）與求 eigenvectors 是主要成本；稀疏 kNN 圖可降到 $O(n)$ 記憶體與運算；常見的 $O(n^3)$ 說法來自取 $k=n$，「is clearly misleading」。sklearn 用 LOBPCG（multigrid preconditioning）或 ARPACK。
- 與 k-means：normalized cut 與 weighted kernel k-means 的目標等價；「spectral clustering can be viewed as performing kernel k-means in the eigenspace defined by the graph Laplacian」。
- 與 DBSCAN：當 similarity graph 用硬門檻（$\varepsilon$-neighborhood 的 0/1 鄰接）且 Laplacian 不正規化時，unnormalized Laplacian 的零 eigenvalue eigenvectors 對應 connected components，「spectral clustering in this regime behaves like a spectral version of DBSCAN」；此時是在找精確的 connected components，而不是最小化 normalized cut。兩者都不假設 convex 形狀。
- 歷史：Shi & Malik、Ng–Jordan–Weiss 推廣為機器學習方法。

## 對教學頁面有用的點
- 可在收合區說明 spectral clustering 的三步（建圖、取 Laplacian eigenvectors、在嵌入空間 k-means），並連到 sklearn 表格中「Few clusters, even cluster size, non-flat geometry, transductive」。
- 講義 p.83 的「DBSCAN 是 spectral clustering 的特殊（有效率）變體」可在此頁找到依據，但只限於「硬門檻 ε 圖 + 未正規化 Laplacian + 找 connected components」這個 trivial case；更精確的說法是兩者在該情形下找到相同的 connected components。另需注意 DBSCAN 的 core／border 區分在這個對應中沒有被處理（此為推論，頁面未討論）。
- 與 Wikipedia DBSCAN 頁一致：spectral 實作比原 DBSCAN 慢，「efficient」一詞應理解為「DBSCAN 不用算 eigenvectors 就能得到 connected components」。
