# Visualizing DBSCAN Clustering（Naftali Harris 部落格）
- URL: https://www.naftaliharris.com/blog/visualizing-dbscan-clustering/
- 講義頁: p.82（錨文字：投影片標題「DBSCAN」）
- 抓取狀態: 部分（`curl`，HTTP 200；2015-01-24 文章；正文全讀，互動視覺化（JavaScript）未執行）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 與 k-means 對比：k-means 把群當作「靠近中心的點」，DBSCAN 把群當作「high-density clumps」。
- 演算法敘述（講義 p.82 幾乎逐字取自此段）：選參數 epsilon 與 minPoints；任選一點，「If there are more than minPoints points within a distance of epsilon from that point, (including the original point itself), we consider all of them to be part of a "cluster".」再對新加入的點檢查同樣條件，遞迴擴張；用完後再選新的任意點。若某點的 epsilon ball 內少於 minPoints 點且不屬於任何群，則為「noise point」。
- Border point 例子：minPoints=4，某點的 epsilon ball 含自己共 3 點；其中另外兩點分屬兩群，各自的 epsilon ball 有 4 點（是 dense 點）。兩群會「fight over」這個點，結果取決於任意的處理順序。互動範例「Example A」用 minPoints=4、epsilon=1.98，中間的點在不同次執行可能歸左群或右群。「This kind of point is known as a "border point"」。
- 視覺化先在資料上鋪一層 epsilon ball，ball 內「more than minPoints」點者著色；「DBSCAN Rings」資料集展示不同大小、不同點數的圓。實際演算法 epsilon 與 minPoints 固定，作者另開放執行中調整，只是為了好玩。

## 對教學頁面有用的點
- 支持講義 p.82 的三步驟敘述與「border point 隨順序歸屬」的現象（與 Wikipedia、sklearn 一致）。互動頁可當自學連結。
- 有錯或有爭議：文中與講義 p.82 寫「**more than** minPoints points … (including the original point itself)」，但同文 border 例子把「4 points in their epsilon balls」在 minPoints=4 時視為 dense，實際用的是 ≥（at least）。講義 p.81（Wikipedia）寫「at least minPts」，sklearn 的實際行為也是 ≥ 且含自己。教學頁面應統一為「至少 minPts 個（含自己）」，並把 p.82 的「more than」視為口語寫法。
