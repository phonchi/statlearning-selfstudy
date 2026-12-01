# twblogs.net 文章（標題未知；講義 p.40 圖片出處）
- URL: https://www.twblogs.net/a/5bcb6b332b7177796822b307
- 講義頁: p.40（錨文字：網址本身，置於三張 Swiss roll 圖下方作為圖片出處）
- 抓取狀態: 失敗。`curl -sL`（一般瀏覽器 User-Agent，含與不含 `Accept-Language: zh-TW`）三次 GET 皆回 HTTP 520（Cloudflare "Error code: 520"）；`curl -I` 回 HTTP 404（server: cloudflare，WordPress 站）。Wayback Machine `archive.org/wayback/available` 與 CDX API 皆無此網址的存檔。未讀到任何內容，標題與作者未知。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 無法取得原文，不推測內容。
- 只能從講義本身描述：p.40 的三張圖是 Swiss roll 上兩點的歐氏距離（紅虛線）與測地距離（藍線）、鄰近圖上的最短路徑（紅線）、以及展開到 2D 後兩者的比較。這組圖的形式與 Isomap 原論文（Tenenbaum, de Silva & Langford, Science 2000）的 Swiss roll 示意圖相同——此為依圖形外觀的推論，未經 twblogs 原文或 Science 原圖核對。
- p.40 的文字 "Make sure the same scale is used over all features. Because manifold learning methods are based on a nearest-neighbor search, the algorithm may perform poorly otherwise" 逐字出自 scikit-learn User Guide 2.2.10 "Tips on practical use"（見 `sklearn-manifold.md`），與此連結無關。

## 對教學頁面有用的點
- 此連結已失效（520／404、無存檔），頁面收合區不應列為可讀資源。
- 若頁面需要「歐氏距離 vs 測地距離」的圖或說明，應改引 Isomap 原論文或 sklearn 的 Isomap 說明（"seeks a lower-dimensional embedding which maintains geodesic distances between all points"），並自行繪圖。
- 「各特徵要同尺度」的建議應標註出處為 sklearn User Guide，而非此連結。
