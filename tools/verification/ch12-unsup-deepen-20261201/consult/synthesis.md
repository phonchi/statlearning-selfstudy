# 三方架構意見綜合與定案（2026-12-01）

原文：`fable_arch.md`（Fable 5.2，job `d54be52f-261a-4ce3-afe3-f7edf0a3fcf2`）、`astra_arch.md`（Astra，Codex `gpt-6.2-astra`，job `bea315f1-0178-4be5-8fc3-0c1297a8310d`）、`gemini_arch.md`（Gemini 4 Neon High，agy，job `043aadbf-a831-405a-9804-c498ecec6960`）。主筆初稿 `audit.md`。

使用者的指示是：有共識或二比一多數就直接定案。以下標註為「共識」的是三方一致，「2:1」的是多數決（括號內是少數方）。

## 1. 分節與歸屬

| 節 | 講義頁（徽章） | 決定 |
|---|---|---|
| prologue | p.2–6 | 共識：監督／非監督（p.2）、優點（p.3）、挑戰（p.4）、四個目標（p.5，密度估計與異常偵測各一句）、兩大家族五個方法（p.6）。Hinton 引言、離群／新奇偵測、密度估計能否當 PDF 放收合 |
| pca | p.7–12 | 共識：p.7 低維子空間動機、$\binom p2$ 張散佈圖、$Z_1$ 與正規化、得分 $z_{i1}$、式 12.3 的最佳化（提回正文）、得分平均為 0、第二主成分不相關⇔正交、$\min(n-1,p)$。正文最後一句前向連結到 scaling 的「PCA 怎麼算」 |
| biplot | p.13–16 | 2:1（Fable 放 pca）：p.13 的 pop／ad 例當開場 |
| lowrank | p.17–19 | 共識：最近直線／平面、重建式 $x_{ij}\approx\sum_m z_{im}\phi_{jm}$（正交基展開，回答 Q10）、式 12.6 提回正文。收合：Q9–Q11 證明、因子不唯一、Eckart–Young、張量分解（p.96） |
| pve | p.20–22 | 共識：總變異、$\mathrm{Var}(Z_m)$、式 12.11 變異分解提回正文、PVE、scree、p.22「沒有簡單答案」。收合：分解推導（SE 32174）、M 的偏誤與變異（Q14）、遮格交叉驗證（SE 93845）、PPCA 的 AIC／BIC 與高維 GIC（Q15） |
| scaling | p.23–29 | 2:1（Fable 主張拆給 pca 與 lowrank）：標題改為「尺度、符號與 PCA 怎麼算」。正文：尺度（p.23）、唯一性（p.24）、新小節「PCA 怎麼算：特徵分解與 SVD」（$S=X^TX/n$ 須置中、$Sv=\lambda v$、$S=V\Lambda V^T$、$X=UDV^T$、得分 $XV=UD$）、p.29 其他用途收尾。收合：Lagrange 與 Rayleigh quotient（Q16–18）、randomized SVD（Q19）、$n$ 與 $n-1$、白化／ZCA（p.98，只留一份） |
| completion | p.30–38 | 共識：維持，補「秩限制才讓觀測格約束缺失格」（Q20）與 0.63±0.11 對 0.79±0.08 |
| manifold | p.39–53 | 共識：流形與瑞士捲（Q5、Q23；修正目前寫反的句子）、PCA 為何是線性（Q21）、同尺度（p.40）、SNE 的 $p_{j\mid i}$（Q25–26）、KL 與不對稱例（Q27–28）、crowding 與 t 核（Q29–30）、對稱化、正確的梯度與吸引／斥力（Q33–34）、p.47 演算法（Q31–32）＋**新 t-SNE 元件**、五個參數、注意事項（p.51–53）。收合：perplexity 與二分搜尋（p.99）、梯度推導、SNE 梯度、Barnes–Hut／FIt-SNE／opt-SNE、parametric t-SNE、理論保證、UMAP、Isomap／LLE（p.96）、內在維度（Q6–7）。刪除「ESL 進階」標記（2:1，Astra 提議，Fable／Gemini 未反對；講義範圍本來就含 t-SNE） |
| kmeans | p.54–68、100、104–105 | 共識：開頭「分群在做什麼」：p.54 用途（含特徵學習，Q1）、p.55 分群 vs PCA、p.56 好的 EDA 分群四條件、p.58 三種方法對照；接著 p.59–68：分割定義、$W(C_k)$、式 12.17、「接近 $K^n$」、式 12.18、演算法 12.2、局部最佳。收合：GMM 與 EM（p.64、96）、fuzzy、metric learning、sklearn 比較圖、p.100 乳癌例、p.104–105 分群當特徵與半監督（2:1，Gemini 主張 practical） |
| hclust | p.69–80 | 共識：演算法 12.3、讀樹、巢狀假設、**五種 linkage 表含 Ward 放正文**、p.80 的經驗法則。「相異度也要選」移走，只留一句指向 practical。收合：Ward 推導、分裂式、FeatureAgglomeration |
| density（新） | p.81–85 | 共識：DBSCAN 定義（含自身、至少 minPts）、p.82 流程、p.83 四點（對回 p.56 四條件）＋**新 DBSCAN 元件**、HDBSCAN（p.84–85）。收合：相互可達距離／MST／condensed tree、OPTICS、譜分群（p.83、96）、mean shift（p.101–103）、Lab 的 DBSCAN 與 HDBSCAN 程式卡 |
| practical | p.86–94、97、106 | 共識：相異度（歐氏 vs $1-r$，購物例）、尺度（襪子元件）、驗證（p.89）、離群值與穩定性（p.90）、建議（p.91）、類別資料四種做法（p.92）、結語（p.93–94）、p.106 清單。收合：評估指標、分群 p 值、k-prototypes／FAMD、NCI60 Lab、自監督（p.97）。練習區的第三方解答連結移入收合 |

## 2. 既有內容的修正（逐條核對後採納）

已用資料或原始檔核實：
- 瑞士捲句寫反（Astra）：應是「不同捲層在空間中很近，沿紙面卻很遠」。
- 「t-SNE 會把稀疏的團擴張、密的團壓縮」寫反（Astra）：distill 原文是 "expands dense clusters, and contracts sparse ones"。
- 襪子元件加入離群值後「剩下八位全部被擠進另一群」只在原始次數成立。暴力窮舉 2-means 的結果：標準化與金額尺度都是 4／5（Astra）。
- centroid linkage 的元件樹沒有反轉：`FRAMES_w07dendro` 四棵樹的合併高度都單調。正文改成「一般可能出現，這份資料沒有」。
- biplot 收合的「用 components_.T 讀負荷量」與 Lab 不符：Lab 直接用 `components_` 的列（Gemini）。
- pca 測驗「scores 的每一行是一個州」用錯詞，應為「每一列」（三方）。
- pca 收合「列空間至多 $n-1$ 維」應為行（column）空間；lowrank 證明裡的「行空間」應為列空間（Fable）。
- scaling「講義也使用每欄一筆觀察的排列」與講義 p.25 不符（三方）。
- pve「第四個不到一半的一半」：應是第四個不到第三個的一半（Fable）。
- kmeans 正文寫「先指派再更新」，與演算法 12.2 的「(a) 算形心 (b) 指派」順序相反（Gemini）。
- 「曲線壓平就是收斂了」改為「指派不再改變才是收斂」（Astra）。
- 「任何時候把資料丟去分群，它一定會給你群」限於 K-means 與階層式分群，DBSCAN 可能全部判為雜訊（Astra）。
- 舊節號殘留（P01–P09、P02、P03、P06、「lab 範例 與 51」）全部改成節名連結。
- 共變異數分母全章統一用 $1/n$（講義、ISLP），只在 scaling 收合說明 sklearn 用 $n-1$。

刪除或移入收合的非講義正文：biplot 的箭頭夾角 cosine；scaling 表中「房價、畫素、0–1 比例、0/1 指示變數」各列；LAPACK；「讓負荷量總和為正」；numpy 比較穩定；completion 的「四個獨立變數」與「病人太重」（改回 ISLP 原例）；kmeans 的 sklearn 預設值；hclust「average 統計上性質較好」；practical 的「10–20%」；manifold 開頭的 `transform()` 方框（改用講義 p.53 的說法）。

刪除重複：白化只留一份、DBSCAN→HDBSCAN 只留一份、mean shift 只留一份、混合型資料只留一份、選維度只留一份、張量與自監督只留一份、t-SNE 機率與梯度只留正文＋一個推導收合。刪掉防衛句與「對回講義的演算法，避免三個記號陷阱」整段（違反決策 5）。

## 3. 元件定案

**t-SNE 吸引力與斥力（`w07fx*`，manifold）**
- 資料：`gen_unsup.py` 新增 `FRAMES_w07fx`。固定種子，以二分搜尋求 $\sigma_i$，烘焙對稱化的 $P$ 與一組 $[-0.01,0.01]^2$ 的初始座標（p.47）。
  - 原定 10 維 3 群各 6 點（18 點）、perplexity 5，是三方建議點數的中間值。
  - **實作時改為 3 群各 8 點（24 點）、perplexity 4**：模擬發現每群 6 點、perplexity 5 時，各群在嵌入中會縮成一點（群內與群間距離比約 0.002–0.03），看不出群內結構。24 點、perplexity 4、h=5 時比值約 0.15（`verify/sim_tsne_params.py`，用法 `python sim_tsne_params.py 8 4`）。
- 更新：完全照 p.47，$y_i\leftarrow y_i-h\sum_j(\alpha p_{ij}-q_{ij})q_{ij}Z(y_i-y_j)$，$Z$ 為全域和。前 50 步用滑桿的 α（early exaggeration 階段），之後自動恢復 α=1，階段顯示在讀數（Astra、Fable）。
- 箭頭（三方共識）：從所選 $y_i$ 出發。綠色吸引 $h\alpha\sum_jp_{ij}w_{ij}(y_j-y_i)$，紅色斥力 $h\sum_jq_{ij}w_{ij}(y_i-y_j)$，橘色合力。三支用同一倍率，倍率標在圖上。驗收條件：暫停時調高 α，只有綠箭頭變長（Astra）。
- 控制：α 滑桿 1–12、步長 h、單步、跑 50 步、重置、點選 $i$（點擊，不做拖曳；2:1，Gemini 主張拖曳）。
- 讀數：步數、階段、α、$Z$、KL（一律用 α=1 的 $P$ 計算）、吸引力與斥力長度，以及所選點最強鄰居 $j$ 的 $p_{ij}$、$q_{ij}$、$\alpha p_{ij}-q_{ij}$。

**DBSCAN（`w07db*`，density）**
- 資料：採 Astra 的構造，再加 Fable 的稀疏群。左右兩個密盤（中心 $(\pm1.6,0)$、半徑 0.15，各 12 點）、橋點 $(\pm0.9,0)$、原點一點、上方稀疏群（中心 $(0,1.8)$，8 點）、遠處孤點 2 個。
  - 預設 ε=1、minPts=4 時，原點的鄰域只有自己和左右兩個橋點，所以原點是兩群共享的邊界點。
  - minPts 降到 3 時，原點變成核心點，兩群接成一群。
- 規則：minPts 含自身、$d\le\varepsilon$、只有核心點能擴張；邊界點依走訪順序歸給先到的群。有「反轉走訪順序」按鈕：核心連通分量不變，共享邊界點會換群（Astra、Gemini）。
- 畫法：核心點實心，邊界點空心，雜訊為灰色 ×。共享邊界點加雙色外框。點選一點會顯示它的 ε 圓與「圓內點數（含自身）」。可切換顯示核心點之間的連線（Gemini）。
- 驗證：`verify_unsup.py` 比對 sklearn `DBSCAN` 的核心點遮罩與群分割（邊界點不計）。

## 4. 學生問題

依三方的 C 表處置。共同指出的 ChatGPT 問題：
- Q6「就是 3」過強，應為「至多 3，非退化時等於 3」（Astra）。
- Q15 的 PPCA 公式未提 $p\ge n$ 時尾端特徵值為 0（Gemini）。
- Q31 誤指新版講義的符號錯誤（三方）。
- Q32 的含 α 式子不是 KL 的梯度（Astra、Gemini）。
- Q33 把梯度的正項叫「吸引力」，結果方向反了（Gemini），這也是 Q34 會問出來的原因。

正文一律把「力」定義在負梯度那一側。

## 5. 題庫與詞彙卡

- 題庫 8 題，取三方建議的交集並重寫成四選一：
  1. 第一負荷向量＝S 的最大特徵向量
  2. 得分是 $UD$
  3. 累積 PVE 與 RSS／TSS
  4. SNE 單項成本為負
  5. α 只放大吸引項
  6. perplexity 的有效鄰居數
  7. 相關係數距離配 average linkage
  8. DBSCAN 的核心／邊界／雜訊判定，以及 HDBSCAN 的動機
- 詞彙卡新增 10 張：內在維度、線性子空間、Rayleigh quotient、randomized SVD、擁擠問題、early exaggeration、Ward linkage、核心點、邊界點與雜訊點、HDBSCAN。既有卡要先查重複，例如 perplexity 已有。

## 6. 講義勘誤清單（交給使用者，頁面不註明）

見 README，三方共同確認：
- p.45 $q_{ij}$ 的分母；
- p.45「t 核也緩解 outlier 問題」的歸因（原論文是靠 $P$ 的對稱化）；
- p.46「perplexity is proportional to σ」、梯度第一行多一個 $q_{ij}$、$Z$ 應為全域和；
- p.11「covariance matrix X」；
- p.25／28 未註明置中；
- p.26 Lagrangian 是取駐點，不是無限制最大化；
- p.60 $=0$ 應為 $\emptyset$；
- p.62「$K^n$ ways」；
- p.82「more than」與 p.81 的「at least」矛盾；
- p.53「flt-tsne」與「smaller than 3」；
- p.106「ESL chapter 13」應為 14；
- p.14 USAarrests；
- p.34、p.89 PDF 文字層殘留的公式替代文字（匯出產物）。

新版 p.47 的更新式正確。
