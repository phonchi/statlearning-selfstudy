# CV-7 Segmentation as Clustering: K-means, Mixture of Gaussians, Mean-shift（Medium，temp08050309-devpblog）
- URL: https://medium.com/temp08050309-devpblog/cv-7-segmentation-as-clustering-k-means-mixture-of-gaussians-mean-shift-fe94d39bd2fc
- 講義頁: p.103（錨文字：投影片上印出的 URL，分多行；投影片標題「Example」，接在 p.101–102 Mean shift 之後）
- 抓取狀態: 失敗（`curl` 加瀏覽器 User-Agent：HTTP 403，Cloudflare「Just a moment...」挑戰頁；WebFetch：HTTP 403。Wayback Machine 查詢被本機權限分類器拒絕，未繞過。標題由 URL slug 推得，作者、日期、內文都未讀到）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 原文無法讀取，不記錄內容。

## 對教學頁面有用的點
- 頁面不要引用此文具體內容。Mean shift 的定義與更新式可改用 scikit-learn User Guide 2.3.4（見 sklearn-clustering-guide.md）：$x^{t+1}=x^t+m(x^t)$，$m(x)=\frac{\sum_{x_j\in N(x)}K(x_j-x)x_j}{\sum_{x_j\in N(x)}K(x_j-x)}-x$，關鍵參數為 bandwidth。
- 講義 p.101 的 mean shift 敘述與 hdbscan 文件「Comparing Python Clustering Algorithms」一致（見 medium-hdbscan-axk51013.md 替代來源段），可用該文件補「bandwidth 改變時結果變化大、sklearn 實作慢」等評論。
