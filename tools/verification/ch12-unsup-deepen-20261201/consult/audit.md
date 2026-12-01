# 第 12 章稽核與改寫規格（主筆初稿，2026-12-01）

寫於三方架構諮詢回來之前，作為對照用的獨立判斷。定案見 `synthesis.md`。

## 0. 講義版本

- 新版 106 頁，與舊版只差 12 頁的文字層。實質改動只有 p.47：更新式從 `+h` 改成 `−h`。
- p.34 與 p.89 的文字層多了「大寫 M 等於 1」「方程式」，這是 PowerPoint 匯出的公式替代文字，畫面上看不到。
- `deck_12.tsv`（標題索引）重跑後沒有變化。

## 1. 稽核發現（既有頁面）

**核心式被收進收合**（Ch9 遇過同樣的問題，這次全部提回正文）：
- pca：ISLP 式 12.3 的最佳化問題、得分 $z_{i1}$ 的定義、「得分平均為 0」都在「完整 PCA」收合裡，正文只剩 $Z_1$ 與限制式。
- lowrank：ISLP 式 12.6（$\min_{A,B}$）與式 12.11（變異分解）都在收合，正文只放了文字版的「總平方和＝保留＋誤差」。
- 講義 p.25–28 的 Lagrange、Rayleigh quotient、$S=V\Lambda V^T$、$X=UDV^T$、得分 $XV=UD$ 全在收合或 `info-box`，沒有一處以講義的順序呈現。
- kmeans：講義 p.60–64 的 $W(C_k)$、式 12.17、恆等式 12.18 都在收合，正文只寫了群心形式的目標。
- hclust：講義 p.78 的 linkage 表有 Ward（5 種），頁面的查閱表只有 4 種，而且放在收合；Ward 只出現在「深入」收合。講義 p.80 的「rich get richer」、single 最差、Ward 群大小最均勻、非歐氏距離用 average、single 計算快且適合非球狀群，都不在正文。
- manifold：講義 p.39–47 的流形定義、SNE 的 $p_{j\mid i}$、KL 目標與不對稱例子、crowding、t 核、對稱化、梯度、p.47 演算法，正文都只有文字概述，公式全在收合。p.48–53 的五個參數與三個注意事項，大部分在收合或元件說明裡。
- DBSCAN／HDBSCAN（講義 p.81–85）全部在 practical 的收合裡。

**違反來源規則的正文**（非講義、非 ISLP、非 Lab）：
- prologue 的「本章的三條主線」寫的是 PCA／矩陣補全／分群，與講義 p.6 的兩大類（降維與視覺化：PCA、t-SNE；分群：K-means、階層、DBSCAN）不一致。
- pca 正文的「主成分的完整條件」「把係數、得分…連在一起」兩段在收合裡，可以接受；但 `S=X^TX/(n-1)` 與講義的 `/n` 不一致，要統一說明。
- manifold 的「t-SNE 的使用範圍」info 方框提到「lab 範例示範先 UMAP 再分類」，這是 Lab 內容，可以留；Isomap／LLE（sklearn manifold，講義 p.96 連結）在收合，可以接受。
- practical 收合裡的 MiniBatch K-means、BIRCH、Affinity propagation、Fuzzy c-means 更新式、metric learning 的 $d_A$：前兩者來自講義 p.57 連結的比較圖，可以留；但份量過重。

**重複與冗餘**：
- practical 裡 DBSCAN→HDBSCAN 講了兩遍：「從密度鄰域到 HDBSCAN 的階層」與「從 DBSCAN 的固定密度走到 HDBSCAN 的密度階層」，mean shift 也講了兩遍（「Mean shift 的更新式」與「Mean shift：找密度峰」）。
- 「延伸方法、套件用途與理論保證範圍」與「講義延伸方向」（張量、自監督）重複兩次。
- lowrank 的「完整低秩計算」與「最佳低秩近似的解與不唯一性」「SVD 如何一次給出方向…」三段大量重疊；randomized SVD 也講了兩次。
- scaling 的白化講了三次（「從共變異數到白化」「白化與零特徵值」「標準化、PCA 白化與 ZCA 白化要分清楚」）。
- 許多句子讀起來像在回應審稿（「不能把…」「不應硬報成…」「不能宣稱…」），閱讀負擔重。

**錯誤或可疑**：
- prologue 表格的「本頁的節」寫著 `P01–P06`、`P07–P09`，但頁面已經改用節名錨點，這是舊編號殘留。
- lowrank 的 Q&A 提到「下一節 P06 的矩陣補全」：P06 是舊編號。
- pca 元件說明裡的「這就是 P03 那一節要講的另一種解釋」也是舊編號。
- kmeans 的 Q&A 說「分成 K 群大約有 $K^n$ 種方式」：ISLP 原文是 "almost $K^n$ ways"。正確數目是 Stirling 數 $S(n,K)\approx K^n/K!$，這裡應寫成「接近 $K^n$ 的數量級」並在收合說明。

## 2. 新的分節規格（初稿，待三方意見）

| 節 | 講義頁 | 正文 | 收合 |
|---|---|---|---|
| prologue | p.2–6 | 監督 vs 非監督；優點（未標記資料易得、標記困難、Hinton 引言）；挑戰（較主觀、EDA）；四個目標（降維、分群、異常偵測、密度估計）；本章兩大類方法 | 異常偵測 vs 新奇偵測（Q2）；密度估計可當 PDF 嗎（Q3、Q4） |
| pca | p.7–13 | p.7 線性投影與低維子空間；p.8 散佈圖有 $\binom p2$ 張；式 12.3、得分、平均為 0（Q8）；第二主成分不相關⇔正交；至多 min(n−1,p) | 內在維度（Q6、Q7）；平均為 0 的證明、主成分線通過資料中心（Q9）；不相關⇔正交的證明（SE 153928）；n−1 上限（SE 123318） |
| biplot | p.14–16 | 維持 | USArrests 資料說明 |
| lowrank | p.17–19 | 最近的線／平面；式 12.6；式 12.11 搬進正文 | 重建式推導（Q10、Q11：正交基展開）；Eckart–Young |
| pve | p.20–22 | PVE 公式、PVE 總和為 1、scree plot、肘點；講義 p.22「沒有簡單答案、CV 不容易、資訊準則在高維有難度」 | 式 12.11 的逐步推導（Q12、Q13；SE 32174）；M 的偏差—變異（Q14）；PCA 的 CV 怎麼做（SE 93845）與 AIC／BIC（Q15，springer 論文） |
| scaling | p.23–29 | 尺度、唯一性（p.23–24）；**新小節「PCA 怎麼算：EVD 與 SVD」**（p.25–28）：Lagrange、Rayleigh quotient、$Sv=\lambda v$、$S=V\Lambda V^T$、$X=UDV^T$、得分 $XV=UD$；p.29 其他用途（PCR、分群等用前 M 個得分） | Rayleigh quotient 與限制式的等價（Q16、Q17）；第二主成分（Q18）；randomized SVD（Q19，fastai）；matrix cookbook 式子；Wilkinson 的證明；白化與 ZCA（附錄 p.98，只講一次） |
| completion | p.30–38 | 維持，補講義 p.33–35 的 0.63±0.11 vs 0.79±0.08、推薦系統 | Matrix completion（Wikipedia）的條件 |
| manifold | p.39–53 | 流形定義、瑞士捲（Q5、Q21–Q23：PCA 為什麼是線性的）；SNE 的 $p_{j\mid i}$ 與直覺（Q25、Q26）；KL 與不對稱例子（Q27、Q28）；crowding 與 t 核（Q29、Q30）；對稱化；梯度與吸引／斥力（Q33、Q34）；p.47 演算法（Q31）＋**新 t-SNE 元件**；五個參數；三個注意事項 | perplexity 與二分搜尋（附錄 p.99）；early exaggeration 為何讓梯度變大（Q32）；Barnes-Hut／FIt-SNE／opt-SNE；distill 的誤讀例；parametric t-SNE；理論保證（Linderman、Arora）；UMAP；Kobak & Berens 的 PCA 初始化 |
| kmeans | p.54–68 | 開頭小節「分群在做什麼」：p.54 四種用途（Q1 特徵學習）、p.55 分群 vs PCA 與 metric learning、p.56 好的 EDA 分群演算法四條件、p.58 三種方法；接著 $W(C_k)$、式 12.17、$K^n$、式 12.18、演算法 12.2、局部最佳、與 GMM 的關係 | Fuzzy clustering（p.60）；GMM vs K-means（p.64）；naftaliharris 視覺化；sklearn 方法比較圖；metric learning |
| hclust | p.69–80 | 演算法 12.3、讀樹狀圖、巢狀假設、**5 種 linkage 表（含 Ward）放正文**、p.80 的經驗法則 | divisive；FeatureAgglomeration；Ward 推導（jbhender） |
| density（新） | p.81–85 | DBSCAN 定義（核心點含自身、可達、邊界、雜訊）、p.82 流程、p.83 特性（非球狀、穩定、效率、ε 難選）＋**新 DBSCAN 元件**；HDBSCAN：可變密度、`min_cluster_size` | 核心距離、相互可達距離、MST、condensed tree、穩定度（axk51013 中文文；sklearn）；OPTICS；Lab 的 DBSCAN 程式卡與群數計算；sklearn 與 hdbscan 套件 `min_samples` 的差異 |
| practical | p.86–94、106 | 相異度（歐氏 vs 相關，購物例）、尺度（圖 12.16 元件）、驗證（p 值無共識、ESL）、離群值與穩定性、p.91 建議、p.92 類別資料四種做法、結論 | 分群評估指標（sklearn metrics）；p 值（SE 723）；k-prototypes／FAMD；附錄 p.100–105（mean shift、分群當前處理、半監督）；附錄 p.96–97（張量、流形、譜分群、GMM／EM、VB-GMM、自監督）；NCI60 Lab |

## 3. 學生問題處置（簡表）

| Q | 主題 | 位置 |
|---|---|---|
| 1 | feature learning 可以用分群做嗎 | kmeans 開頭正文一句（p.54 第 1 點）＋收合（到各群心的距離、RBF 相似度作特徵） |
| 2 | 異常偵測 vs 新奇偵測 | prologue 收合 |
| 3–4 | 密度估計、能否當 PDF | prologue 正文一句＋收合 |
| 5–7 | 流形定義、內在維度 | manifold 正文；pca 收合（內在維度） |
| 8–9 | 得分平均 0、主成分通過中心 | pca 正文一句＋收合證明 |
| 10–13 | 重建式、變異分解推導 | lowrank／pve 收合 |
| 14 | M 增大是否 bias 小 variance 大 | pve 收合（區分描述性重建 vs 預測補值） |
| 15 | PCA 的 AIC／BIC | pve 收合（PPCA 概似、Minka；講義 p.22 的連結） |
| 16–18 | Lagrange、Rayleigh、v₂ | scaling 正文（EVD 小節）＋收合 |
| 19 | randomized SVD | scaling 收合 |
| 20 | 缺值 PCA | completion 正文已有 |
| 21–22 | PCA 為何是線性、線性子空間 | manifold 正文開頭 |
| 23–24 | 流形、t-SNE 簡介 | manifold 正文 |
| 25–26 | $p_{j\mid i}$ 直覺、SNE 設定 | manifold 正文 |
| 27–28 | KL 不對稱、負的單項 | manifold 正文＋收合 |
| 29–30 | t 核、為什麼 x 軸是距離 | manifold 正文 |
| 31–34 | 演算法、early exaggeration、吸引／斥力、y_j 朝 y_i | manifold 正文＋t-SNE 元件 |

## 4. 講義勘誤（初稿，待三方獨立核對）

| 頁 | 講義寫法 | 正確寫法 |
|---|---|---|
| p.45 | $q_{ij}=(1+\|y_i-y_j\|^2)^{-1}/\sum_{k\ne i}(1+\|y_k-y_i\|^2)^{-1}$ | t-SNE 的分母是全部配對的總和：$\sum_{k\ne l}(1+\|y_k-y_l\|^2)^{-1}$ |
| p.46 | 梯度第一行為 $4\sum_j(p_{ij}-q_{ij})\,q_{ij}(y_i-y_j)(1+\|y_i-y_j\|^2)^{-1}$ | 多了一個 $q_{ij}$；應為 $4\sum_j(p_{ij}-q_{ij})(y_i-y_j)(1+\|y_i-y_j\|^2)^{-1}$ |
| p.46 | $Z=\sum_{j\ne i}(1+\|y_i-y_j\|^2)^{-1}$ | $Z=\sum_{k\ne l}(1+\|y_k-y_l\|^2)^{-1}$；p.47 的寫法才正確 |
| p.46 | 「perplexity is proportional to σ」 | perplexity 隨 $\sigma_i$ 單調遞增，但不是成比例 |
| p.62 | 「There are $K^n$ ways…」 | ISLP 原文是 "almost $K^n$"；精確數目是 Stirling 數 $S(n,K)$ |
| p.11 | 「eigenvalue decomposition of the covariance matrix $X$」 | 應為共變異數矩陣 $X^TX/n$（或 $S$） |
| p.25 | $S=X^TX/n=\sum_i(x_i-\bar x)(x_i-\bar x)^T/n$ | 第一個等號要求 $X$ 已置中 |
| p.60 | $C_k\cap C_{k'}=0$ | 應為 $\emptyset$ |

## 5. 元件規格（初稿）

**t-SNE 吸引／斥力（`w07fx*`）**
- 資料：`gen_unsup_tsne.py` 以固定種子產生 3 群、10 維、共 24 點，perplexity 5，二分搜尋求 $\sigma_i$，烘焙 $P$（對稱化）。
- 畫面：二維嵌入，點依真實群上色（標籤只用來上色）。選一點 $i$ 後，畫出每個 $j$ 對 $i$ 的吸引箭頭 $4\alpha p_{ij}q_{ij}Z(y_j-y_i)$ 與斥力箭頭 $4q_{ij}^2Z(y_i-y_j)$，以及合力。
- 控制：α 滑桿（1–12）、h 滑桿、「走 1 步／走 50 步／重置」、點擊選點（不是拖曳）。
- 讀數：KL（不含 α 的原目標）、$Z$、選定點的吸引力與斥力大小、步數。
- 教學重點：吸引項只對 $p_{ij}$ 大的鄰居顯著；斥力對所有點都有；α 放大吸引，所以初期群先聚攏。

**DBSCAN（`w07db*`）**
- 資料：`gen_unsup_dbscan.py` 以固定種子產生兩個不同密度的群、一個彎月形群與幾個雜訊點，約 80 點，二維。
- 控制：ε 滑桿、minPts 滑桿（含自身）、點擊一點顯示其 ε 鄰域圓。
- 上色：核心點（實心）、邊界點（空心）、雜訊（灰色 ×）；群以顏色區分。
- 邊界點同時落在兩群核心的鄰域內時，依點的索引順序指派給先擴張到它的群，與 sklearn 的做法一致；讀數面板顯示「可歸兩群的邊界點」數目。
- 讀數：群數、核心點／邊界點／雜訊數。
- 驗證：`verify_unsup.py` 比對 sklearn `DBSCAN(eps, min_samples)` 在多組參數下的 core mask 與群分割。
