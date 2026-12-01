# Fuzzy clustering（Wikipedia）
- URL: https://en.wikipedia.org/wiki/Fuzzy_clustering
- 講義頁: p.60（錨文字：「fuzzy clustering」，句子「no observation belongs to more than one cluster (In contrast to fuzzy clustering)」）
- 抓取狀態: OK（`curl` 取 `action=raw`，HTTP 200；revid 1371810982，2026-08-28T16:11:31Z；正文全讀，References 未讀）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 「Fuzzy clustering (also referred to as soft clustering or soft k-means) is a form of clustering in which each data point can belong to more than one cluster.」
- Hard clustering：每點恰屬一群。fuzzy 的蘋果例子：red 0.5、green 0.5。文中說這些值「are normalized between 0 and 1; however, they do not represent probabilities, so the two values do not need to add up to 1」。
- Fuzzy C-means（FCM）：Dunn 1973 提出、Bezdek 1981 改進。步驟類似 k-means：選群數、隨機給係數、反覆計算中心與係數直到係數變化小於 $\varepsilon$。
- 加權中心：$c_k=\frac{\sum_x w_k(x)^m x}{\sum_x w_k(x)^m}$，$m$ 控制模糊程度。
- 目標函數：$J(W,C)=\sum_{i=1}^n\sum_{j=1}^c w_{ij}^m\lVert x_i-c_j\rVert^2$，其中 $w_{ij}=1\Big/\sum_{k=1}^c\left(\frac{\lVert x_i-c_j\rVert}{\lVert x_i-c_k\rVert}\right)^{2/(m-1)}$。
- 與 K-means 的關係：K-means 最小化同一目標但 $w_{ij}\in\{0,1\}$；$m\in(1,\infty)$，$m$ 越大越模糊；「In the limit $m\to1$, the memberships … converge to 0 or 1, and the Fuzzy C-means objective coincides with that of K-means.」無先驗時常設 $m=2$。同樣只得 local minimum、依賴初始權重。
- Related：「Using a mixture of Gaussians along with the expectation-maximization algorithm is a more statistically formalized method which includes some of these ideas: partial membership in classes.」
- 應用：bioinformatics（一個基因可受多個 transcription factor 調控，適合多群歸屬）、影像分割、marketing。

## 對教學頁面有用的點
- 支持講義 p.60：K-means 的 $C_k$ 互斥是 hard clustering；fuzzy／soft clustering 允許部分歸屬。可用 $m\to1$ 回到 K-means 的極限，與 GMM 的 $\sigma\to0$ 極限（見 se489459 筆記）並列說明。
- 可把 FCM 與 GMM 對照：兩者都是 soft membership，GMM 的 responsibilities 是後驗機率，FCM 的 membership 由距離比例決定。
- 有錯或有爭議：文中說 membership「do not need to add up to 1」，但同頁給的 FCM 公式 $w_{ij}$ 對 $j$ 加總恰為 1（標準 FCM 有 $\sum_j w_{ij}=1$ 的約束）。不要求和為 1 的是 possibilistic c-means 等變體。教學頁面引用時應以 FCM 公式為準。
