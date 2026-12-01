# sklearn.cluster.FeatureAgglomeration（scikit-learn API）
- URL: https://scikit-learn.org/stable/modules/generated/sklearn.cluster.FeatureAgglomeration.html
- 講義頁: p.69（錨文字：「feature clustering」，句子「It can also be used as an effective feature clustering (dimension reduction) method」）
- 抓取狀態: OK（`curl`，HTTP 200；stable 文件（同站為 1.9.1）；讀了類別簽名、Parameters、Attributes、Examples、`fit` 說明；其餘方法列表略讀）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 簽名：`FeatureAgglomeration(n_clusters=2, *, metric='euclidean', memory=None, connectivity=None, compute_full_tree='auto', linkage='ward', pooling_func=np.mean, distance_threshold=None, compute_distances=False)`。
- 「Agglomerate features. Recursively merges pair of clusters of features.」對**特徵**而非樣本做 agglomerative clustering。
- `linkage` 預設 `'ward'`；「"ward" minimizes the variance of the clusters being merged」；也可 complete、average、single。`metric` 若 linkage 為 ward 只接受 euclidean／l2。
- `pooling_func`（預設 `np.mean`）把同一群的特徵合成一個值，所以 `transform` 後維度＝群數。
- `distance_threshold` 與 `n_clusters` 二擇一；`connectivity` 可給特徵間的鄰接結構（例如影像像素格點）。
- 屬性 `labels_` 的形狀是 (n_features,)，`children_`、`distances_` 可畫 dendrogram。
- 範例：digits 8×8 影像 64 維，`FeatureAgglomeration(n_clusters=32)` 後 `X_reduced.shape == (1797, 32)`。

## 對教學頁面有用的點
- 支持講義 p.54 第 2 點與 p.69：可以對特徵分群（cluster features on the basis of the observations），且能當降維工具。對照 ISLP 12.4：ISLP 也提到可以對 features 做分群。
- 和 PCA 的對比：FeatureAgglomeration 的新特徵是「相似原始特徵的平均」，可解釋性高但限於原特徵的分組；PCA 是所有特徵的線性組合。
- 注意 sklearn 的 `AgglomerativeClustering` 與此類別的差別只在轉置（樣本 vs 特徵），可用一句話說明。
