# Head-to-head comparison of clustering methods for heterogeneous data: a simulation-driven benchmark（Scientific Reports 11:4202, 2021）
- URL: https://www.nature.com/articles/s41598-021-83340-8
- 講義頁: p.92（錨文字：「here」，第 3 點 k-prototypes 下方「See here」）
- 抓取狀態: 部分（`curl`，HTTP 200；DOI 10.1038/s41598-021-83340-8，2021-02-18 出版，作者 Preud'homme, Duarte, Dalleau, … Girerd。讀了 Abstract、Introduction、Methods 的 Clustering algorithms 全部、Simulation framework 開頭、Results 的 Simulated datasets、Discussion、Limitations、Conclusion。未讀：Investigated scenarios 的參數清單（Table 2）、EPHESUS 應用的細節結果、Supplementary）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 目的：比較 R 中「ready-to-use」的混合型資料（連續＋類別）分群方法。4 個 model-based（Kamila、Latent Class Analysis（poLCA）、Latent Class Model（VarSelLCM）、Clustering by Mixture Modeling（Rmixmod））與 5 個 distance-based（Gower 或 Unsupervised Extra Trees（UET）相異度 × hierarchical clustering 或 PAM，加上 K-prototypes）。
- 設計三問題：Q1 如何算數值與類別的相異度（或轉換資料）；Q2 如何合併兩部分；Q3 用什麼演算法。
- 評估：在 7 種情境、每種 1000 個模擬資料集上用 **ARI**（需要真實分割）比較；再用 EPHESUS 心衰竭臨床試驗資料示範。
- Gower 相似度：$S(x,y)=\frac1m\left(\sum_{j=1}^q\left(1-\frac{|x_j-y_j|}{\text{Range}(j)}\right)+\sum_{j=q+1}^p s(x_j,y_j)\right)$，類別部分 $s=1$ 若相同；R `daisy` 用 $1-S$，Gower 原提 $\sqrt{1-S}$。類別部分實際上是 Hamming distance。
- PAM 最小化 $TD=\sum_g\sum_{x_j\in C_g}d(x_j,m_g)$（BUILD 與 SWAP 兩階段）。
- HC 用 Ward；Lance–Williams 更新：$d(C_i\cup C_j,C_k)=\frac{n_i+n_k}{n_i+n_j+n_k}d(C_i,C_k)+\frac{n_j+n_k}{n_i+n_j+n_k}d(C_j,C_k)-\frac{n_k}{n_i+n_j+n_k}d(C_i,C_j)$；R 中對應 `hclust(method="ward.D2")`。
- K-prototypes：$d_2(X,Y)=\sum_{j=1}^q(x_j-y_j)^2+\gamma\sum_{j=q+1}^p\delta(x_j,y_j)$，最小化 $TSD$；中心為數值平均與類別眾數；$\gamma$ 可指定或由資料變異估計（R `clustMixType::kproto`）。
- Kamila：連續變數假設任意球狀混合，類別變數為 multinomial 混合，給定群時條件獨立。Mixmod／LCM：常態－multinomial 混合，EM 估計；LCM 可選變數與群數（BIC／MICL）。LCA 需把連續變數離散化。
- 結果：「The simulations revealed the dominance of K-prototypes, Kamila and LCM models over all other methods.」距離矩陣＋PAM／HC 的 ARI 普遍較低，Gower 最差；群數增到 10 時所有方法 ARI 下降，K-prototypes 在 10 群時最好；連續變數比例增加時 K-prototypes 的 ARI 上升；96 個比較檢定 p < 0.0001；各方法執行時間都不超過 20 秒。真實資料中 LCM 的群在臨床特徵、預後（C-index 最高）與治療效果（HR < 0.6 的子群）上最有區辨力。
- 建議：資料接近 normal-multinomial 時用 model-based（LCM 通常足夠）；假設不成立時 Kamila 較安全；K-prototypes 適合連續變數已標準化（或量級相近）且類別水準分布均衡的資料；大資料時 Kamila 最快。
- 限制：只用常態連續變數、未用不平衡群與 outlier；類別部分都用 Hamming distance。作者也提醒：巢狀圓環等形狀下 Kamila 會失敗，single linkage 反而能處理。引 Hennig：同一副牌可依花色、數字等多種方式分群，「cluster analysis can be considered as successful only if the partition makes sense for the practitioner」。

## 對教學頁面有用的點
- 支持講義 p.92「用 k-prototypes 直接處理混合資料」，並提供實證：在其模擬中 K-prototypes 是唯一表現好的 distance-based 方法，但對連續變數的尺度與相關性敏感。
- 也提供講義未提的選項：Gower 距離＋PAM／HC（直覺但在此 benchmark 表現差）、model-based（LCM、Kamila）。
- 「dummy-coding 會造成失真」（Introduction 引用的說法）可對照講義 p.92 第 2 點「先編碼再分群」。
- 有錯或有爭議／使用限制：
  1. 論文完全沒有提到 FAMD（講義 p.92 第 4 點），不能用來支持 FAMD 的說法。
  2. 比較的是 R 套件，不是 Python `kmodes`；結論依賴模擬設定（連續變數為常態），作者自己也承認。
  3. 評估用 ARI，需要已知真實分割，只能在模擬資料上做。
