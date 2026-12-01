# 1. What is Metric Learning?（metric-learn 文件，scikit-learn-contrib）
- URL: http://contrib.scikit-learn.org/metric-learn/introduction.html
- 講義頁: p.55（錨文字：「Metric learning」，句子「Metric learning may be helpful in this case」）
- 抓取狀態: OK（`curl`，HTTP 200；metric-learn 0.7.0 文件；全文讀完：1.1–1.4）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 傳統做法是憑領域知識選 Euclidean、City-Block、Cosine 等距離，但「it is often difficult to design metrics that are well-suited to the particular data and task of interest」。
- Metric learning：「aims at automatically constructing task-specific distance metrics from (weakly) supervised data」。學到的距離可用於 k-NN、clustering、information retrieval。
- 兩種監督設定：supervised（每點有類別標籤，讓同類靠近、異類遠離）；weakly supervised（只有 pairs／triplets／quadruplets 層級的監督，例如 positive／negative pairs）。
- 套件中所有演算法都學 Mahalanobis distance：$D(x,x')=\sqrt{(Lx-Lx')^\top(Lx-Lx')}$，即線性轉換 $L$ 之後的 Euclidean distance；$L=I$ 時回到 Euclidean。num_dims < n_features 時同時達成降維。
- 等價參數化：$D(x,x')=\sqrt{(x-x')^\top M(x-x')}$，$M=L^\top L$ 為 PSD。嚴格說是 pseudo-metric（不一定滿足 identity of indiscernibles）。
- Use-cases 中的 clustering：「metric learning provides a way to bias the clusters found by algorithms like K-Means towards the intended semantics.」
- 文件目錄另有「4. Unsupervised Metric Learning」一節（本次未讀）。

## 對教學頁面有用的點
- 支持講義 p.55「相似度的定義是領域問題，metric learning 可能有幫助」。可在收合區說明：metric learning 需要（弱）監督資訊，與純非監督分群不同；它是「先學距離，再分群」。
- Mahalanobis 形式 $\sqrt{(x-x')^\top M(x-x')}$ 可連到「標準化變數」的討論：對角 $M$ 等於對各變數加權，標準化是其特例。
- 注意：這不是純非監督工具；頁面若寫「用 metric learning 改善分群」，要說明需要標籤或 pair 約束。
