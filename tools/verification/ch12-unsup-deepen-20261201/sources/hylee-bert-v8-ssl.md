# Self-Supervised Learning（李宏毅 ML2021 投影片 bert_v8.pdf）
- URL: https://speech.ee.ntu.edu.tw/~hylee/ml/ml2021-course-data/bert_v8.pdf
- 講義頁: p.97（錨文字：投影片上印出的 URL；標題「Self-supervised learning」）
- 抓取狀態: 部分（`curl` 下載，HTTP 200，5,440,529 bytes，67 頁；PDF CreationDate 2021-04-30（PowerPoint）。依任務只需自監督定義：`pdftotext` 全文掃描，並把第 10 頁轉成圖檔閱讀；第 1、10、14 頁細讀，其餘只掃標題）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 第 10 頁「Self-supervised Learning」對照圖：
  - Supervised：輸入 $x$ → Model → $y$，與人工 label $\hat y$ 比較。
  - Self-supervised：把**沒有標籤**的資料 $x$ 拆成 $x'$ 與 $x''$；Model 讀 $x'$ 輸出 $y$，與 $x''$ 比較——監督訊號來自資料本身。
  - 引用 Yann LeCun 2019-04-30 的貼文：「I now call it "self-supervised learning", because "unsupervised" is both a loaded and confusing term. In self-supervised learning, the system learns to predict part of its input from other parts of it input. In other words a portion of the input is used as a supervisory signal to a predictor fed with the remaining portion of the input.」
- 第 14 頁：BERT 以 self-supervised learning 做 pre-train（Masked token prediction、Next sentence prediction），再對下游任務 fine-tune；「We have a little bit labeled data.」
- 其餘頁面（依掃描到的標題）：BERT 系列、GPT 系列（predict next token）、影像（BYOL）、語音（SUPERB benchmark、s3prl toolkit）。

## 對教學頁面有用的點
- 可支持講義 p.94／p.97「Going further: self-supervised learning」的一句話定義：自監督學習用資料的一部分預測另一部分，不需人工標籤；LeCun 把它視為取代「unsupervised」一詞的說法，因此它屬於廣義的非監督學習（沒有外部標籤），但訓練目標的形式是監督式的。
- 與本章（PCA、分群）的關係：都是從無標籤資料學表示；自監督的典型用途是預訓練表示，再接少量標註資料做下游任務。
- 「self-supervised 是 unsupervised 的一種」這句話在投影片上沒有明寫，是由 LeCun 的引文推得；頁面若這樣寫，需標為解讀。
