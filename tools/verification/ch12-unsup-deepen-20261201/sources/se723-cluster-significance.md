# How can I test whether my clustering of binary data is significant?（Cross Validated）
- URL: https://stats.stackexchange.com/questions/723/how-can-i-test-whether-my-clustering-of-binary-data-is-significant
- 講義頁: p.89（錨文字：「assigning a p-value to a cluster」，句子「There exist a number of techniques for assigning a p-value to a cluster in order to assess whether there is more evidence for the cluster than one would expect due to chance」）
- 抓取狀態: OK（Stack Exchange API 2.3：`/questions/723?filter=withbody` 與 `/answers?sort=votes&filter=withbody`，HTTP 200；問題 2010-07-27 建立，score 13；讀了全部 4 則回答：Yorgos 749（15 分）、Peter Smit 758（9 分，accepted）、user88 733（5 分）、Mahsa Alizadeh 539981（0 分）。網頁本身未抓，避免 403）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 問題：購物籃交易的 binary 向量做 k-means，一定會得到結果，「A random matrix would probably also show some clusters.」如何檢定分群是否顯著？
- Peter Smit（accepted）：Monte Carlo 檢定。
  - $H_0$：資料沒有有趣的群結構；$H_1$：有。「interesting」定義為比「具有相同 row 與 column margins 的隨機資料」更有群結構。
  - 檢定統計量：clustering error（群內距離平方和）$T$，原資料值為 $t$。
  - 從 $\Pi_0$ 抽 $n$ 個隨機資料集，empirical p-value $p_{\text{emp}}=\frac{1}{n+1}\left(\sum_{i=1}^n I(t_i\ge t)+1\right)$（原文寫法）。
  - 保持邊際的抽樣用 swap randomization：找兩個對角為 1、另兩角為 0 的 2×2 子矩陣並翻轉，重複到夠隨機（Gionis et al., "Assessing Data Mining Results via Swap Randomization"）。
  - 約束太鬆結論太一般，太緊則必然不顯著；margins 是折衷。
- user88：以平均 silhouette 為統計量，對每欄在列間洗牌產生大量隨機資料集，取得 silhouette 的虛無分布再比較（作者自承沒試過）。
- Yorgos：購物籃問題本來較適合 association rules 或 log-linear models；分群方面列出工具：R `Hmisc::varclus`（變數分群）、`fpc::clusterboot`（clusterwise stability，bootstrap）、`fpc::cluster.stats`、silhouette／`optsil`、gap statistic 估群數、EM 用 cross-validation 決定群數（多次初始化、比較 log-likelihood）。
- Mahsa Alizadeh：只看平均 silhouette 不夠，某些群全為負值時平均仍可能很高。

## 對教學頁面有用的點
- 支持講義 p.89「可為群指定 p-value，但沒有共識」：提供兩種可操作的思路——(1) permutation／Monte Carlo 虛無分布（保邊際的 swap randomization 或欄內洗牌），(2) bootstrap 穩定度（`clusterboot`）。並點出關鍵在虛無模型怎麼選。
- 可與 ISLP 12.4.3「Validating the clusters obtained」與講義 p.90「clustering 對擾動不穩健」連結：穩定度檢查是另一種驗證。
- 有錯或有爭議：
  1. 方向疑慮：統計量是 clustering error（越小越有群結構），$H_1$ 是「原資料比隨機資料更有群結構」，所以 p-value 應計 $I(t_i\le t)$；原文寫 $I(t_i\ge t)$，看起來方向寫反（此為推論；原作者也可能另有定義，但答案中未說明）。
  2. 答案末段（「For example, if we consider all data sets with the same row and column margins … Then we can calculate the emperical p-value by the formula」）沒有寫完。
  3. 這些都不是講義所說的 ESL 方法；ESL 的參考需另查。
