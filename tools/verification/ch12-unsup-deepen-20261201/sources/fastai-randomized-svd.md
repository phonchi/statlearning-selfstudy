# fastai Computational Linear Algebra — Randomized SVD 段落（GitHub: fastai/numerical-linear-algebra）
- URL: https://github.com/fastai/numerical-linear-algebra
- 講義頁: p.28（錨文字：「randomized SVD」，出現在「Note $X=UDV^T$ … Scores are $XV=UD$ … We can perform randomized SVD」）
- 抓取狀態: OK（`gh api` 讀 repo metadata：default branch `master`，最新 commit `694453e1`（2017-07-28）；README 由 raw.githubusercontent HTTP 200 取得。依 README 目錄找到講 randomized SVD 的 notebook：
  - 主要：`nbs/2. Topic Modeling with NMF and SVD.ipynb`（raw HTTP 200；該檔最後修改 commit `ee8fe325`，2017-07-24）中的「Truncated SVD」→「Randomized SVD」→「Implementing our own Randomized SVD」→「More Details」各節，cell 132–179，讀完。
  - 次要：`nbs/3. Background Removal with Robust PCA.ipynb` 中用到 `randomized_svd` 的段落（cell 30–45）與「What is going on with Randomized Projections?」（cell 161–165），只讀這幾段。
  Notebook 是以 JSON 讀取 markdown、code 與儲存的輸出，沒有執行。）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 動機（nb2 cell 136，引自 Halko et al.）：矩陣「stupendously big」；資料常有缺漏或不準，「Why spend extra computational resources when imprecision of input limits precision of the output?」；資料搬移成本高，「Techniques the require fewer passes over the data may be substantially faster」。
- 隨機演算法的優點（cell 138）：「inherently stable」「performance guarantees do not depend on subtle spectral properties」「matrix-vector products can be done in parallel」。
- 計時（儲存的輸出）：20 newsgroups 的 term-document 矩陣 `vectors.shape = (2034, 26576)`。完整 `scipy.linalg.svd(..., full_matrices=False)` 約 27.9 秒；`sklearn.decomposition.randomized_svd(vectors, 5)` 約 154 ms；自寫版本約 137 ms。完整 SVD 的複雜度寫為 $\mathcal O(\min(m^2n,mn^2))$。
- **演算法步驟**（cell 170，依 Halko et al. 與 Facebook 部落格）：
  1. 找一個有 $r$ 個 orthonormal columns 的 $Q$，使 $A\approx QQ^\top A$。
  2. 構造 $B=Q^\top A$（大小 $r\times n$）。
  3. 對小矩陣 $B$ 做標準 SVD：$B=S\,\Sigma V^\top$。
  4. 因為 $A\approx QQ^\top A=Q(S\Sigma V^\top)$，令 $U=QS$，得到 $A\approx U\Sigma V^\top$。
- 如何找 $Q$（cell 172）：取一組隨機向量 $w_i$ 組成 $W$，計算 $AW=QR$（QR 分解），$Q$ 的欄就是 $AW$ 值域的單位正交基底。
- Oversampling（cell 176）：要 5 個成分時，「let's use 15」，最後只取前 5 個。程式中 `n_oversamples=10`。
- 自寫程式（cell 157、159，以 sklearn `extmath.randomized_svd` 為範本）：
  ```python
  def randomized_range_finder(A, size, n_iter=5):
      Q = np.random.normal(size=(A.shape[1], size))
      for i in range(n_iter):
          Q, _ = linalg.lu(A @ Q, permute_l=True)
          Q, _ = linalg.lu(A.T @ Q, permute_l=True)
      Q, _ = linalg.qr(A @ Q, mode='economic')
      return Q

  def randomized_svd(M, n_components, n_oversamples=10, n_iter=4):
      n_random = n_components + n_oversamples
      Q = randomized_range_finder(M, n_random, n_iter)
      B = Q.T @ M
      Uhat, s, V = linalg.svd(B, full_matrices=False)
      U = Q @ Uhat
      return U[:, :n_components], s[:n_components], V[:n_components, :]
  ```
  `n_iter` 迴圈就是 power iteration（交替乘 $A$ 與 $A^\top$），每步用 LU 做正規化以維持數值穩定。註解寫：「power_iteration_normalizer can be safe_sparse_dot (fast but unstable), LU (imbetween), or QR (slow but most accurate)」。
- 自寫版本與 sklearn 版本得到的前 5 個主題，第 1、3、5 個相同，第 2、4 個不同（cell 151 vs 163）。可見隨機近似對較小的奇異值方向比較不穩定（這是筆記者對輸出的觀察，notebook 沒有討論）。
- 有一個練習：畫出分解誤差對主題數的關係（cell 164–167），但答案 cell 的程式碼沒有存下來，只剩一行 `plt.plot`。
- nb3：用 `randomized_svd(M, 2)` 與 `randomized_svd(M, 1)` 對監視影片矩陣（4800×11300）做低秩近似來去除背景；Robust PCA 用 Facebook 的 `fbpca`。

## 對教學頁面有用的點
- 可以支持講義 p.28「We can perform randomized SVD」：只要前 $k$ 個主成分時，不必做完整 SVD。先用隨機投影找出近似值域 $Q$（$k$ 再加約 10 個 oversampling），再對小矩陣 $Q^\top X$ 做 SVD。步驟清楚，適合寫成四步驟收合區。
- **誤差**：notebook **沒有給任何誤差界**，只有「oversampling 可以彌補近似損失」與 power iteration 的經驗說法。頁面若要寫誤差界（例如 Halko–Martinsson–Tropp 2011 的期望誤差與 $\sigma_{k+1}$ 的關係），必須另外讀 Halko et al. 原文（arXiv:0909.4061），不能說是這個 notebook 的內容。
- **用在 PCA 時要先中心化**：notebook 的對象是未中心化的 term-document 矩陣，它做的是 truncated SVD（相當於 LSA），**不是 PCA**。頁面應註明：PCA 要先對欄中心化（必要時標準化）再做 randomized SVD；稀疏矩陣中心化後會變成稠密矩陣，這就是 sklearn 對稀疏資料另外提供 `TruncatedSVD` 的原因（這一點是筆記者補充，notebook 沒寫）。
- notebook 本身的不一致或不精確（引用時要避開）：
  - cell 148 寫「let's use $B=AQ$, which is just $m\times r$」，cell 170 與程式卻是 $B=Q^\top A$（$r\times n$）。前者是在說縮小欄數的直覺，後者才是演算法本身，兩者不一致。
  - cell 172 說「the columns of $Q$ form an orthonormal basis for $AW$, which is the range of $A$」。正確說法是 $AW$ 的值域只是**近似** $A$ 的主要值域。
  - 同段「the matrix $AW$ … therefore, approximately, orthonormal columns」不精確：高維隨機向量近似**正交**，但不是單位長度，所以才需要 QR。nb3 cell 164 也說「you end up with columns that are orthonormal」，同樣不精確。
  - 有錯字：「the require」「it's columns」。
