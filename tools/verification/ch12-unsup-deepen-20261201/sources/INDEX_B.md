# B 組來源索引：流形學習與 t-SNE（講義 p.39–53、附錄 p.96）

讀取日期：2026-12-01。講義：`/home/phonchi/nsysu-math524/static_files/presentations/12_Unsupervised_learning.pdf`。錨文字以 PyMuPDF 讀取連結註解後確認。

## 講義連結

| 檔案 | URL | 講義頁 | 狀態 |
|---|---|---|---|
| `twblogs-manifold-figure.md` | https://www.twblogs.net/a/5bcb6b332b7177796822b307 | p.40 | 失敗：GET 520、HEAD 404，Wayback 無存檔 |
| `smallvis-site.md` | https://jlmelville.github.io/smallvis/ | p.41、p.53 | 部分：首頁是轉址頁（→ `package/`）；theory、init、perplexity、optimization 讀全文；lexagg、umap 讀開頭與結論；opt、optsne 讀前半與結論 |
| `linderman-steinerberger-tsne-provably.md` | https://epubs.siam.org/doi/pdf/10.1137/18M1216134 | p.46、p.53 | 部分：SIAM 403（Cloudflare）；改讀 arXiv:1706.02582v1 全文＋PMC7561036 author manuscript（E-utilities XML） |
| `dash-tsne-explorer.md` | https://dash.gallery/dash-tsne/ | p.48 | 失敗＋替代：301 轉到 plotly.com/examples（app 已下架）；改讀 GitHub `plotly/dash-sample-apps/apps/dash-tsne` 的 README、說明文字與滑桿設定 |
| `opt-sne-github.md` | https://github.com/omiq-ai/Multicore-opt-SNE | p.50 | OK：README 全文（未讀論文） |
| `bh-tsne-jmlr2014.md` | https://lvdmaaten.github.io/publications/papers/JMLR_2014.pdf | p.50 | OK：§3、§4、§5.2、§6 |
| `distill-misread-tsne.md` | https://distill.pub/2016/misread-tsne/ | p.51 | 部分：文字全文；互動圖需 JS，未渲染 |
| `kobak-berens-2019.md` | https://www.nature.com/articles/s41467-019-13056-x | p.52 | OK：全文文字（圖只讀圖說） |
| `opentsne-tsne-algorithm.md` | https://opentsne.readthedocs.io/en/latest/tsne_algorithm.html | p.53 | OK：全文（openTSNE 1.0.0） |
| `fit-sne-github.md` | https://github.com/KlugerLab/FIt-SNE | p.53 | OK：README 全文（未讀 Nature Methods 論文） |
| `umap-docs.md` | https://umap-learn.readthedocs.io/en/latest/ | p.53 | OK（僅首頁，umap 0.6.0；子頁未讀） |
| `umap-clustering.md` | https://umap-learn.readthedocs.io/en/latest/clustering.html | p.53 | OK：全文 |
| `parametric-tsne-2009.md` | https://lvdmaaten.github.io/publications/papers/AISTATS_2009.pdf | p.53 | OK：全文（表格數值部分錯位） |
| `arora-hu-kothari-2018.md` | http://proceedings.mlr.press/v75/arora18a/arora18a.pdf | p.53 | OK：COLT 8 頁全文；另讀完整版 arXiv:1803.01768v2 的 Algorithm 1（見下表） |
| `sklearn-manifold.md` | https://scikit-learn.org/stable/modules/manifold.html | p.96 | OK：scikit-learn 1.9.1；另讀 `TSNE` API 頁核對預設值 |
| `smallvis-spectral.md` | https://jlmelville.github.io/smallvis/spectral.html | p.96 | 部分：轉址到 `package/articles/spectral.html`；Diffusion Maps／Truncated SVD 段只略讀 |

## 補充來源（非講義連結，為核對 p.42–p.47 公式而讀）

| 檔案 | URL | 用途 | 狀態 |
|---|---|---|---|
| `supp-vdm-hinton-2008-jmlr.md` | https://www.jmlr.org/papers/volume9/vandermaaten08a/vandermaaten08a.pdf | p.42–p.46 的 SNE／perplexity／對稱化／crowding／Student-t／梯度、early exaggeration 原句；更新式正負號 | OK：§2–§3.4、Algorithm 1 |
| （併入 `arora-hu-kothari-2018.md`） | https://arxiv.org/abs/1803.01768 （v2） | p.47 演算法框的實際出處（Algorithm 1） | OK：§2 與 Algorithm 1、Theorem 3.1 |
| （併入 `linderman-steinerberger-tsne-provably.md`） | https://arxiv.org/abs/1706.02582 （v1）、PMC7561036 | SIAM 版的替代全文 | OK |
| （併入 `dash-tsne-explorer.md`） | https://github.com/plotly/dash-sample-apps/tree/main/apps/dash-tsne | 已下架 app 的替代來源 | OK |

## 與講義不一致之處（彙整，細節見各筆記）

| 講義頁 | 講義寫法 | 原文寫法 | 依據 |
|---|---|---|---|
| p.45 | $q_{ij}$ 分母 $\sum_{k\ne i}(1+\Vert y_k-y_i\Vert ^2)^{-1}$ | 全域 $\sum_{k\ne l}(1+\Vert y_k-y_l\Vert ^2)^{-1}$ | 2008 式 (4)、BH 式 (3)、L&S、Arora |
| p.45 | t kernel "also alleviate the outlier problem" | 2008 用 **P 的對稱化** 處理 outlier；Student-t 處理 crowding | 2008 §3.1、§3.3 |
| p.46 | "perplexity is proportional to σ" | "increases monotonically with the variance $\sigma_i$" | 2008 註腳 3 |
| p.46 | 梯度第一行 $4\sum(p_{ij}-q_{ij})q_{ij}(y_i-y_j)(1+\Vert y_i-y_j\Vert ^2)^{-1}$ | $4\sum(p_{ij}-q_{ij})(y_i-y_j)(1+\Vert y_i-y_j\Vert ^2)^{-1}$ 或 $4\sum(p_{ij}-q_{ij})q_{ij}Z(y_i-y_j)$；講義多一個 $q_{ij}$ | 2008 式 (5)、BH 式 (5)、openTSNE |
| p.46 | $Z=\sum_{j\ne i}(1+\Vert y_i-y_j\Vert ^2)^{-1}$ | $Z=\sum_{k\ne l}$（全域常數） | L&S §3.1 "global normalization constant"、BH、Kobak & Berens 式 (5) |
| p.47 | 新版 $y_i\leftarrow y_i-h\sum(\alpha p_{ij}-q_{ij})q_{ij}Z(y_i-y_j)$ | Arora Algorithm 1：$+h\sum(\alpha p_{ij}-q_{ij})q_{ij}Z(y_j-y_i)$，step size 為 $h/4$；**兩者等價，新版正確**。2008 原文更新式寫 $+\eta\,\delta C/\delta\mathcal Y$（字面為上升方向，疑為舊版 +h 的來源） | Arora 1803.01768 Algorithm 1、L&S §1.3、2008 Algorithm 1 |
| p.47 | Input "perplexity k"；省略計算 $p_{ij}$、$q_{ij}^{(t)}$ 兩步 | Arora 寫 "Gaussian bandwidths $\tau_1,\dots,\tau_n$"，並列出計算 $p_{ij}$ 與 $q_{ij}^{(t)}$ 的步驟 | Arora Algorithm 1 |
| p.50 | learning rate = N / early exaggeration | 正確（opt-SNE）；但 sklearn 梯度含 4，`'auto'` = max(N/EE/4, 50)；Kobak：sklearn 要用 n/48 | opt-SNE README、sklearn TSNE API、Kobak & Berens Methods |
| p.51 | perplexity 是 "continuous analogy to the k number of nearest neighbors…"（置於 distill 連結旁） | 此句實出自 openTSNE 說明頁 | openTSNE |
| p.53 | BH "only works for the target dimensionality is smaller than 3" | "two or three dimensions"／"3 or less" | BH §6、sklearn |
| p.53 | "flt-tsne" | FIt-SNE（FFT-accelerated Interpolation-based t-SNE） | FIt-SNE README |
| p.53 | FIt-SNE 或 UMAP 給 "linear scalability" | FIt-SNE 對 N 為 O(N)（openTSNE、Kobak）且只支援 1D/2D；UMAP 複雜度在讀過的來源中未見 | openTSNE、Kobak & Berens |
