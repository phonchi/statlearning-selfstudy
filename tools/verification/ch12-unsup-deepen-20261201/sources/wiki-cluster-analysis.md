# Cluster analysis（Wikipedia）
- URL: https://en.wikipedia.org/wiki/Cluster_analysis
- 講義頁: p.54（錨文字：投影片標題「Cluster analysis」）
- 抓取狀態: 部分（`curl` 取 `index.php?title=Cluster_analysis&action=raw`，HTTP 200；revid 1388219889，2026-11-27T03:27:08Z。讀了導言、Definition、Algorithms 各小節（Connectivity／Centroid／Model-based／Density-based／Grid／Big data／Subspace）、Evaluation and assessment 全部（Internal／External／Cluster tendency）。Density-based 段落中 HDBSCAN 之後的半句在清理輸出時被截斷；Ethics、Applications、See also 未細讀）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 定義：分群是把物件分組，使同群物件「exhibit greater similarity to one another (in some specific sense defined by the analyst) than to those in other groups」。是 exploratory data analysis 的主要工作。
- 「Cluster analysis as such is not an automatic task, but an iterative process of knowledge discovery … that involves trial and failure.」需要反覆調整前處理與參數。
- 「The notion of a "cluster" cannot be precisely defined」——因此演算法眾多。列出的 cluster models：connectivity（hierarchical）、centroid（k-means）、distribution（GMM／EM）、density（DBSCAN、OPTICS、HDBSCAN）、subspace（biclustering）、group、graph-based（clique）、signed graph、neural（SOM）。
- 分群結果的分類：hard vs soft（fuzzy）；strict partitioning、strict partitioning with outliers（物件可不屬於任何群＝outlier）、overlapping、hierarchical、subspace。
- 公理化結果：沒有任何分群方法能同時滿足 scale invariance、richness、consistency 三個性質（推論：應即 Kleinberg 2002 的不可能定理；revid 1388219889 的正文未點名作者，引用在已移除的 ref 中）。「clustering is in the eye of the beholder」。
- Hierarchical：agglomerative 一般複雜度 $\mathcal{O}(n^3)$，divisive $\mathcal{O}(2^{n-1})$；SLINK（single）、CLINK（complete）可降到 $\mathcal{O}(n^2)$。single linkage 有「chaining phenomenon」；linkage clustering 沒有 noise 概念。
- Centroid／k-means：最佳化問題是 NP-hard；Lloyd's algorithm 只找 local optimum，常多次隨機初始化。變體：k-medoids、k-medians、k-means++、fuzzy c-means。k-means 偏好大小相近的群，「optimizes cluster centers, not cluster borders」；把空間切成 Voronoi cells；「Lloyd's algorithm as a variation of the Expectation-maximization algorithm」。
- Model-based：GMM 以 EM 擬合，收斂到 local optimum；容易 overfitting，需限制模型複雜度（以共變異數矩陣 eigenvalue decomposition 做 parsimonious models）。可做 hard（指派到最可能的 component）或 soft clustering。
- Density-based：DBSCAN「deterministic for core and noise points, but not for border points」；OPTICS 免選 $\varepsilon$。缺點：需要密度下降才能找到邊界，在 overlapping Gaussians 上常被 EM 打敗。Mean-shift 把每個物件移向 kernel density estimate 的局部極大（density attractors），通常比 DBSCAN、k-means 慢，高維時 KDE 不平滑造成 cluster tails 過度切碎。
- Evaluation 四類：internal、external（對照 ground truth）、manual、indirect。internal 指標本身就是一種分群目標，會偏好同一種 cluster model（例：distance-based 指標高估 k-means）。external 的問題：「if we have such "ground truth" labels, then we would not need to cluster」。
- Internal：Davies–Bouldin $DB=\frac1n\sum_i\max_{j\ne i}\frac{\sigma_i+\sigma_j}{d(c_i,c_j)}$（越小越好）；Dunn index $D=\frac{\min_{i<j}d(i,j)}{\max_k d'(k)}$（越大越好）；silhouette。
- External：purity（每點自成一群時 purity=1；類別不平衡時失真，例 999:1 → purity ≥ 99.9%）、Rand index $RI=\frac{TP+TN}{TP+FP+FN+TN}$（pair counting，$TP+TN+FP+FN=\binom N2$）、F-measure、Jaccard $\frac{TP}{TP+FP+FN}$、Dice、Fowlkes–Mallows $\sqrt{\frac{TP}{TP+FP}\cdot\frac{TP}{TP+FN}}$、Chi index、mutual information、confusion matrix、V-measure。
- Cluster tendency：Hopkins statistic $H=\frac{\sum u_i^d}{\sum u_i^d+\sum w_i^d}$，均勻資料約 0.5、群聚資料接近 1；但「data containing just a single Gaussian will also score close to 1」，所以它測的是偏離均勻，不是 multimodality。

## 對教學頁面有用的點
- 支持講義 p.54「分群是找子群」與 ISLP 12.4 的說法，並可補充「cluster 沒有唯一定義」「結果取決於 analyst 選的相似度」。
- 可整理 hard／soft／with outliers／hierarchical 的分類，對應講義 p.58（DBSCAN 不 partition 資料）與 p.60（K-means 不重疊，相對於 fuzzy）。
- 評估一節可直接支持「internal 不需要標籤、external 需要標籤」的區分，以及「internal 指標偏好與自己相同的 cluster model」的警告。
- Hopkins statistic 的限制（單一 Gaussian 也接近 1）可放進「分群前先檢查有沒有群」的收合區。
- 有錯或有爭議：
  1. Density-based 段說 DBSCAN 的密度條件「in the original variant defined as a minimum number of **other** objects within this radius」（不含自己），與 Wikipedia DBSCAN 頁的「at least minPts points … (including p)」矛盾（見 wiki-dbscan.md）。sklearn 實際行為是含自己（見 sklearn-clustering-guide.md）。教學頁面以「含自己」為準。
  2. Mutual information 小節寫「Normalized mutual information is a family of corrected-for-chance variants」。這與 scikit-learn User Guide 不一致（該處明說「NMI and MI are not adjusted against chance」，校正機率的是 AMI）。教學頁面應採 sklearn 的說法。
