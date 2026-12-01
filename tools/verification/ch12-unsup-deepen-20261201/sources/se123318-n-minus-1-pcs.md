# Why are there only n−1 principal components for n data if the number of dimensions is ≥ n?（Cross Validated / stats.stackexchange）
- URL: https://stats.stackexchange.com/questions/123318/why-are-there-only-n-1-principal-components-for-n-data-if-the-number-of-dime
- 講義頁: p.12（錨文字：「at most」，出現在「There are at most $\min(n-1,p)$ principal components」）
- 抓取狀態: OK（Stack Exchange API 2.3，HTTP 200；題目 score 31，2014-11-09；讀了全部 2 則回答：answer 123349（gung，score 33，未被採納，最後編輯 2020-10-22）、answer 469522（score 9，2020-05-31）；另讀了題目下 5 則最高票留言）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 題目：維度 $d\ge N$ 時，為什麼最多只有 $N-1$ 個非零特徵值的特徵向量？例子：10 張影像，每張 $640\times480=307{,}200$ 維。
- **留言（amoeba，score 9）給出幾何直覺**：「Imagine $N=2$ points in 2D or in 3D … two points always lie on a line … your points only occupy 1-dimensional subspace.」whuber（score 4）補充：「two points determine a line, three points determine a plane … $N$ points determine an $N-1$ dimensional Euclidean space.」
- **留言（ttnphns，score 2）點出是中心化吃掉一個維度**：「It is centering that destroys one dimension.」沒有中心化時，$N=2$ 個點加上原點一般會張成平面；中心化後原點落在兩點連線中點，只剩一條直線。
- **回答 123349（gung）**：以 $X=\begin{bmatrix}1&1&1\\2&2&2\end{bmatrix}$（3 維中的 2 個點）為例。中心移到 $(1.5,1.5,1.5)$，PC1 沿對角線，之後「There is no remaining variation, so there cannot be any more principal components.」結論：「With $N=2$ data, we can fit (at most) $N-1=1$ principal components.」該回答開頭說 PCA 會「squeezes and/or stretches the axes to make them equal in length」，這指的是標準化，不是 PCA 本身必要的步驟，說法不精確。
- **回答 469522（代數證明）**：令 $X$ 為 $d\times n$（每欄一筆觀察）。中心化後 $\sum_i x_i=0$，所以 $x_1=-\sum_{i\ge2}x_i$，得到 $\mathrm{rank}(X)\le n-1$；又 $\mathrm{rank}(XX^\top)=\mathrm{rank}(X)\le n-1$，所以 $XX^\top$ 最多 $n-1$ 個非零特徵值。
- 留言（GrokingPCA，score 0）提出疑問：$N$ 筆、$N$ 維時中心化後不是仍有 $N$ 個特徵向量嗎？討論串中沒有正式回答。

## 對教學頁面有用的點
- **$\min(n-1,p)$ 的完整理由**（綜合回答 469522 與留言）：中心化後 $\mathbf 1^\top X=0$，所以 $X$ 的列空間維度最多 $n-1$；$X$ 只有 $p$ 欄，所以秩最多 $p$。因此 $\mathrm{rank}(X)\le\min(n-1,p)$，非零特徵值（非零變異的主成分）最多這麼多個。
- 回答 GrokingPCA 的疑問（筆記者整理）：特徵向量仍然有 $p$ 個（$S$ 是 $p\times p$ 對稱矩陣），但當 $p>n-1$ 時，其中至少 $p-(n-1)$ 個的特徵值為 0，對應的得分全為 0。ISLP 和講義說的「principal components」實際上指**非零變異**的那些。Wilkinson 的講義也說，若 $\mathrm{rank}(S)=r<p$，第 $r+1$ 到第 $p$ 個得分「are meaningless, as they will all be zero」。
- 講義寫「at most」，ISLP（12.2.4 節「Deciding How Many Principal Components to Use」）寫「In general, an $n\times p$ data matrix $X$ has $\min(n-1,p)$ distinct principal components」。「at most」比較精確：變數之間若有線性相依（例如 Wilkinson 的足球例子 $W+D+L=38$），非零主成分會更少。
- 2 點 / 3 點的幾何例子很適合做成頁面上的小圖或小互動。
