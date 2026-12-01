# Relationship between SVD and PCA. How to use SVD to perform PCA?（Cross Validated / stats.stackexchange）
- URL: https://stats.stackexchange.com/questions/134282/relationship-between-svd-and-pca-how-to-use-svd-to-perform-pca
- 講義頁: p.25（錨文字：「More on PCA」，即 p.25–28「Connection with SVD and EVD」的標題）
- 抓取狀態: OK（Stack Exchange API 2.3，HTTP 200；題目 score 638，2015-01-20；API 回傳 5 則回答並全部讀完：134283（amoeba，score 786，accepted，最後編輯 2023-02-22）、240492（score 47，NumPy 驗證程式）、299383（score 35）、612674（score 3，Olivetti faces 數值驗證）、635748（score 0，最佳仿射子空間推導）。題目留言未抓取）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- **accepted 回答 134283 的設定**：$\mathbf X$ 為 $n\times p$、**已中心化**；$\mathbf C=\mathbf X^\top\mathbf X/(n-1)=\mathbf V\mathbf L\mathbf V^\top$。
- SVD $\mathbf X=\mathbf U\mathbf S\mathbf V^\top$，推得
  $$\mathbf C=\mathbf V\mathbf S\mathbf U^\top\mathbf U\mathbf S\mathbf V^\top/(n-1)=\mathbf V\frac{\mathbf S^2}{n-1}\mathbf V^\top .$$
- 摘要條列（原文重點）：
  1. $\mathbf V$ 的欄是 principal directions／axes（特徵向量）。
  2. $\mathbf U\mathbf S$ 的欄是 principal components（scores），因為 $\mathbf X\mathbf V=\mathbf U\mathbf S$。
  3. 「Singular values are related to the eigenvalues of covariance matrix via $\lambda_i=s_i^2/(n-1)$. Eigenvalues $\lambda_i$ show variances of the respective PCs.」
  4. 標準化得分為 $\sqrt{n-1}\,\mathbf U$；loadings 為 $\mathbf V\mathbf S/\sqrt{n-1}$，並提醒不要把 loadings 和 principal directions 混為一談。
  5. 「The above is correct only if $\mathbf X$ is centered. Only then is covariance matrix equal to $\mathbf X^\top\mathbf X/(n-1)$.」
  6. 若資料是每欄一筆觀察，$\mathbf U$、$\mathbf V$ 的角色互換。
  7. 若要做 correlation-matrix PCA，欄位要中心化**並**除以標準差。
  8. 降到 $k$ 維：取 $\mathbf U_k\mathbf S_k$；重建 $\mathbf X_k=\mathbf U_k\mathbf S_k\mathbf V_k^\top$，它是 rank-$k$ 且「has the lowest possible reconstruction error」。
  9. 建議用 economy／thin SVD，避免 $n\gg p$ 時 $\mathbf U$ 過大。
- 延伸連結中提到：用 SVD 而不是先算共變異數矩陣，好處是「numerical stability」（只看了連結標題，連結本身未讀）。
- 回答 240492：NumPy 程式以 `assert np.allclose((s ** 2) / (n - 1), l)` 驗證 $\lambda=s^2/(n-1)$，並用 `flip_signs` 處理 SVD 的正負號不定。
- 回答 612674：在 Olivetti faces（400×4096）上印出 $\Sigma^2/(n-1)$ 與 sklearn `PCA(k).explained_variance_` 的前 25 個值，兩者到小數第五位左右一致（例如 18.840178 對 18.840164），證明 sklearn 用 $n-1$。並說特徵向量的差異來自 sign ambiguity。
- 回答 299383：$\sigma_i^2=(n-1)\lambda_i$，$u_i=Xv_i/\sqrt{(n-1)\lambda_i}$。回答中有一處筆誤：把 $u_i$ 也稱為「right singular vectors」，應為 left。
- 回答 635748：從「最佳 $k$ 維仿射子空間」出發，先證明最佳 0 維擬合點是 $\bar x$（這就是為什麼要中心化），再證明最佳 $k$ 維子空間由前 $k$ 個奇異向量張成，最小損失為 $\frac1n(\sigma_{k+1}^2+\dots+\sigma_r^2)$。此回答用 $1/n$，且資料矩陣是 $d\times n$。

## 對教學頁面有用的點
- **分母差異要明講**：講義 p.25、p.28 寫 $S=X^\top X/n$、$S=V\frac{D^2}{n}V^\top$，所以 $\lambda=d^2/n$；本回答與 sklearn 用 $n-1$，所以 $\lambda=d^2/(n-1)$。兩者特徵向量相同，特徵值差 $n/(n-1)$ 倍，PVE 不受影響。回答 612674 的數值正好證明 sklearn 的 `explained_variance_` 用 $n-1$，頁面可以引用。
- **中心化是前提**：講義 p.25 寫「$S=X^\top X/n=\sum_i(x_i-\bar x)(x_i-\bar x)^\top/n$」，但沒有說 $X$ 已中心化。只有中心化時，第一個等號才成立。p.28 的 $S=X^\top X/n=VD^2V^\top/n$ 也同樣需要中心化。回答 134283 第 5 點可以直接拿來補這個前提。回答 635748 說明「為何要中心化」：$\bar x$ 是最佳 0 維擬合。
- 得分 $XV=UD$（講義 p.28）與回答一致；講義寫的「Scores are $XV=UD$」正確。
- 回答第 8 點「$\mathbf X_k$ has the lowest possible reconstruction error」可以和講義 p.19 的 $\min_{A,B}\sum(x_{ij}-\sum_m a_{im}b_{jm})^2$ 連起來（回答引用的是作者另一則回答 stats.stackexchange.com/questions/130721，未讀）。筆記者補充，未核對：這個結果一般稱為 Eckart–Young 定理；一組解是 $\hat A=U_kD_k$、$\hat B=V_k$，再乘上任何可逆 $k\times k$ 矩陣的重新組合也一樣好。ISLP 註腳 4 確實寫到「the solution to (12.6) is not unique」。
- 回答第 4 點區分 loadings（$VS/\sqrt{n-1}$）與 principal directions（$V$）。但 ISLP 和講義把 $\phi$（也就是 $V$ 的欄、單位長度）稱為「loading vector」。這是術語差異：頁面採用 ISLP 用法即可，但應加註「部分文獻的 loadings 指 $V$ 乘上 $\sqrt{\lambda}$」，以免學生讀 SE 時混淆。
