# 2021年資料科學家必備分群法：HDBSCAN簡介（Medium，axk51013）
- URL: https://axk51013.medium.com/2021%E5%B9%B4%E8%B3%87%E6%96%99%E7%A7%91%E5%AD%B8%E5%AE%B6%E5%BF%85%E5%82%99%E5%88%86%E7%BE%A4%E6%B3%95hdbscan%E7%B0%A1%E4%BB%8B-fba8287e666c
- 講義頁: p.84（錨文字：投影片上印出的 URL，分四行；標題「Hierarchical DBSCAN (HDBSCAN)」）
- 抓取狀態: 失敗（`curl` 加瀏覽器 User-Agent：HTTP 403，Cloudflare「Just a moment...」挑戰頁；WebFetch：HTTP 403。Wayback Machine 查詢被本機權限分類器拒絕，未繞過。標題由 URL slug 解碼而來，作者、日期、內文都未讀到）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 原文無法讀取，不記錄內容。

### 替代來源（非講義連結，僅供核對講義 p.84–85 說法）
1. hdbscan 官方文件「How HDBSCAN Works」（https://hdbscan.readthedocs.io/en/latest/how_hdbscan_works.html ，HTTP 200，© 2016 McInnes、Healy、Astels）：
   - 「It extends DBSCAN by converting it into a hierarchical clustering algorithm, and then using a technique to extract a flat clustering based in the stability of clusters.」（講義 p.84 第二句即此句前半）
   - 五步：Transform the space（依密度）→ Build the minimum spanning tree → Construct a cluster hierarchy of connected components → Condense the cluster hierarchy based on minimum cluster size → Extract the stable clusters from the condensed tree。
   - core distance $\text{core}_k(x)$：到第 $k$ 近鄰的距離；mutual reachability distance $d_{\text{mreach-}k}(a,b)=\max\{\text{core}_k(a),\text{core}_k(b),d(a,b)\}$。效果是「lower the sea level」：稠密點之間距離不變，稀疏點被推開至少到其 core distance。範例用 $k=5$，並說 core distance 的圓「touches the sixth nearest neighbor (counting the point itself)」。
   - MST：以 mutual reachability 為權重的完全圖，用 Prim 演算法（或 Dual Tree Boruvka）建 MST；把 MST 的邊由小到大排序、用 union-find 合併，得到 single linkage 樹（到此為 robust single linkage）。
   - DBSCAN 相當於在這棵樹上用一條水平線切（$\varepsilon$），並把切出的 singleton 當 noise；固定切線等於固定一個密度水準。
   - Condensed tree：給定 minimum cluster size，在每次分裂時若一邊少於此數，就視為「points falling out of a cluster」，大的一邊沿用父群身分；兩邊都夠大才算真正分裂。
   - 穩定度選群：用 $\lambda=1/\text{distance}$；每群有 $\lambda_{\text{birth}}$、$\lambda_{\text{death}}$，每點有離開該群的 $\lambda_p$；stability $=\sum_{p\in\text{cluster}}(\lambda_p-\lambda_{\text{birth}})$。從葉往根：若子群 stability 總和大於本群，本群 stability 改為子群總和；否則選本群並取消其所有後代。直覺是選 condensed tree 圖上「墨水面積最大」且互不為祖孫的群。不在任何選中群的點標為 noise（-1）；把 $\lambda_p$ 正規化可得 membership strength（`probabilities_`）。
   - 範例輸出的參數：`min_cluster_size=5, min_samples=None`。
2. hdbscan 官方文件「Comparing Python Clustering Algorithms」（https://hdbscan.readthedocs.io/en/latest/comparing_clustering_algorithms.html ，HTTP 200）：
   - 講義 p.56 的四項準則（Don't be wrong!／Intuitive Parameters／Stable Clusters／Performance）、p.81 第一點（DBSCAN「is also the first actual clustering algorithm … leaves sparse background classified as 'noise'」）、p.83 的四點、p.85 的「Instead of taking an epsilon value … min_cluster_size … falling out of a cluster … This trades an unintuitive parameter for one that is not so hard to choose for EDA」、p.101 的 mean shift 敘述，都與此文件逐字或近乎逐字相同（推論：此文件是講義這幾頁的實際來源）。
   - 此文件對 DBSCAN 的說法是「In practice DBSCAN is related to agglomerative clustering」，不是 spectral clustering。
   - HDBSCAN 的 Intuitive parameters 一點：「The only remaining parameter is min_samples inherited from DBSCAN … Sadly min_samples is not that intuitive; HDBSCAN is not that sensitive to it … but this remains the biggest weakness of the algorithm.」

## 對教學頁面有用的點
- Medium 原文無法核對，頁面不要引用它的具體內容；連結可保留在收合區並註明「外部中文介紹」。
- HDBSCAN 的核心流程（core distance → mutual reachability → MST → condensed tree → stability/EOM）可依上方替代來源與 sklearn User Guide 撰寫。
- 有錯或有爭議：
  1. 講義 p.85 說 HDBSCAN 不用 ε 和 minPts，只用 min_cluster_size；替代來源與 sklearn 都說 min_samples 仍保留（sklearn 預設等於 min_cluster_size）。
  2. core distance 的「第 k 近鄰」算法兩份文件差一：hdbscan 文件 $k=5$ 時「touches the sixth nearest neighbor (counting the point itself)」；sklearn User Guide 說是「min_samples th-nearest neighbor, counting itself」（$k=5$ 時是含自己的第 5 個）。本次未實測，兩者並陳，不下結論。
