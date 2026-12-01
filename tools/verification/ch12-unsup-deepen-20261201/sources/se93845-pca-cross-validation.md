# How to perform cross-validation for PCA to determine the number of principal components?（Cross Validated / stats.stackexchange）
- URL: https://stats.stackexchange.com/questions/93845/how-to-perform-cross-validation-for-pca-to-determine-the-number-of-principal-com
- 講義頁: p.22（錨文字：「cross」，出現在「No simple answer to this question, as cross-validation is not easy for this purpose」）
- 抓取狀態: OK（Stack Exchange API 2.3，HTTP 200；題目 score 15，2014-04-15；讀了全部 2 則回答：answer 115477（amoeba，score 26，accepted，2014-09-15 發表，2018-02-28 最後編輯）、answer 115484（cbeleites，score 1）；另讀了 4 則留言。回答中連到的 Bro et al. (2008) 與 Alex Williams 2018 部落格**沒有讀**）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 提問者的做法：LOOCV 逐列刪除一筆觀察，用剩下資料做 PCA，再把刪掉的那筆投影到 $k$ 個主軸上並計算重建誤差（PRESS）。
- **回答 115477 先指出這樣做是錯的**：「What you are doing is wrong: it does not make sense to compute PRESS for PCA like that!」所謂「naive」做法是
  $$\mathrm{PRESS}\overset{?}{=}\sum_{i=1}^n\big\|\mathbf x^{(i)}-\mathbf U^{(-i)}[\mathbf U^{(-i)}]^\top\mathbf x^{(i)}\big\|^2 .$$
  問題在於「we use $\mathbf x^{(i)}$ to compute the prediction $\hat{\mathbf x}^{(i)}$」。回歸可以用 $X$ 預測 $y$，但 PCA 沒有應變數與自變數之分。後果是「PRESS as computed above can decrease with increasing number of components $k$ and never reach a minimum」。
- **正確方向之一：逐格遺漏（element-wise holdout）**：「leave out one dimension of one data point at a time (i.e. $x^{(i)}_j$ instead of $\mathbf x^{(i)}$) … then to predict ("impute") this missing value with PCA」，也可以「randomly hold out some larger fraction of matrix elements, e.g. 10%」。缺點是 PCA with missing values 要用 EM 或 ALS 迭代，計算慢。回答作者引用 Bro et al. (2008)「Cross-validation of component models: a critical look at current methods」做綜述，並在更新中推薦 Alex Williams 2018 的部落格文章（含 Python 實作，用 alternating least squares）。
- **實務替代：逐列遺漏＋逐維預測（pseudoinverse 法）**：
  $$\mathrm{PRESS_{PCA}}=\sum_{i=1}^n\sum_{j=1}^d\Big|x^{(i)}_j-\Big[\mathbf U^{(-i)}\big[\mathbf U^{(-i)}_{-j}\big]^+\mathbf x^{(i)}_{-j}\Big]_j\Big|^2 ,$$
  也就是用 $\mathbf x^{(i)}$ 除了第 $j$ 個座標以外的部分，以最小平方法找出 PC 空間座標 $\hat{\mathbf z}$，再映回原空間取第 $j$ 個座標。
- **近似法（transpose 代替 pseudoinverse）**，可以向量化：
  $$\mathrm{PRESS_{PCA,approx}}=\sum_{i=1}^n\big\|(\mathbf I-\mathbf U\mathbf U^\top+\mathrm{diag}\{\mathbf U\mathbf U^\top\})\mathbf x^{(i)}\big\|^2 .$$
- **2018-02 更新（重要）**：「Above I called one procedure "correct" and another "approximate" but I am not so sure anymore that this is meaningful. Both procedures make sense and I think neither is more correct.」
- 例子（回答中的圖，未重算）：naive 曲線單調下降；Iris 上近似法選 1 個 PC、pseudoinverse 法選 2 個；wine 上 pseudoinverse 法選 3 個，近似法在 3 和 5 之間難以決定。
- 回答 115484（cbeleites）：非監督模型要先想清楚哪些模型自由度不重要（例如旋轉、翻號）；也提醒自動化挑選複雜度「only yield pseudo-objectivity」。
- 留言（amoeba、Kirill）：PLS_Toolbox 程式裡的負號平方後不影響結果。

## 對教學頁面有用的點
- 可以直接回答「PCA 選維度的交叉驗證怎麼做才對」：**不能只把整列拿掉後再用它自己去重建**，因為預測用到了被預測的值，誤差會隨 $k$ 單調下降。要讓被預測的那格**不參與**自己的預測，例如逐格遺漏（或隨機遮住約 10% 的格子）再用 PCA 補值，或用逐列＋逐維的 pseudoinverse 法。
- 與 ISLP 一致：ISLP 12.3 節在 Algorithm 12.1 之後寫「One approach is to randomly leave out a few additional elements from the matrix, and select $M$ based on how well those known values are recovered. This is closely related to the validation-set approach」。這正是逐格遺漏的想法，而且直接把交叉驗證和講義 p.30–37 的矩陣補全連在一起。
- 與講義 p.22 的關係：講義說「cross-validation is not easy for this purpose」，ISLP 12.2.4 節（Deciding How Many Principal Components to Use）說「there is no single (or simple!) answer」，「no well-accepted objective way」。這則回答說明「不容易」的原因（naive PRESS 會偏向選大的 $k$），也給出可行做法。頁面可以寫成「不是不能做，而是必須逐格遺漏或改用補值式驗證」，不要寫成「PCA 不能交叉驗證」。
- 引用時要註明回答作者在 2018 年撤回了「correct／approximate」的區分，不要把 pseudoinverse 法說成唯一正確的方法。
- ISLP 另外指出：若主成分是給監督式模型用的（PCR），維度直接當 tuning parameter 用 CV 選，就沒有上述問題。
