# t-SNE Explorer（Plotly Dash sample app）
- URL: https://dash.gallery/dash-tsne/
- 講義頁: p.48（錨文字：標題「t-Stochastic Neighbor Embedding」；該頁內容為空白／嵌入物件未渲染，只剩標題連結）
- 抓取狀態: 失敗（原連結）＋替代來源。`curl -I` 顯示 HTTP 301 → `https://plotly.com/examples/`（Plotly 範例總覽頁），該頁文字中找不到 "t-SNE"／"tsne"（`grep -ci` 結果 0），app 已不在原網址。改讀 GitHub 原始碼 `plotly/dash-sample-apps/apps/dash-tsne`（repo 未封存，最後 push 2025-01-15）：`README.md`、`demo_description.md`、`demo_intro.md`、`demo.py` 的滑桿設定。互動 app 本身未執行。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- App 內容（README／demo_intro）：在 MNIST、Fashion MNIST、CIFAR-10 與 GloVe 詞向量（"All 3000 samples"）上預先算好的 **3D** t-SNE 散布圖（`go.Scatter3d`）；點選資料點可看原圖，或看詞的 5 個最近鄰。"For demo purposes, all the data were pre-generated using limited number of input parameters, a subset of 3000 samples"。t-SNE 用 scikit-learn 計算。
- 可調參數（`demo.py` 滑桿，預設值）：
  - Number Of Iterations：250–1000（預設 500）
  - Perplexity：3–100，刻度 3、10、30、50、100（預設 30）
  - Initial PCA Dimensions：25–100（預設 50）
  - Learning Rate：10–200（預設 100）
- demo_description 的參數說明（原句）：
  - "Perplexity: This is a value that influences the number of neighbors that are taken into account during the training. According to the original paper, the value should be between 5 and 50."
  - "Learning Rate: … It is typically between 10 and 1000."
  - "Initial PCA Dimensions: … we use another dimensionality reduction technique called PCA to first reduce the dataset to a smaller space, and then apply t-SNE on that space. Initial PCA dimensions of 50 has shown good experimental results in the original paper."
  - 對 MNIST 的解讀："sometimes there are a few digits clustered together, with a few outliers probably caused by poor handwriting"。

## 對教學頁面有用的點
- **連結已失效**：頁面不應再把 dash.gallery/dash-tsne 當成可互動 demo。若要保留，可改指 GitHub 原始碼（需自行執行），或改用 distill 的互動文章作為「親手調 perplexity」的替代。
- 「先用 PCA 降到 50 維再跑 t-SNE」這個實務建議與 sklearn TSNE 文件、BH 2014 實驗設定、Kobak & Berens 的前處理一致，可在頁面採用（出處標 sklearn 或 BH 2014 較正式）。
- app 的 learning rate 上限 200、迭代 250–1000 屬 sklearn 舊預設時代的設定；與現行 sklearn `learning_rate='auto'`、`max_iter=1000` 不同，不宜當成建議值。
- demo 說明把「t-SNE 圖上兩點遠近」當成可比較（"can be compared with other data points to understand how close or far apart they are"），這與 distill／openTSNE 對群間距離的警告相衝突；頁面若引用此 app 應加註。
