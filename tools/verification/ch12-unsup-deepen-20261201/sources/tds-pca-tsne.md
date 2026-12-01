# Visualising high-dimensional datasets using PCA and t-SNE in Python（Towards Data Science）
- URL: https://towardsdatascience.com/visualising-high-dimensional-datasets-using-pca-and-t-sne-in-python-8ef87e7915b
- 講義頁: p.9（錨文字：連結本身，`https://towardsdatascience.com/visualising`）
- 抓取狀態: 失敗（原 URL）。`curl -sL` 加瀏覽器 User-Agent → HTTP 403，回應為 Cloudflare「Attention Required! / Sorry, you have been blocked」頁；WebFetch → HTTP 403。Wayback availability API 顯示有存檔快照（timestamp 20210108000000），但實際抓取該快照的指令被本機權限分類器拒絕，未再嘗試；是否允許改由使用者決定。**原文內容未讀到。**
  替代來源（只能作參考，不等於原文）：同作者 Luuk Derksen 在 Built In 的轉載／改寫版 https://builtin.com/data-science/tsne-python（`curl` HTTP 200；頁面 metadata：datePublished 2022-09-28，dateModified 2025-04-28，「UPDATED BY Brennan Whitfield」）。程式碼使用 `fetch_openml('mnist_784')` 並把像素除以 255，又經第三人更新，不能假設與 TDS 原文相同（原文的發表年份與程式碼都沒有核對）。以下數字全部標為「Builtin 版，非原 URL」。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
以下皆出自 **Builtin 版，非原 URL**：
- 資料：MNIST，70,000 張 28×28 手寫數字 → 每張 784 維；用 `np.random.seed(42)` 做隨機排列後取子集。作者強調要先隨機打亂，因為資料「is sorted by its label」。
- PCA：`PCA(n_components=3)` 對全部 70,000 筆，印出 `explained_variance_ratio_ = [0.09746116 0.07155445 0.06149531]`；在 10,000 筆子集上為 `[0.09730166 0.07135901 0.06183721]`。
- 作者把 PC1–PC2 散佈圖依數字上色，結論是兩個 component「definitely hold some information, especially for specific digits. But it's not enough to set all of them apart」。
- t-SNE：`TSNE(n_components=2, perplexity=40, n_iter=300)` 直接跑 784 維的 10,000 筆，印出耗時約 157 秒（`Time elapsed: 157.39...`），KL divergence 300 次迭代後 2.82。
- 引用 sklearn 文件建議：「It is highly recommended to use another dimensionality reduction method (e.g. PCA for dense data or TruncatedSVD for sparse data) to reduce the number of dimensions to a reasonable amount (e.g. 50) if the number of features is very high.」
- 先 `PCA(n_components=50)` 再 t-SNE：累積解釋變異印出 `0.8267618822147329`；t-SNE 耗時約 42 秒（相對於 157 秒）。
- 宣稱原始 t-SNE「scales quadratically in the number objects N」，所以只適合幾千筆。
- FAQ 段落：「PCA uses linear algebra and focuses on maximizing variance, t-SNE uses probabilistic methods to preserve local structure and neighborhood similarities」。

### 文中說法與它自己印出的數字不一致（Builtin 版）
- 文中說「the first two components account for about 25 percent of the variation」，但印出的比例是 0.0975 + 0.0716 ≈ 0.169（約 17%）；前三個加起來才約 0.231。
- 文中說「The first 50 components hold around 85 percent」，但印出的值是 0.8268（約 83%）。
- 說 PCA「uses the correlation between some dimensions」，但 sklearn `PCA` 只做中心化、不標準化，實際用的是共變異數矩陣。對 MNIST 來說像素同單位，差異不大，但教學上不該混用。
- 圖說「Comparison of data visualized using PCA (right) and t-SNE (right)」有筆誤。
- 這些錯誤**不能**歸到 TDS 原文，因為原文沒讀到。

## 對教學頁面有用的點
- 講義 p.9 用這個連結支持「PCA 也是資料視覺化工具」。替代來源可以佐證：前兩個主成分在 784 維 MNIST 上只留下一小部分變異（印出約 17%），看得出部分數字的分群，但分不開全部；這適合當「PCA 是線性、全域保留變異；t-SNE 保留局部鄰域」的對照例子。
- 「先用 PCA 降到約 50 維，再跑 t-SNE」是 sklearn 文件的建議做法，可以連到講義後段 t-SNE 頁（p.41 之後）。
- 寫進頁面時，如果引用數字，必須寫明是 Built In 轉載版（2022/2025 更新），不要說成 TDS 原文；也不要沿用它的「25%」「85%」說法，要用它自己印出的比例，或自行重算。
- 與講義、ISLP 一致：都把 PCA 定位成找最大變異方向的線性方法。講義、ISLP 並未對 MNIST 下任何數字，所以沒有可直接對照的數據。
