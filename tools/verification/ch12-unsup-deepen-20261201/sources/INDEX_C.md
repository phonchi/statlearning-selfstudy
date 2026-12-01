# C 組來源索引：分群與附錄（講義 p.54–103）

讀取日期：2026-12-01。下載的原始檔放在 scratchpad `srcC/`（暫存，不屬於 repo）。錨文字取自講義 PDF 的連結註記（`pdftohtml -xml`）。p.96 的 `scikit-learn.org/stable/modules/manifold.html` 與 `jlmelville.github.io/smallvis/spectral.html` 不在 C 組清單內，未讀。

| 檔案 | URL | 講義頁 | 狀態 |
|---|---|---|---|
| [wiki-cluster-analysis.md](wiki-cluster-analysis.md) | https://en.wikipedia.org/wiki/Cluster_analysis | p.54 | 部分（raw wikitext，revid 1388219889；Ethics／Applications 未讀） |
| [metric-learn-intro.md](metric-learn-intro.md) | http://contrib.scikit-learn.org/metric-learn/introduction.html | p.55 | OK（metric-learn 0.7.0） |
| [sklearn-clustering-guide.md](sklearn-clustering-guide.md) | https://scikit-learn.org/stable/modules/clustering.html | p.57 | 部分（1.9.1；總覽表、K-means、Mean shift、Spectral、Hierarchical、DBSCAN、HDBSCAN、OPTICS、評估全讀；BIRCH 等未讀；另核對 DBSCAN／HDBSCAN API 頁與本機 sklearn 1.6.1 實驗） |
| [wiki-fuzzy-clustering.md](wiki-fuzzy-clustering.md) | https://en.wikipedia.org/wiki/Fuzzy_clustering | p.60 | OK（revid 1371810982） |
| [se489459-gmm-vs-kmeans.md](se489459-gmm-vs-kmeans.md) | https://stats.stackexchange.com/questions/489459/in-cluster-analysis-how-does-gaussian-mixture-model-differ-from-k-means-when-we | p.64 | OK（SE API；4 則回答） |
| [naftali-kmeans.md](naftali-kmeans.md) | https://www.naftaliharris.com/blog/visualizing-k-means-clustering/ | p.65 | 部分（正文全讀；互動視覺化未執行） |
| [hsu-divisive-clustering.md](hsu-divisive-clustering.md) | https://chih-ling-hsu.github.io/2017/09/01/Divisive-Clustering | p.69 | OK |
| [sklearn-featureagglomeration.md](sklearn-featureagglomeration.md) | https://scikit-learn.org/stable/modules/generated/sklearn.cluster.FeatureAgglomeration.html | p.69 | OK |
| [stats506-ward-group10.md](stats506-ward-group10.md) | https://jbhender.github.io/Stats506/F18/GP/Group10.html | p.78 | OK（Python 段後半略讀） |
| [wiki-dbscan.md](wiki-dbscan.md) | https://en.wikipedia.org/wiki/DBSCAN | p.81 | OK（revid 1388331602） |
| [naftali-dbscan.md](naftali-dbscan.md) | https://www.naftaliharris.com/blog/visualizing-dbscan-clustering/ | p.82 | 部分（正文全讀；互動視覺化未執行） |
| [wiki-spectral-clustering.md](wiki-spectral-clustering.md) | https://en.wikipedia.org/wiki/Spectral_clustering | p.83 | OK（revid 1388620852） |
| [medium-hdbscan-axk51013.md](medium-hdbscan-axk51013.md) | https://axk51013.medium.com/2021%E5%B9%B4%E8%B3%87%E6%96%99%E7%A7%91%E5%AD%B8%E5%AE%B6%E5%BF%85%E5%82%99%E5%88%86%E7%BE%A4%E6%B3%95hdbscan%E7%B0%A1%E4%BB%8B-fba8287e666c | p.84 | 失敗：Cloudflare 403（curl 與 WebFetch 皆然；Wayback 查詢被權限拒絕）；筆記附替代來源（hdbscan 官方 How HDBSCAN Works 與 Comparing Clustering Algorithms，非講義連結） |
| [sklearn-pairwise-metrics.md](sklearn-pairwise-metrics.md) | https://scikit-learn.org/stable/modules/metrics.html#metrics | p.86 | OK |
| [se723-cluster-significance.md](se723-cluster-significance.md) | https://stats.stackexchange.com/questions/723/how-can-i-test-whether-my-clustering-of-binary-data-is-significant | p.89 | OK（SE API；4 則回答） |
| [github-kmodes.md](github-kmodes.md) | https://github.com/nicodv/kmodes | p.92 | OK（README＋原始碼，HEAD 61265b1） |
| [nature-mixed-data-benchmark.md](nature-mixed-data-benchmark.md) | https://www.nature.com/articles/s41598-021-83340-8 | p.92 | 部分（Methods／Results／Discussion 讀了；Table 2 與 EPHESUS 細節、補充資料未讀） |
| [github-prince-famd.md](github-prince-famd.md) | https://github.com/MaxHalford/prince#factor-analysis-of-mixed-data-famd | p.92 | 部分（README 已無 FAMD 段落，HEAD 9aa7ea6；改讀 maxhalford.github.io/prince/famd 文件頁） |
| [math608-materials.md](math608-materials.md) | https://phonchi.github.io/nsysu-math608/materials/ | p.94 | OK（資源清單，Fall 2024） |
| [tensorly-home.md](tensorly-home.md) | http://tensorly.org/stable/index.html | p.96 | OK（另讀 User Guide 的 tensor decomposition 頁） |
| [cs229-syllabus.md](cs229-syllabus.md) | https://cs229.stanford.edu/syllabus.html | p.96 | 失敗：HTTP 404；改讀首頁列出的 syllabus-fall2021.html（非原連結） |
| [cs229-notes7b-gmm-em.md](cs229-notes7b-gmm-em.md) | https://cs229.stanford.edu/notes2021fall/cs229-notes7b.pdf | p.96 | OK（4 頁 PDF 全讀） |
| [sklearn-mixture-vbgmm.md](sklearn-mixture-vbgmm.md) | https://scikit-learn.org/stable/modules/mixture.html#variational-bayesian-gaussian-mixture | p.96 | OK（整頁 2.1） |
| [hylee-bert-v8-ssl.md](hylee-bert-v8-ssl.md) | https://speech.ee.ntu.edu.tw/~hylee/ml/ml2021-course-data/bert_v8.pdf | p.97 | 部分（依任務只取自監督定義：第 1、10、14 頁） |
| [medium-cv7-meanshift.md](medium-cv7-meanshift.md) | https://medium.com/temp08050309-devpblog/cv-7-segmentation-as-clustering-k-means-mixture-of-gaussians-mean-shift-fe94d39bd2fc | p.103 | 失敗：Cloudflare 403（curl 與 WebFetch；Wayback 查詢被權限拒絕） |
| [tds-5-clustering-algorithms.md](tds-5-clustering-algorithms.md) | https://towardsdatascience.com/the-5-clustering-algorithms-data-scientists-need-to-know-a36d136ef68 | p.103 | 失敗：Cloudflare 403（curl 與 WebFetch；Wayback 查詢被權限拒絕） |
