# 33 問對照表（ChatGPT share 6b14ea07，講義 12 後半 p.50–92）

處置分四類：**已涵蓋**（沒改，或只做潤稿）、**擴充收合**、**新收合**、**正文**（講義、ISLP 或 Lab 已有，正文用 2–4 句補直覺）。頁面上的位置以節 id 與收合 id 表示。ChatGPT 的回答只當作學生卡在哪裡的線索；寫進頁面的數字都由 `verify/verify_ch12b.py` 或原始碼核對過。

| 問 | 學生的疑問 | 講義頁 | 處置與位置 |
|---|---|---|---|
| Q1 | Barnes–Hut 為什麼只能 ≤3 維、要稠密資料 | p.53 | 擴充收合 `w07-detail-tsne-speed`：吸引項靠近鄰、斥力項靠空間樹，有 2^M 個子格；scikit-learn 在 `n_components>3` 時報錯；兩種方法都接受 CSR，只有 1.6 的 `init='pca'` 不行。正文改為「三維以下」 |
| Q2 | t-SNE 不是靠最近鄰嗎 | p.50–53 | 同上收合：原始 t-SNE 對所有點對算 p；BH 只取 ⌊3u⌋ 個近鄰（scikit-learn 取 min(n−1, ⌊3u+1⌋)）。參數表的 perplexity 改為「有效鄰居數」 |
| Q3 | 原本 t-SNE 就用 kNN 了嗎 | p.53 | 同 Q2 |
| Q4 | 用分群傳播標籤 | p.54 | 擴充半監督段落的收合：補一句「群不等於類別」 |
| Q5 | 一群裡有不同標籤怎麼辦 | p.54 | 擴充同一收合：多數決、軟標籤、加大 K 或再分群、先不傳；`LabelPropagation` 與 `LabelSpreading` |
| Q6 | affinity 與相似度、metric learning | p.55 | 已涵蓋（`w07-detail-metric-learning`） |
| Q7 | fuzzy clustering | p.60 | 已涵蓋（GMM／fuzzy c-means 收合） |
| Q8 | 為什麼通常用歐氏距離 | p.62 | 已涵蓋（kmeans 正文、式 12.17–12.18） |
| Q9 | W(C_k) 跟一般變異數不同嗎 | p.62 | 正文：固定特徵 j 時，除以 \|C_k\|−1 就是 s²_kj，所以 W(C_k)=2(\|C_k\|−1)Σ_j s²_kj；它量的是整群的總分散 |
| Q10 | 為什麼每一步目標值都下降 | p.64 | 已涵蓋（正文兩步論證、`w07-detail-kmeans-advanced` 證明） |
| Q11 | 不懂 | p.64 | 擴充 `w07-detail-kmeans-advanced`：固定點只代表單獨一步無法再改善（ISLP 圖 12.9 的 310.9、320.9 對 235.8）；新增一維例 36→12→4，並說明 inertia 與 ΣW(C_k) 差兩倍（最後的值為 8） |
| Q12 | 請用數學說明 | p.64 | 同 Q11 |
| Q13 | K-means++ 的想法 | 講義外 | 擴充 Q&A「K-means 為什麼每次跑可能給不同答案」（標題加「多重初始化與 K-means++」）：D² 抽樣、1:100:121 例、貪婪版、8(ln K+2) 界 |
| Q14 | 為什麼找 elbow | p.67 右圖 | 新收合 `w07-detail-kmeans-k`；正文 p.67 那句補上講義圖在 K=4 的肘點，並連到收合 |
| Q15 | 一定單調嗎 | 講義外 | 同上收合：J*_{K+1} ≤ J*_K 的證明；實際跑一次可能往上翹（模擬 5938.2／7396.4／1836.2）；題庫第 3 題 |
| Q16 | Mini-batch K-means 的好處 | 講義外 | 擴充 `w07-detail-cluster-compare`（標題加「含 Mini-batch K-means」）：更新式、O(bKp)、預設 1024 |
| Q17 | 是算梯度還是單純子抽樣 | 講義外 | 同上：η=1/N_k 的更新等於對 ½‖x−μ‖² 做 SGD（Sculley 2010） |
| Q18 | divisive 與 FeatureAgglomeration | p.67–70 | 已涵蓋（`w07-detail-hclust-advanced`） |
| Q19 | 「階層」的意思 | p.70 | 正文 `w07-nested`：C^(h1)_i ⊆ C^(h2)_j，K-means 沒有這個保證 |
| Q20 | centroid linkage 的反轉 | p.78 | 擴充 `w07-detail-hclust-advanced`：三點例（高度 2 接著 1.8）、為什麼 single／complete／average／Ward 不反轉；題庫第 2 題 |
| Q21 | Ward 的數學意義 | p.78–80 | 已涵蓋（Ward 合併成本與證明） |
| Q22 | 為什麼 single 會串成大群、complete 不會 | p.80 | 正文：single 是距離 ≤ h 的連通塊，complete 的群直徑 ≤ h；收合放 {0..4} 例；題庫第 1 題 |
| Q23 | 直覺一點 | p.80 | 正文：「朋友的朋友」與「每個人彼此都熟」 |
| Q24 | rich get richer | p.80 | 已涵蓋 |
| Q25 | DBSCAN 的邊界點 | p.81–82 | 已涵蓋 |
| Q26 | DBSCAN 與譜分群 | p.83 | 已涵蓋（收合）；表格「對子樣本也大致穩定」補上「參數重新調過的話」 |
| Q27 | HDBSCAN 圖為什麼是這樣 | p.85 | 正文改寫（兩團一直都在，變的是外圍的雜訊）；擴充 `w07-detail-density-lab`：min_samples 跟著 min_cluster_size、28/48/78/96 與 137、兩個套件差 1 |
| Q28 | HDBSCAN 的原理 | p.84 | 已涵蓋（HDBSCAN 收合） |
| Q29 | Scaling 想講什麼 | p.88 | 正文：依用途決定（ISLP 襪子例）；乘上 a 等於給權重 a² |
| Q30 | 那要選哪個 | p.88 | 同 Q29：預設標準化，但雜訊變數也會被放大 |
| Q31 | 替群算 p 值 | p.89 | 已涵蓋（`w07-detail-cluster-pvalue`）；第二輪把 Monte Carlo 與 clusterboot 分開寫 |
| Q32 | 不是每點都該分群（mixture） | p.90 | 已涵蓋；離群值段落加上連到 `w07-detail-mixtures` |
| Q33 | 混合型資料 | p.92 | 已涵蓋 |

統計：已涵蓋 12 問（Q6–8、Q10、Q18、Q21、Q24–25、Q28、Q31–33；其中 Q31 第二輪改寫），擴充收合 12 問（Q1–5、Q11–13、Q16–17、Q20、Q27），新收合 2 問（Q14–15），正文 7 問（Q9、Q19、Q22–23、Q26、Q29–30）。Q14、Q27 也各有一句正文。
