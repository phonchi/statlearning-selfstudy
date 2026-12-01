# Visualizing K-Means Clustering（Naftali Harris 部落格）
- URL: https://www.naftaliharris.com/blog/visualizing-k-means-clustering/
- 講義頁: p.65（錨文字：投影片標題「Example」）
- 抓取狀態: 部分（`curl`，HTTP 200；2014-01-19 文章；正文全讀。互動視覺化是 JavaScript，未執行）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 例子：網站裝置螢幕寬高會形成三團（手機、平板、桌機）。
- 演算法兩步交替：Reassign Points（指派到最近 centroid）與 Update Centroids（重算平均），直到 centroid 不動，等同點不再換群。視覺化用 Voronoi diagram 顯示每個 centroid 的勢力範圍。
- 收斂證明概要：「The sum of squared distances between each point and its centroid strictly decreases in both the Reassign Points and Update Centroids steps, and there are only finitely many cluster configurations」。實務上幾乎線性時間；有刻意構造的例子需要指數時間。
- 收斂結果不唯一、依初始值而定：三團資料放四個 centroid，哪一團被分兩半取決於初始化；實務上多次初始化取最好。
- 空群：可能有 centroid 一個點都分不到（被其他 centroid 包圍）。處理方式依實作而異（保留、刪除、隨機重置）；沒處理的實作會出現 0/0 錯誤。
- 初始化：從資料隨機挑 $k$ 點時，$k$ 個中心各落在不同真群的機率約 $k!/k^k\approx e^{-k}\sqrt{2\pi k}$（Stirling），很快趨近 0。「farthest」heuristic：每個新中心選離已選中心最遠的點。k-means++：以「與最近已選中心的距離平方」成比例的機率抽下一個中心；作者證明其期望次佳性最多是 $\log(k)$ 倍（原文寫「in expectation is suboptimal by at most a log(k) factor」）。
- 適用：大小相近、形狀規則的群；Smiley 資料（臉的外輪廓）失敗；只能用於 Euclidean 空間。k-medians、k-medoids、k-means++、GMM 的 EM 都共享「點應靠近群中心」的想法。

## 對教學頁面有用的點
- 支持講義 p.64「目標函數每步下降、不保證全域最小」與 p.67–68「不同初始值得到不同 local optima」。$k!/k^k$ 的計算可作為「為什麼隨機初始化常失敗、要用 k-means++ 或 nstart」的量化說明。
- 「空群」問題是 ISLP 沒提的實作細節，可放收合區。
- 原文的 k-means++ 保證：Arthur & Vassilvitskii 的結果是期望值為 $O(\log k)$ 倍最佳，文中寫法簡化，引用時寫成「$O(\log k)$」較精確。
