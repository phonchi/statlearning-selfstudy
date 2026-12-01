# In cluster analysis, how does Gaussian mixture model differ from K Means when we know the clusters are spherical?（Cross Validated）
- URL: https://stats.stackexchange.com/questions/489459/in-cluster-analysis-how-does-gaussian-mixture-model-differ-from-k-means-when-we
- 講義頁: p.64（錨文字：「Gaussian mixture model」，句子「It is close related to Gaussian mixture model」）
- 抓取狀態: OK（Stack Exchange API 2.3：`/questions/489459?filter=withbody` 與 `/answers?sort=votes&filter=withbody`，HTTP 200；問題 2020-09-28 建立，score 21；讀了全部 4 則回答：jkpate 489537（20 分）、Thomas Lumley 489465（22 分）、gung 489466（13 分）、Christian Hennig 489615（9 分）；皆非 accepted）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 問題：K-means 只找球狀群、GMM 可找橢圓群；若 GMM 用 spherical covariance，兩者差在哪？
- Thomas Lumley：區分 model、estimator、algorithm。「The Gaussian mixture model is a model.」「$k$-means is an algorithm.」資料若接近 spherical GMM，k-means 表現好、中心接近混合平均；但 k-means 可在不假設生成機制下使用（如 market segmentation）。GMM 可用 maximum likelihood 或 Bayesian 方法估計，是不同的 estimator 和 algorithm。
- jkpate（依 Bishop PRML 9.1、9.3）：「$k$-means can be viewed as the limiting case of Expectation-Maximization for spherical Gaussian Mixture Models as the trace of the covariance matrices goes to zero.」
  - K-means 的 E-step：$r_{j,k^*}=1$，$k^*=\arg\min_k\lVert x_j-\mu_k\rVert^2$；M-step：$\mu_k=\frac{\sum_j r_{j,k}x_j}{\sum_j r_{j,k}}$。
  - GMM 的 E-step：$r_{j,k}=\frac{\pi_k\mathcal N(x_j|\mu_k,\Sigma_k)}{\sum_i\pi_i\mathcal N(x_j|\mu_i,\Sigma_i)}$；M-step 更新 $\mu_k,\Sigma_k,\pi_k$（以 responsibilities 加權）。
  - 固定 $\Sigma_k=\epsilon I$：$r_{j,k}=\frac{\pi_k\exp(-\lVert x_j-\mu_k\rVert^2/2\epsilon)}{\sum_i\pi_i\exp(-\lVert x_j-\mu_i\rVert^2/2\epsilon)}$，$\epsilon\to0$ 時趨近 one-hot 的 K-means 指派；共變異數視為已知，不用再估。
- gung：k-means 只給 partition；GMM 可給每點屬於各 component 的機率，也能表示重疊的群。
- Christian Hennig：K-means 是 **fixed partition model**（每個觀測值有一個群歸屬參數，等而球狀的 Gaussian）的 ML estimator；參數數量隨 $n$ 增加，所以不是標準 ML 問題，且不一致（inconsistent）。例：一維 50% $\mathcal N(-1,1)$、50% $\mathcal N(1,1)$，真實均值差 2，但 $n\to\infty$ 時 K-means 把 <0 與 >0 分開，估計的是截斷常態的平均，會**高估**均值距離（Bryant & Williamson 1978, Biometrika）。GMM 把資料視為 i.i.d.，以加權平均估計均值，在等而球狀共變異數下是一致的 ML estimator；但大資料時較慢。

## 對教學頁面有用的點
- 直接支持講義 p.64「K-means 與 GMM 密切相關」，並給出精確版本：GMM + $\Sigma_k=\epsilon I$（固定、相同、球狀）+ $\epsilon\to0$ ⇒ EM 的 soft responsibilities 變成 K-means 的 hard assignment。
- 也可指出兩者並不相同：K-means 是演算法／fixed partition 的 ML；GMM 是 mixture model 的 ML，給 soft membership、可估共變異數；即使群是球狀，K-means 也會系統性高估群中心距離（Hennig 的例子適合當收合區的「反直覺」例子）。
- 與 sklearn 的說法一致（「K-means is equivalent to the expectation-maximization algorithm with a small, all-equal, diagonal covariance matrix」）。
- 小瑕疵：jkpate 回答在 $\epsilon I$ 那段寫「the M-step now computes the responsibilities」，計算 responsibilities 的應是 E-step；另外 E-step 公式中 $\mathcal N(x_j|\mu_k,\sigma_k)$ 的 $\sigma_k$ 應為 $\Sigma_k$。引用時改正。
