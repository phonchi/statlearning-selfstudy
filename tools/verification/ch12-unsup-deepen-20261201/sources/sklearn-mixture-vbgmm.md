# 2.1. Gaussian mixture models — Variational Bayesian Gaussian Mixture（scikit-learn User Guide）
- URL: https://scikit-learn.org/stable/modules/mixture.html#variational-bayesian-gaussian-mixture
- 講義頁: p.96（錨文字：「Variational Bayesian Gaussian Mixture」，在「Mixture models」下）
- 抓取狀態: OK（`curl`，HTTP 200；stable 文件（同站為 1.9.1）；讀了整頁 2.1：2.1.1 Gaussian Mixture（含 pros/cons、BIC、EM、初始化）與 2.1.2 Variational Bayesian Gaussian Mixture（含 2.1.2.1 Dirichlet Process））
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- GMM：「assumes all the data points are generated from a mixture of a finite number of Gaussian distributions with unknown parameters」；「One can think of mixture models as generalizing k-means clustering to incorporate information about the covariance structure of the data as well as the centers of the latent Gaussians.」
- `GaussianMixture` 用 EM；共變異數可選 spherical、diag、tied、full；`predict` 指派到最可能的 component；可算 BIC。
- Pros：最快的 mixture 學習法；只最大化 likelihood，不會把平均拉向 0 或偏好特定群大小。Cons：每個 component 點太少時共變異數估計困難，「the algorithm is known to diverge and find solutions with infinite likelihood unless one regularizes the covariances artificially」；一定會用滿所有 component，群數需靠 held-out data 或資訊準則。
- 群數：BIC 只在 asymptotic regime（資料多、真由 GMM 產生）才能找回真群數。
- EM：從隨機 component（以資料點為中心、由 k-means 得到、或在原點附近）開始，算每點屬於各 component 的機率，再調整參數最大化 likelihood；「guaranteed to always converge to a local optimum」。初始化選項（頁面寫法）：k-means（default）、k-means++、random_from_data、random；對應的參數字串（`init_params='kmeans'` 等）是背景知識，非本頁內容。
- `BayesianGaussianMixture`（variational inference）：最大化 model evidence 的下界（含 prior）而非 likelihood；原理同 EM 交替進行，但加入 prior 的正則化，避免 EM 的 singularities，代價是一些偏誤、較慢。最重要的超參數是 `weight_concentration_prior`：小 → 權重集中在少數 component，大 → 較多 component 活躍。
- weight prior 兩型：`'dirichlet_distribution'`（有限混合）與 `'dirichlet_process'`（預設；以 stick-breaking 截斷近似無限混合）。例：真資料 2 群，GMM 固定 5 個 component 全用上；DP-VBGMM 只用 2 個。資料很少時可能只用 1 個。
- Pros：只需給 component 數上限即可自動挑有效 component 數（但「ideal」數目在探索性分析中常沒有明確定義）；對參數較不敏感；病態解較少。Cons：較慢、需調 `weight_concentration_prior`、有隱含偏誤。
- Stick-breaking：每步從剩餘的單位長棍子折下一段，長度代表一個群的比例；concentration 小 → 大段、群少；大 → 小段、群多。上限 component 數若高於真實值，只影響計算量，不影響實際使用的 component 數。

## 對教學頁面有用的點
- 支持講義 p.64「K-means 與 GMM 相關」：sklearn 明說 GMM 是 k-means 的推廣（加入共變異數），而 k-means 是 EM 在「small, all-equal, diagonal covariance」下的特例（見 sklearn-clustering-guide.md）。
- GMM 可作為「不必每點硬分群、可給機率」的方法，連到講義 p.90「mixture models 可處理 outliers」。
- VBGMM 回答「GMM 也要選 K」的問題：給上限，讓 Dirichlet process prior 把多餘權重壓到接近 0；但仍有超參數。可放收合區。
- BIC 的漸近條件說明可提醒：資訊準則選群數也有假設。
