# Agglomertive Hierarchical Clustering using Ward Linkage（Stats 506 F18 Group 10 教學，Michigan）
- URL: https://jbhender.github.io/Stats506/F18/GP/Group10.html
- 講義頁: p.78（錨文字：表格中的「Ward」列，描述「The difference between the pre and post variance. It is a variance-minimizing approach…」）
- 抓取狀態: OK（`curl`，HTTP 200；作者 Yuxuan Hu、Ke Li、Anran Meng，2018-12-07；讀了理論段（Ward、CH index）、資料說明、R／Stata 分析與結論、Python 段開頭；Python 段後半略讀）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- Ward 的定義：兩群 A、B 的距離是合併後 sum of squares 的增加量（merging cost）：
  $$\Delta(A,B)=\sum_{i\in A\cup B}\lVert x_i-m_{A\cup B}\rVert^2-\sum_{i\in A}\lVert x_i-m_A\rVert^2-\sum_{i\in B}\lVert x_i-m_B\rVert^2=\frac{n_An_B}{n_A+n_B}\lVert m_A-m_B\rVert^2$$
  「With hierarchical clustering, the sum of squares starts out at zero (because every point is in its own cluster) and then grows as we merge clusters. Ward's method keeps this growth as small as possible.」
- 文中說「Ward's is said to be the most suitable method for quantitative variables」（未附證據）。
- Calinski–Harabasz index：$CH(K)=\frac{B(K)/(K-1)}{W(K)/(n-K)}$，取最大者為群數。
- 案例：Black Friday 資料（550,000 筆交易），以每位顧客在 18 個產品類別的消費比例為特徵、Euclidean 距離、Ward linkage；CH 指數在 $K=2$ 最大（Stata 輸出：2 群 2640.99、3 群 1920.50、4 群 1910.16…），兩群大小 2487／3404（共 5891 位顧客）。用職業等人口變數描述各群。
- 工具：R 用 `cutree(as.hclust(sol), k = 2)` 與 `rect.hclust`（產生 `sol` 的那行程式碼在抓到的 HTML 中沒有顯示，從 `as.hclust` 看來 `sol` 可能不是 `hclust` 物件）、Stata `cluster wardslinkage`、Python `scipy.cluster.hierarchy.linkage(data, method='ward')`。
- 作者自承限制：略過 robustness check。

## 對教學頁面有用的點
- 提供講義 p.78「pre and post variance 的差」的精確公式：$\Delta(A,B)=\frac{n_An_B}{n_A+n_B}\lVert m_A-m_B\rVert^2$。由此可說明為什麼 Ward 與 K-means 目標（within-cluster SS）相近，也說明它偏好合併小群、群大小較平均。
- 也可說明 Ward 需要 Euclidean（sum of squares 定義在 Euclidean 空間），與 sklearn「affinity cannot be varied with Ward」一致。
- 注意（非來源內容，憑背景知識）：R 的 `hclust(method="ward.D")` 與 `"ward.D2"` 不同，後者才對應上述 Ward 準則；Nature 論文（見 nature-mixed-data-benchmark.md）有寫 Ward 對應 `ward.D2`。本頁 R 程式碼沒顯示用哪個函式或 method（抓到的 HTML 中找不到 `ward.D` 字樣），無法核對。
- CH index 在 $K=2$ 最大是常見現象，不代表真有兩群；可作為「指標選群數要謹慎」的例子（此為評論，非原文主張）。
