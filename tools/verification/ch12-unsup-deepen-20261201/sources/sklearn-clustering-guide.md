# 2.3. Clustering（scikit-learn User Guide）
- URL: https://scikit-learn.org/stable/modules/clustering.html
- 講義頁: p.57（錨文字：投影片上印出的 URL；該頁內容是 sklearn 的演算法比較圖）
- 抓取狀態: 部分（`curl`，HTTP 200；頁面標示 scikit-learn 1.9.1 documentation。讀了：開頭 Input data、2.3.1 方法總覽表、2.3.2 K-means（含 Mini Batch）、2.3.3 Affinity Propagation、2.3.4 Mean Shift、2.3.5 Spectral、2.3.6 Hierarchical（2.3.6.1–2.3.6.3 開頭、2.3.6.5 Bisecting K-Means）、2.3.7 DBSCAN、2.3.8 HDBSCAN、2.3.9 OPTICS、2.3.11 評估全部九小節。未讀：2.3.6.3 connectivity 後段與 2.3.6.4 Varying the metric、2.3.10 BIRCH、2.3.12 以後。補充核對：同版本 API 頁 `sklearn.cluster.DBSCAN`、`sklearn.cluster.HDBSCAN`（非講義連結），以及本機 scikit-learn 1.6.1 的小實驗）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）

### 方法總覽表（2.3.1）
| Method | Parameters | Scalability | Usecase | Geometry |
|---|---|---|---|---|
| K-Means | number of clusters | Very large n_samples, medium n_clusters（MiniBatch） | General-purpose, even cluster size, flat geometry, not too many clusters, inductive | Distances between points |
| Affinity propagation | damping, sample preference | Not scalable with n_samples | Many clusters, uneven size, non-flat, inductive | Graph distance |
| Mean-shift | bandwidth | Not scalable with n_samples | Many clusters, uneven size, non-flat, inductive | Distances between points |
| Spectral clustering | number of clusters | Medium n_samples, small n_clusters | Few clusters, even size, non-flat, transductive | Graph distance |
| Ward hierarchical | number of clusters or distance threshold | Large n_samples and n_clusters | Many clusters, connectivity constraints, transductive | Distances between points |
| Agglomerative | n_clusters or distance threshold, linkage, distance | Large | Many clusters, connectivity constraints, non Euclidean distances, transductive | Any pairwise distance |
| DBSCAN | neighborhood size | Very large n_samples, medium n_clusters | Non-flat, uneven sizes, outlier removal, transductive | Distances between nearest points |
| HDBSCAN | minimum cluster membership, minimum point neighbors | large n_samples, medium n_clusters | Non-flat, uneven sizes, outlier removal, transductive, hierarchical, variable cluster density | Distances between nearest points |
| OPTICS | minimum cluster membership | Very large n_samples, large n_clusters | Non-flat, uneven sizes, variable density, outlier removal, transductive | Distances between points |
| Gaussian mixtures | many | Not scalable | Flat geometry, good for density estimation, inductive | Mahalanobis distances to centers |
| BIRCH | branching factor, threshold, optional global clusterer | Large | Large dataset, outlier removal, data reduction, inductive | Euclidean |
| Bisecting K-Means | number of clusters | Very large n_samples, medium n_clusters | General-purpose, even size, flat, no empty clusters, inductive, hierarchical | Distances between points |
- 「KMeans can be seen as a special case of Gaussian mixture model with equal covariance per component.」
- 「Transductive clustering methods (in contrast to inductive clustering methods) are not designed to be applied to new, unseen data.」
- AffinityPropagation、SpectralClustering、DBSCAN 可直接吃 (n_samples, n_samples) 相似度矩陣。

### K-means（2.3.2）
- 目標（inertia／within-cluster sum-of-squares）：$\sum_{i=0}^{N-1}\min_{\mu_j\in C}\lVert x_i-\mu_j\rVert^2$。centroid「are not, in general, points from X」。
- inertia 的缺點：假設群是 convex、isotropic，對 elongated 或不規則 manifold 表現差；不是 normalized metric，高維時距離膨脹（curse of dimensionality），先做 PCA 可緩解。
- Lloyd's algorithm：初始化、指派到最近中心、更新為平均，直到中心移動小於門檻。sklearn 的停止條件是「centroids move less than the tolerance」，不是目標函數相對下降。
- 「K-means is equivalent to the expectation-maximization algorithm with a small, all-equal, diagonal covariance matrix.」
- 一定收斂但可能是 local minimum，取決於初始化；`init='k-means++'` 讓初始中心彼此遠離。`sample_weight=2` 等同複製一份樣本。
- MiniBatchKMeans：每次抽 $b$ 個樣本，以 streaming average 逐樣本更新中心；較快，品質略差。

### Mean Shift（2.3.4）
- 「aims to discover blobs in a smooth density of samples」，centroid-based；更新 $x^{t+1}=x^t+m(x^t)$，flat kernel 時 $m(x)=\frac{1}{|N(x)|}\sum_{x_j\in N(x)}x_j-x$，一般 kernel 時 $m(x)=\frac{\sum K(x_j-x)x_j}{\sum K(x_j-x)}-x$。sklearn 的 $K$ 是 flat（鄰域內 1、外 0）。
- 自動決定群數；關鍵參數 `bandwidth`，未設定時用 `estimate_bandwidth` 估計。需要多次 nearest-neighbor 搜尋，擴展性差。後處理會刪除近似重複的中心。新樣本指派到最近的 centroid。

### Spectral clustering（2.3.5）
- 對 affinity matrix 做低維嵌入，再在特徵向量空間做（例如）KMeans。需事先指定群數；適合少數群。兩群時解 normalized cuts 的 convex relaxation。
- 若輸入是距離而非相似度，問題會 singular，建議 heat kernel：`similarity = np.exp(-beta * distance / distance.std())`。
- `assign_labels`：`"kmeans"`（細節多但隨機）、`"discretize"`（100% 可重現）、`"cluster_qr"`（確定性）。

### Hierarchical（2.3.6）
- Ward「minimizes the sum of squared differences within all clusters. It is a variance-minimizing approach and in this sense is similar to the k-means objective function but tackled with an agglomerative hierarchical approach.」complete：最大距離；average：平均距離；single：最近距離。
- 「Agglomerative cluster has a "rich get richer" behavior that leads to uneven cluster sizes. In this regard, single linkage is the worst strategy, and Ward gives the most regular sizes. However, the affinity (or distance used in clustering) cannot be varied with Ward, thus for non Euclidean metrics, average linkage is a good alternative. Single linkage, while not robust to noisy data, can be computed very efficiently … Single linkage can also perform well on non-globular data.」
- 無 connectivity 約束時每步考慮所有可能合併，計算昂貴；加 connectivity matrix 後可擴展。
- FeatureAgglomeration「uses agglomerative clustering to group together features that look very similar, thus decreasing the number of features」。
- Bisecting K-Means（2.3.6.5）：divisive hierarchical 的 KMeans 變體，反覆把一群切兩半直到達到目標群數；不會產生空群；`bisecting_strategy="largest_cluster"`（點最多）或 `"biggest_inertia"`；群數大時比 KMeans 有效率，結果有層級結構。

### DBSCAN（2.3.7）
- User Guide 定義：「a core sample as being a sample in the dataset such that there exist min_samples other samples within a distance of eps」。cluster＝遞迴連接的 core samples，加上屬於其鄰居的 non-core samples（在邊緣）。「Any sample that is not a core sample, and is at least eps in distance from any core sample, is considered an outlier」，標記為 -1。
- `min_samples` 主要控制對 noise 的容忍；`eps` 很關鍵，通常不能用預設值；太小則大部分點是 noise，太大則群被合併；可用 nearest-neighbor distance plot 的 knee 選。
- 順序相依：「The DBSCAN algorithm is deterministic, always generating the same clusters when given the same data in the same order.」core samples 的群歸屬不變，但群的標籤號碼依出現順序；更重要的是 non-core sample 若同時距兩個不同群的 core sample 小於 eps，「is assigned to whichever cluster is generated first in a pass through the data」。由三角不等式，那兩個 core 必然相距大於 eps，否則會在同一群。
- 實作用 ball tree／kd-tree；無法用樹時（例如 sparse）會建完整 $n^2$ 相似度矩陣。替代：OPTICS + `extract_dbscan`、預先算 sparse radius neighborhood graph 配 `metric='precomputed'`、去重或 BIRCH 壓縮後用 `sample_weight`。

### HDBSCAN（2.3.8）
- DBSCAN 假設密度門檻全域一致，難以處理密度不同的群；HDBSCAN「explores all possible density scales」。實作改編自 scikit-learn-contrib/hdbscan（McInnes & Healy 2017）。
- core distance：$d_c(x_p)$ 為「the distance to its min_samples th-nearest neighbor, counting itself」。mutual reachability distance：$d_m(x_p,x_q)=\max\{d_c(x_p),d_c(x_q),d(x_p,x_q)\}$。
- 以 $d_m$ 為邊權的完整圖 $G_{ms}$；刪掉權重大於 $\varepsilon$ 的邊得 $G_{ms,\varepsilon}$，其 connected components 等同以 min_samples 與 $\varepsilon$ 執行 DBSCAN*（Campello et al. 2013 的修改版 DBSCAN）。
- 演算法：取 $G_{ms}$ 的 MST；每個頂點加 self edge，權重為其 core distance；從最大權重的邊開始刪（同權重同時刪）；被切開且至少有一條邊的連通塊得到群標籤，否則標為 noise；重複直到沒有連通塊。結果是固定 min_samples 下所有 DBSCAN* 分割的階層，因此不需要 $\varepsilon$，只依賴「a more robust hyperparameter」min_samples。
- `min_cluster_size`：階層中少於此數的 component 視為 noise；實務上可設 `min_cluster_size = min_samples`。
- API（1.9.1）預設：`min_cluster_size=5`、`min_samples=None`（＝min_cluster_size）、`cluster_selection_epsilon=0.0`、`cluster_selection_method='eom'`（Excess of Mass，選最 persistent 的群；另有 `'leaf'`）、`allow_single_cluster=False`、`alpha=1.0`。User Guide 本身沒有 condensed tree 與 stability 的公式。

### OPTICS（2.3.9）
- DBSCAN 的推廣，把 eps 從單一值放寬為範圍；產生 `reachability_` 與 `ordering_`，reachability plot 在某值處切開就得到類似 DBSCAN 的結果；預設以 `xi` 找陡坡抽群。記憶體 $\mathcal{O}(n)$；HDBSCAN 速度較好但記憶體較差。

### 分群評估（2.3.11）
- 任何指標都不應看標籤的絕對值（permutation invariant）。
- 需要 ground truth（labels_true）：Rand index $\text{RI}=\frac{a+b}{C_2^{n}}$ 與 $\text{ARI}=\frac{\text{RI}-E[\text{RI}]}{\max(\text{RI})-E[\text{RI}]}$（RI 範圍 [0,1]，ARI [-0.5,1]；隨機標籤 ARI≈0；RI 常因多數 pair 都「不同群」而接近 1）；MI、NMI $=\frac{\text{MI}}{\text{mean}(H(U),H(V))}$、AMI（「NMI and MI are not adjusted against chance」，群數變多時會變大）；homogeneity $h=1-\frac{H(C|K)}{H(C)}$、completeness $c=1-\frac{H(K|C)}{H(K)}$、V-measure（調和平均；等同用算術平均正規化的 NMI）；Fowlkes–Mallows $\frac{TP}{\sqrt{(TP+FP)(TP+FN)}}$；contingency matrix、pair confusion matrix。上述各節的 Drawbacks 都寫「require the knowledge of the ground truth classes」，但 ARI、MI 可作為比較兩次分群的 consensus measure（對稱）。
- 不需要標籤：silhouette $s=\frac{b-a}{\max(a,b)}$（$a$：同群平均距離，$b$：最近其他群的平均距離；範圍 [-1,1]，0 附近表示群重疊）；Calinski–Harabasz $s=\frac{\mathrm{tr}(B_k)}{\mathrm{tr}(W_k)}\times\frac{n_E-k}{k-1}$（越大越好）；Davies–Bouldin $DB=\frac1k\sum_i\max_{j\ne i}\frac{s_i+s_j}{d_{ij}}$（越小越好，最小 0；用 centroid 距離，限於 Euclidean）。三者的共同缺點：對 convex 群分數較高，對 DBSCAN 一類的密度群不公平。

## 對教學頁面有用的點
- 方法總覽表可做成頁面的「何時用哪個方法」比較表；特別是 inductive vs transductive（DBSCAN、HDBSCAN、spectral、agglomerative 不能直接 predict 新點；K-means、GMM、mean shift 可以）。
- 講義 p.80 的 linkage 比較文字（rich get richer、Ward 最規則、Ward 不能換距離、single 快且適合 non-globular）幾乎逐字來自 2.3.6.1。
- 講義 p.101 對 mean shift 的描述與此頁一致；講義 p.102 的更新公式應對應 $x^{t+1}=x^t+m(x^t)$（該頁 deck12.txt 抽不出公式，需看 PDF 圖）。
- DBSCAN 的順序相依性可直接引用；本機實驗（scikit-learn 1.6.1）確認：一維資料 L={0,0.1,0.2}、mid=1.1、R={2.0,2.1,2.2}，eps=0.95、min_samples=4 時，mid 是兩群共享的 border 點；資料順序為 L,mid,R 時它跟 L 同群，順序為 R,mid,L 時跟 R 同群。
- 評估指標表可分兩欄：需要標籤（RI、ARI、MI、NMI、AMI、homogeneity、completeness、V-measure、FMI）與不需要（silhouette、CH、DB）。
- 有錯或有爭議：
  1. `min_samples` 是否含自己，同一份文件說法不一。User Guide 寫「min_samples **other** samples within a distance of eps」（不含自己）；API 頁寫「The number of samples (or total weight) in a neighborhood for a point to be considered as a core point. **This includes the point itself.**」本機 scikit-learn 1.6.1 實驗：X={0,1,10}、eps=1.5、`min_samples=2` 時點 0 與 1 都是 core（鄰域只有自己和另一點），所以實際行為是**含自己**，User Guide 的「other」是錯的。講義 p.81 的「including p」與實際行為一致。
  2. HDBSCAN 一節寫「Any points whose core distance is less than ε: are at this staged marked as noise」，方向看來寫反了；依 DBSCAN* 的定義，core distance **大於** $\varepsilon$ 的點才是 noise。
  3. 講義 p.85 說 HDBSCAN「Instead of taking an ε value and minPts」只用 min_cluster_size；但 sklearn 仍有 `min_samples`（預設等於 min_cluster_size），User Guide 甚至稱 min_samples 是主要參數。應改寫為「免去 ε，保留 min_samples，新增 min_cluster_size」。
