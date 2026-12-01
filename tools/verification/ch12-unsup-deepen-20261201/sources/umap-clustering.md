# Using UMAP for Clustering（umap-learn 0.6.0 documentation）
- URL: https://umap-learn.readthedocs.io/en/latest/clustering.html
- 講義頁: p.53（錨文字：「for clustering purpose」，在 "Generally, we do not use t-SNE for clustering purpose"）
- 抓取狀態: OK。`curl` HTTP 200，全文讀過（文字與程式碼輸出數字；圖未渲染）。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 立場："UMAP can be used as an effective preprocessing step to boost the performance of density based clustering. This is somewhat controversial, and should be attempted with care."
- 引 StackOverflow 上關於 t-SNE 結果分群的討論，並說 "Many of the points of concern raised there are salient for clustering the results of UMAP. The most notable is that UMAP, like t-SNE, does not completely preserve density. UMAP, like t-SNE, can also create false tears in clusters, resulting in a finer clustering than is necessarily present in the data."
- MNIST 例（`fetch_openml('mnist_784')`，784 維；頁面沒寫樣本數，OpenML 此版本為 70,000 張屬外部常識）：
  - K-Means（k=10，在原 784 維）：ARI 0.367、AMI 0.496。K-Means 假設近球形群，"most of the rest of the data looks somewhat arbitrarily carved up"。
  - HDBSCAN（先 PCA 到 50 維，`min_samples=10, min_cluster_size=500`）：ARI 0.054、AMI 0.198；只看被分群的點 ARI 0.998、AMI 0.994，但只有 17.08% 的點被分群（其餘標為 noise）。原因："HDBSCAN tends to suffer from the curse of dimensionality: high dimensional data requires more observed samples to produce much density"。
  - UMAP 降維後再 HDBSCAN：用與視覺化不同的參數——`n_neighbors=30`（預設 15 加倍；"small values will focus more on very local structure and are more prone to producing fine grained cluster structure that may be more a result of patterns of noise"）、`min_dist=0.0`（"we actually want to pack points together densely"）、`n_components=2`、`random_state=42`。結果 ARI 0.924、AMI 0.903；被分群點 ARI 0.932、AMI 0.919；分群比例 99.16%。
- "One advantage of UMAP for this is that it doesn't require you to reduce to only two dimensions – you can reduce to 10 dimensions instead since the goal is to cluster, not visualize"；"in general you should explore different embedding dimension options"。
- "this embedding was for clustering purposes only, and we will go back to the original embedding for visualization purposes"——分群用與視覺化用的嵌入分開。

## 對教學頁面有用的點
- 講義把本頁連在「Generally, we do not use t-SNE for clustering purpose」並接 "UMAP on the other hand can be used as a preprocessing methods"。本頁**支持**「UMAP 可作為 density-based clustering 的前處理」，但同時明說 "somewhat controversial"，而且坦承 UMAP 與 t-SNE 有同樣兩個問題（不保密度、會製造假的裂縫）。頁面應呈現這個保留，而不是寫成「UMAP 可以分群、t-SNE 不行」。
- UMAP 能當前處理的實務理由（本頁可支持）：可降到 2 以外的維度（如 10 維）、可針對分群改參數（較大 `n_neighbors`、`min_dist=0`）。
- MNIST 數字可做具體例子：HDBSCAN 在 50 維只敢分 17% 的點；UMAP 2 維後分 99%，ARI 從 0.054 升到 0.924。這也是「高維密度稀薄（curse of dimensionality）」的好例子，可呼應 ISLP 對高維距離的討論。
- 評估用 ARI、AMI，需要有標籤；本頁是「已知答案時驗證管線」的示範，實務無標籤時要另行驗證——可作為頁面的提醒。
