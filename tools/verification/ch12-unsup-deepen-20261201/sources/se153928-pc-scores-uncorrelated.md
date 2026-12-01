# Why are principal component scores uncorrelated?（Cross Validated / stats.stackexchange）
- URL: https://stats.stackexchange.com/questions/153928/why-are-principal-component-scores-uncorrelated
- 講義頁: p.12（錨文字：「equivalent」，出現在「constraining $Z_2$ to be uncorrelated with $Z_1$ is equivalent to constraining the direction $\Phi_2$ to be orthogonal to $\Phi_1$」）
- 抓取狀態: OK（Stack Exchange API 2.3：`/questions/153928?site=stats&filter=withbody` 與 `/questions/153928/answers?...&sort=votes`，HTTP 200；題目 score 15，2015-05-25；只有 1 則回答：answer 153930（amoeba，score 12，accepted，2015-05-25）；另讀了題目下 1 則留言）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 題目設定：$\mathbf A$ 為**已中心化**的資料矩陣，$\mathbf S=\mathrm{cov}(\mathbf A)$ 有 $m$ 個相異特徵值，特徵向量 $\mathbf s_1,\dots,\mathbf s_m$ 互相正交；第 $i$ 個主成分得分為 $\mathbf z_i=\mathbf A\mathbf s_i$。
- 提問者自己指出關鍵疑點：只靠 $\mathbf s_i\perp\mathbf s_j$ **不夠**，「I can easily find a matrix $\mathbf B$ and a pair of orthogonal vectors $\mathbf x,\mathbf y$ such that $\mathbf B\mathbf x$ and $\mathbf B\mathbf y$ are correlated.」
- 唯一的回答只有一行推導：
  $$\mathbf z_i^\top\mathbf z_j=\mathbf s_i^\top\mathbf A^\top\mathbf A\mathbf s_j=(n-1)\,\mathbf s_i^\top\mathbf S\mathbf s_j=(n-1)\lambda_j\,\mathbf s_i^\top\mathbf s_j=0 .$$
  回答原文第四步寫成 `(n-1) s_i λ_j s_j`，少了轉置符號，屬於筆誤。用的是 $\mathbf S=\mathbf A^\top\mathbf A/(n-1)$。
- 留言（ttnphns，score 1）只指向另一則相關回答 stats.stackexchange.com/a/110546，未讀。

## 對教學頁面有用的點
- **為何互不相關**：真正用到的是 $\mathbf s_j$ 是 $\mathbf S$ 的**特徵向量**（$\mathbf S\mathbf s_j=\lambda_j\mathbf s_j$），再加上特徵向量彼此正交。單純「方向正交」不保證得分不相關，提問者的反例說得很清楚。頁面可以直接把這個反問當成學生常見誤解。
- **為何平均為 0**（筆記者推導，回答本身沒寫）：$\mathbf A$ 已中心化，所以 $\mathbf 1^\top\mathbf A=\mathbf 0^\top$，得到 $\mathbf 1^\top\mathbf z_i=\mathbf 1^\top\mathbf A\mathbf s_i=0$。因此 $\mathbf z_i^\top\mathbf z_j=0$ 就等於樣本共變異數為 0，不用另外扣平均。
- **講義 p.12 的「equivalent」需要條件**（筆記者推導）：若 $\phi_1$ 是 $S$ 的第一特徵向量，則
  $$\mathrm{Cov}(z_1,z_2)\propto \phi_2^\top S\phi_1=\lambda_1\,\phi_2^\top\phi_1 .$$
  所以在 $\lambda_1>0$ 時，「$Z_2$ 與 $Z_1$ 不相關」才等價於「$\phi_2\perp\phi_1$」。若 $\lambda_1=0$（不會發生在第一主成分，但會出現在零變異方向），兩者就不等價。講義原句沒寫這個前提。這與本站現行頁（`consult/ch12_before.txt` 第 70、92 行）的寫法一致。
- 分母：回答用 $n-1$；講義（p.11、p.20、p.25）與 ISLP（式 12.8–12.9）用 $1/n$。不影響「是否為 0」的結論。
- 「不相關」不等於「獨立」，回答沒有談到；頁面若要提，需自行說明（例如聯合 Gaussian 時才等價）。
