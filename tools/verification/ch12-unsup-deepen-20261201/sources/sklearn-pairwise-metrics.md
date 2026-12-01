# 8.8. Pairwise metrics, Affinities and Kernels（scikit-learn User Guide）
- URL: https://scikit-learn.org/stable/modules/metrics.html#metrics
- 講義頁: p.86（錨文字：「More metrics」，在「Correlation-based distance focuses on the shapes of observation profiles rather than their magnitudes」之後）
- 抓取狀態: OK（`curl`，HTTP 200；stable 文件（同站為 1.9.1），頁面編號 8.8；全文讀完：導言與 8.8.1–8.8.7）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- `sklearn.metrics.pairwise` 同時提供距離（distance metrics）與核函數（kernels）。
- Distance metric：$d(a,b)<d(a,c)$ 表示 a、b 較相似。「true」metric 的四條件：$d(a,b)\ge0$；$d(a,b)=0$ 若且唯若 $a=b$；對稱；三角不等式。
- Kernel 是相似度，$s(a,b)>s(a,c)$ 表示 a、b 較相似，且必須 positive semi-definite。
- 距離轉相似度：`S = np.exp(-D * gamma)`（一個 heuristic 是 `gamma = 1 / num_features`），或 `S = 1. / (D / np.max(D))`。
- 函數：`pairwise_distances`、`pairwise.pairwise_kernels`。
- 各 kernel：cosine similarity $k(x,y)=\frac{xy^\top}{\lVert x\rVert\lVert y\rVert}$（tf-idf 文件常用，接受 sparse）；linear $x^\top y$；polynomial $(\gamma x^\top y+c_0)^d$；sigmoid $\tanh(\gamma x^\top y+c_0)$；RBF $\exp(-\gamma\lVert x-y\rVert^2)$（$\gamma=\sigma^{-2}$ 時稱 Gaussian kernel）；Laplacian $\exp(-\gamma\lVert x-y\rVert_1)$；chi-squared $\exp\left(-\gamma\sum_i\frac{(x_i-y_i)^2}{x_i+y_i}\right)$（資料需非負，常用於 visual words 的 histogram）。

## 對教學頁面有用的點
- 可支持講義 p.86「Euclidean 以外還有很多相異度」的說法，並說明 metric 的四條件（correlation-based distance、cosine distance 等不一定滿足三角不等式，所以只算 dissimilarity；Nature 論文也提到同樣的用詞問題）。
- 距離→相似度的轉換可連到 spectral clustering（sklearn 建議用 heat kernel 把距離轉成相似度）。
- 有錯或有爭議：
  1. 本頁沒有 correlation-based distance（講義 p.86 主角）的定義或函式；它只出現在 `pairwise_distances` 支援的 scipy metric 清單中（`'correlation'`，此為 API 知識，本頁未列）。教學頁面若要講 correlation distance，應以 ISLP 12.4.2 為主。
  2. 本頁轉換式 `S = 1. / (D / np.max(D))` 在 $D=0$（對角線）時為無窮大，不是良好的相似度；照抄前要注意。
