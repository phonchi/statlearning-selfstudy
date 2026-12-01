# The 5 Clustering Algorithms Data Scientists Need to Know（Towards Data Science）
- URL: https://towardsdatascience.com/the-5-clustering-algorithms-data-scientists-need-to-know-a36d136ef68
- 講義頁: p.103（錨文字：投影片上印出的 URL，分多行；投影片標題「Example」，接在 p.101–102 Mean shift 之後）
- 抓取狀態: 失敗（`curl` 加瀏覽器 User-Agent：HTTP 403，Cloudflare「Sorry, you have been blocked」頁；WebFetch：HTTP 403。Wayback Machine 查詢被本機權限分類器拒絕，未繞過。標題由 URL slug 推得，作者、日期、內文都未讀到）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 原文無法讀取，不記錄內容。

## 對教學頁面有用的點
- 頁面不要引用此文具體內容。講義 p.102 第 2 步「Given a candidate centroid $x_i$ for iteration $t$, the candidate is updated according to the following equation」與 scikit-learn User Guide 2.3.4 幾乎逐字相同；第 1、3、4 步（circular sliding window、radius $r$、移到無法再容納更多點為止、多個 sliding windows）在讀到的來源中沒有逐字出處，推測（未驗證）可能取自此文，無法核對。
- 替代來源：scikit-learn User Guide 2.3.4（mean shift 的數學）、Wikipedia Cluster analysis 的 density-based 段（mean-shift 比 DBSCAN、k-means 慢；高維時 KDE 不平滑造成 cluster tails 過度切碎）。
