# DBSCAN（Wikipedia）
- URL: https://en.wikipedia.org/wiki/DBSCAN
- 講義頁: p.81（錨文字：投影片上印出的 URL「https://en.wikipedia.org/wiki/DBSCAN」）
- 抓取狀態: OK（`curl` 取 `index.php?title=DBSCAN&action=raw`，HTTP 200；revid 1388331602，2026-11-27T17:27:02Z；正文全讀（Complexity、Extensions、Availability 另以未截斷方式重讀），含 notelist 註腳 efn「minpts」；References 未讀）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- Ester、Kriegel、Sander、Xu 於 1996（KDD-96）提出；2014 年獲 SIGKDD Test of Time Award。不假設群的參數形式，不需事先指定群數。
- 定義（Preliminary）：
  - core point：「A point $p$ is a core point if at least minPts points are within distance $\varepsilon$ of it (including $p$).」
  - directly reachable：$q$ 在 core point $p$ 的 $\varepsilon$ 內；「Points are only said to be directly reachable from core points.」
  - reachable：存在路徑 $p_1=p,\dots,p_n=q$，每步 directly reachable；因此路徑上除了 $q$ 以外都必須是 core point。
  - outliers／noise：「All points not reachable from any other point」。
  - cluster：core point 加上所有可由它 reach 的點（core 或 non-core）；non-core 點構成群的「edge」，「since they cannot be used to reach more points」。
  - reachability 不對稱，所以另定義 density-connected：存在 $o$ 使 $p,q$ 都可由 $o$ reach（對稱）。群滿足：群內點兩兩 density-connected；可由群內點 density-reach 的點也在群內（maximality）。
- 註腳：minPts 直覺上是最小群大小，但 DBSCAN 可產生更小的群；「A DBSCAN cluster consists of at least one core point. As other points may be border points to more than one cluster, there is no guarantee that at least minPts points are included in every cluster.」
- Pseudocode（依 Schubert et al. 2017 TODS）：對每個未標記點做 `RangeQuery`（$\text{dist}\le\varepsilon$，包含自己）；`|N| < minPts` 先標 Noise；否則開新群，seed set $S=N\setminus\{P\}$，擴張時 Noise 改成 border、已標記則略過，`|N| ≥ minPts` 才把鄰居併入 seed set。
- Abstract algorithm：(1) 找每點的 $\varepsilon$ 鄰居，辨識 core points；(2) 在鄰接圖上找 core points 的 connected components（忽略 non-core）；(3) non-core 點若是某群的 $\varepsilon$ 鄰居就指派過去，否則為 noise。
- 最佳化觀點（Beer et al. 2023）：在群內任兩點 density-connected 的條件下最小化群數；$d_{db}(p,q)$ 是使 $p,q$ density-connected 的最小 $\varepsilon$。
- 複雜度：每點一次 region query；有索引時平均 $O(n\log n)$，最壞 $O(n^2)$；物化距離矩陣需 $O(n^2)$ 記憶體，非矩陣實作只需 $O(n)$。
- 優點：不需群數；可找任意形狀（甚至被另一群包圍的群）；minPts 減輕 single-link effect；有 noise 概念；「mostly insensitive to the ordering of the points」，但邊界點可能隨順序換群。
- 缺點：「DBSCAN is not entirely deterministic: border points that are reachable from more than one cluster can be part of either cluster, depending on the order the data are processed.」對 core 與 noise 是 deterministic。DBSCAN* 把 border points 當 noise，得到完全 deterministic 的結果。高維時 Euclidean 距離受 curse of dimensionality 影響；密度差異大的資料無法用單一 minPts–$\varepsilon$；資料尺度不明時 $\varepsilon$ 難選。
- 參數選擇：minPts ≥ D+1；minPts=1 無意義（每點都是 core）；minPts ≤ 2 等同 single linkage 在高度 $\varepsilon$ 切 dendrogram，所以至少 3；經驗法則 minPts = 2·dim，資料大、雜訊多或重複多時加大。$\varepsilon$ 用 k-distance graph（$k=\text{minPts}-1$，由大到小排序）找 elbow；一般偏好小的 $\varepsilon$。距離函數的選擇與 $\varepsilon$ 綁在一起（地理資料可用 great-circle distance）。
- OPTICS 以最大值取代 $\varepsilon$；HDBSCAN*「no longer has the notion of border points. Instead, only the core points form the cluster.」
- 與 spectral clustering 的關係：「A spectral implementation of DBSCAN is related to spectral clustering in the trivial case of determining connected graph components — the optimal clusters with no edges cut.」但計算可達 $O(n^3)$ 且要選特徵向量數，「For performance reasons, the original DBSCAN algorithm remains preferable to its spectral implementation.」
- 實作：sklearn（Minkowski metrics、kd／ball tree，最壞二次記憶體）、R `dbscan`（含 DBSCAN*、HDBSCAN*、OPTICS）、ELKI 等；不同實作速度差異可達 1.4 秒 vs 13803 秒。

## 對教學頁面有用的點
- 講義 p.81 的定義「at least minPts points are within distance ε of it (including p)」與 Wikipedia 逐字一致，可直接採用。
- 邊界點分配：同時可由兩群到達的 border point 依處理順序歸入先建立的群；core 與 noise 不受順序影響。可引用此句並配合 sklearn 筆記中的本機實驗。
- 「minPts ≤ 2 等同 single linkage 切在 ε」是連接講義 p.80（single linkage）與 p.81（DBSCAN）的好橋樑。
- 「每群不保證至少 minPts 點」是常見誤解，適合放收合區。
- 有錯或有爭議：
  1. 同一頁的 Abstract algorithm 寫「identify the core points with more than minPts neighbors」，與 Preliminary 的「at least minPts … (including p)」及 pseudocode 的 `|N| ≥ minPts` 不一致；以後兩者為準。
  2. 講義 p.83「DBSCAN can be seen as special (efficient) variant of spectral clustering」比 Wikipedia 強：Wikipedia 只說在找 connected components 的 trivial case 下有關，且 spectral 實作更慢。另外，講義 p.83 其餘四點與 hdbscan 文件「Comparing Python Clustering Algorithms」逐字相同，而該文件說的是「In practice DBSCAN is related to agglomerative clustering」（single linkage on the transformed space），不是 spectral（見 medium-hdbscan-axk51013.md 的替代來源段）。
