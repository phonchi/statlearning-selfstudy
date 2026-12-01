# Divisive Method for Hierarchical Clustering and Minimum Spanning Tree Clustering（Chih-Ling Hsu 部落格）
- URL: https://chih-ling-hsu.github.io/2017/09/01/Divisive-Clustering
- 講義頁: p.69（錨文字：「divisive clustering」，句子「bottom-up or agglomerative clustering (cf. divisive clustering)」）
- 抓取狀態: OK（`curl`，HTTP 200；2017-09-01 文章；全文讀完）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 「Divisive clustering starts with one, all-inclusive cluster. At each step, it splits a cluster until each cluster contains a point (or there are k clusters).」
- 範例距離矩陣（5 點 a–e）：
  | | a | b | c | d | e |
  |---|---|---|---|---|---|
  | a | 0 | 2 | 6 | 10 | 9 |
  | b | 2 | 0 | 5 | 9 | 8 |
  | c | 6 | 5 | 0 | 4 | 5 |
  | d | 10 | 9 | 4 | 0 | 3 |
  | e | 9 | 8 | 5 | 3 | 0 |
- Step 1（把整體切成兩群）：算每點到其他點的平均距離，最大者先離開成為「新黨」：a 的平均為 $(2+6+10+9)/4=6.75$（b 6.0、c 5.0、d 6.5、e 6.25），所以 a 先出去。接著舊黨每個成員比較 $\alpha$（到舊黨平均距離）與 $\beta$（到新黨平均距離），$\alpha-\beta>0$ 就移到新黨：b 的 $\alpha=(5+9+8)/3=7.33$、$\beta=2$，移出；c、d、e 皆 $<0$。重複直到沒人要移。結果 {a,b} 與 {c,d,e}。
- Step 2：選一群再切。準則可為「成員最多」或「直徑最大」；本例兩者都選 {c,d,e}（直徑 {a,b}=2、{c,d,e}=5）。
- Step 3：重複到每群一點或達到 $k$ 群。
- MST clustering：用 Prim 式做法建立 minimum spanning tree，反覆切斷「inconsistent edge」（最長邊，或比鄰近邊顯著長的邊）得到階層。參考 Gower & Ross (1969)「Minimum spanning trees and single linkage cluster analysis」。

## 對教學頁面有用的點
- 支持講義 p.69 的「agglomerative 之外還有 divisive」。這個「splinter group」切法就是 DIANA（Kaufman & Rousseeuw）的做法，但原文沒有點名 DIANA（此為推論）。
- 範例數字小，可直接放進收合區手算；可對照 sklearn 的 Bisecting K-Means（另一種 divisive 法，用 2-means 切）。
- MST 切最長邊等同 single linkage 的階層（Gower & Ross），可連到 HDBSCAN 用 MST 的做法。
