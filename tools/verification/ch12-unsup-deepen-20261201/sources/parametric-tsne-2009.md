# Learning a Parametric Embedding by Preserving Local Structure（van der Maaten；AISTATS 2009, JMLR W&CP 5）
- URL: https://lvdmaaten.github.io/publications/papers/AISTATS_2009.pdf
- 講義頁: p.53（錨文字：「parametric t-SNE」，在 "We can also add new data point into the embedding by parametric t-SNE"）
- 抓取狀態: OK。`curl` HTTP 200，PDF 8 頁，全文讀過（表格數值只讀到部分，因 pdftotext 版面錯位）。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 問題：非參數 manifold learner（Isomap、LLE、MVU，以及 t-SNE）"do not provide a parametric mapping between the high-dimensional data space and the low-dimensional latent space, as a result of which the out-of-sample extension for these techniques is non-trivial"；Nyström 近似 "leads to approximation errors and can become computationally expensive"。
- 方法：用 feed-forward neural network $f(x\mid W)$ 參數化映射，三階段訓練（仿 Hinton & Salakhutdinov 2006 autoencoder）：(1) 訓練一疊 RBM，(2) 組成預訓練網路，(3) 以 t-SNE 成本 backpropagation finetune。實驗架構如 MNIST 用 $28\times28-500-500-2000-d$。
- 成本仍是 $KL(P\|Q)$；P 依 perplexity 校準，$p_{ij}=\frac{p_{j|i}+p_{i|j}}{2n}$（註腳：直接全域正規化 "gives inferior results under the presence of outliers"）；Q 用自由度 α 的 Student-t：
  $$q_{ij}=\frac{(1+\|f(x_i|W)-f(x_j|W)\|^2/\alpha)^{-\frac{\alpha+1}{2}}}{\sum_{k\ne l}(1+\|f(x_k|W)-f(x_l|W)\|^2/\alpha)^{-\frac{\alpha+1}{2}}}.$$
- P、Q 的個數隨 batch 大小平方增長，"the minimization of the cost function usually has to be performed using batches of a few thousand points"；實驗用 5,000 點的 batch、perplexity 30、conjugate gradient 30 次。
- 自由度 α 的三種設法：固定 α=1（2008 t-SNE 的做法）；$\alpha=d-1$（隨潛在空間維度線性增加）；把 α 當參數學習。理由："the parameter α determines to what extent the latent space is 'filled up': lower values of α lead to larger separations in the latent space between the natural clusters"；若內在維度等於潛在維度則不會有 crowding，最適 α=∞（即 Gaussian）。
- 結果：MNIST 測試集（訓練時未見過）2D 視覺化，parametric t-SNE "clearly separates all classes"，PCA 混雜、autoencoder 分不開 4、9、6、8；1-NN 泛化誤差與 trustworthiness T(12) 上，"parametric t-SNE performs better or on par with the other techniques in all experiments"，尤其潛在維度低時；"it is disadvantageous to use a single degree of freedom in the latent space if that latent space has more than, say, two dimensions"，學到的 α "usually slightly smaller than d − 1"。
- 比 autoencoder 少了 decoder，backprop 層數減半；缺點是不能重建原資料。

## 對教學頁面有用的點
- 支持講義 p.53「可用 parametric t-SNE 加入新資料點」：本文的核心賣點就是 out-of-sample（測試集直接用 $f(x)$ 映射）。
- 也可對照 Kobak & Berens 的另一種做法（新點放在參考集 k 近鄰的中位數位置），說明「t-SNE 本身沒有 $f(x)$，但有兩條補救路線」。
- 自由度討論可回答「為什麼 t-SNE 用自由度 1？」：2D 時 α=1 合適；嵌入維度更高時重尾過頭，α 應隨維度增加。這也間接解釋講義 p.53「t-SNE does not work well … where the embedded dimension is greater than 2D or 3D」的一部分原因（另一部分是 BH 只支援 ≤3 維）。
- 本文 2009 年的 RBM 預訓練屬歷史做法。現代的參數化嵌入工具（例如 umap-learn 目錄中列出的 "Parametric (neural network) Embedding"，見 `umap-docs.md`）不在本文範圍；頁面若提現代工具需另找來源，不要歸到本文。
