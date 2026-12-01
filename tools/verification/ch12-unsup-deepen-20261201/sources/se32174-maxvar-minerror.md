# PCA objective function: what is the connection between maximizing variance and minimizing error?（Cross Validated / stats.stackexchange）
- URL: https://stats.stackexchange.com/questions/32174/pca-objective-function-what-is-the-connection-between-maximizing-variance-and-m
- 講義頁: p.20（錨文字：「here」，出現在 PVE 恆等式後的「(c.f. here)」）
- 抓取狀態: OK（Stack Exchange API 2.3，HTTP 200；題目 score 50，2012-07-12；API 只回傳 1 則回答：answer 136072（amoeba，score 70，accepted，2015-02-03）；另讀了題目下 6 則留言）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 提問者寫出 $\max_w (Xw)^\top(Xw)$ s.t. $w^\top w=1$，再錯誤地推成「maximize distance from point to line」，問為什麼不是 min。
- 回答設定：$\mathbf X$ 已中心化，$n$ 筆觀察放在列；$\boldsymbol\Sigma=\mathbf X^\top\mathbf X/(n-1)$；$\mathbf w$ 為單位向量。
- 變異觀點：$\mathrm{Var}(\mathbf X\mathbf w)=\mathbf w^\top\mathbf X^\top\mathbf X\mathbf w/(n-1)=\mathbf w^\top\boldsymbol\Sigma\mathbf w$。
- 重建誤差觀點（原文推導）：
  $$\|\mathbf X-\mathbf X\mathbf w\mathbf w^\top\|^2=\mathrm{tr}(\mathbf X\mathbf X^\top)-2\,\mathrm{tr}(\mathbf X\mathbf w\mathbf w^\top\mathbf X^\top)+\mathrm{tr}(\mathbf X\mathbf w\mathbf w^\top\mathbf w\mathbf w^\top\mathbf X^\top)=\text{const}-\mathbf w^\top\mathbf X^\top\mathbf X\mathbf w .$$
  第三項用到 $\mathbf w^\top\mathbf w=1$，所以和第二項合併成一個負號。
- 結論原句：「minimizing reconstruction error amounts to maximizing $\mathbf w^\top\boldsymbol\Sigma\mathbf w$, which is the variance. So minimizing reconstruction error is equivalent to maximizing the variance; both formulations yield the same $\mathbf w$.」
- 留言：whuber 提示「What happens when you consider the smallest eigenvalue first, rather than the largest one?」，並說 PCA 概念上不是一個最佳化程式，「It is an (interesting) mathematical theorem that these directions can be found by solving a sequence of constrained quadratic programs」。

## 對教學頁面有用的點
- 回答只證明**一個方向**（$M=1$）的情況。講義 p.20 的恆等式是 $M$ 個方向的版本，ISLP 式 (12.11) 也是：
  $$\underbrace{\tfrac1n\sum_{j}\sum_i x_{ij}^2}_{\text{資料總變異}}=\underbrace{\sum_{m=1}^M\tfrac1n\sum_i z_{im}^2}_{\text{前 }M\text{ 個 PC 的變異}}+\underbrace{\tfrac1n\sum_j\sum_i\Big(x_{ij}-\sum_{m=1}^M z_{im}\phi_{jm}\Big)^2}_{M\text{ 維近似的 MSE}} .$$
  推廣（筆記者推導）：對任何 $p\times M$ 的單位正交矩陣 $W$，$\|X-XWW^\top\|_F^2=\mathrm{tr}(X^\top X)-\mathrm{tr}(W^\top X^\top XW)$。左邊最小等價於右邊第二項最大，也就是前 $M$ 個方向的投影變異總和最大。頁面可以把回答的單向量推導改成這個矩陣版本。
- 分母差異：回答用 $n-1$，講義與 ISLP 用 $1/n$。恆等式兩邊同乘一個常數，等價關係不受影響。
- 講義 p.20 同一頁把 $M$ 用在兩個地方：一是 $\sum_j\mathrm{Var}(X_j)=\sum_{m=1}^M\mathrm{Var}(Z_m)$ 中 $M=\min(n-1,p)$；二是下一行恆等式中任意截斷的 $M$。頁面應該分開寫，例如用 $r=\min(n-1,p)$ 代表全部。
- 可以用「畢氏定理」說明：每個點到原點的平方距離＝投影長度平方＋到直線的垂直距離平方。總和固定，所以「投影變異最大」和「垂直距離和最小」是同一件事。這也正好化解提問者「為什麼不是 max distance」的誤解。
