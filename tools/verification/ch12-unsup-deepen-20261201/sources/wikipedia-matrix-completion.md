# Matrix completion（Wikipedia）
- URL: https://en.wikipedia.org/wiki/Matrix_completion
- 講義頁: p.34（deck12_links.tsv 的錨文字為「大寫 M 等於 1 ， principal component𝑀= 1 principal component」，看起來是投影片上的語音字幕殘留；連結位置在「We applied Algorithm 12.1 with $M=1$ principal component」那一行）
- 抓取狀態: OK（`index.php?title=Matrix_completion&action=raw`，HTTP 200，39,706 bytes wikitext；MediaWiki API：pageid 35683165，**revid 1387766076**，timestamp 2026-11-25T09:57:17Z；全文讀完，引用的論文原文都沒有讀）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 定義：「Matrix completion is the task of filling in the missing entries of a partially observed matrix, which is equivalent to performing data imputation in statistics.」例子有 Netflix 評分矩陣、document-term matrix。
- 沒有限制時問題是 underdetermined，需要假設，例如「maximal determinant, is positive definite, or is low-rank」。Netflix 矩陣被認為低秩，因為「user preferences can often be described by a few factors」。一般情況是 NP-hard，「but under additional assumptions there are efficient algorithms that achieve exact reconstruction with high probability」。
- 低秩形式：$\min_X\mathrm{rank}(X)$ s.t. $X_{ij}=M_{ij},\ (i,j)\in E$。
- **假設 1：均勻／Bernoulli 抽樣**。觀測集合 $E$ 從所有大小為 $|E|$ 的子集中均勻抽出；或每格獨立以機率 $p$ 被觀測。
- **假設 2：觀測數量下界**。rank-$r$ 矩陣構成維度 $(n+m)r-r^2$ 的 algebraic variety。每列每欄至少要有一個觀測；若某欄完全沒觀測，對應的奇異向量可任意改動。在 Bernoulli 抽樣下，由 coupon collector 效應，至少需要 $O(n\log n)$ 個觀測；合併起來的下界為 $nr\log n$ 階。
- **假設 3：incoherence**。奇異向量不能太「sparse」。反例是只有 $(1,1)$ 位置非零的矩陣，幾乎每一格都得觀測才能還原。Candès–Recht 定義 coherence
  $$\mu(U)=\frac nr\max_i\|P_Ue_i\|^2 ,$$
  並要求 $\mu(U),\mu(V)\le\mu_0$，以及 $\sum_ku_kv_k^\dagger$ 的元素絕對值 $\le\mu_1\sqrt{r/(mn)}$。
- Convex relaxation（Candès–Recht）：用 nuclear norm $\|M\|_*$（奇異值和）取代 rank，類比於以 L1 取代 L0。若觀測數量達到 $\max\{\mu_1^2,\sqrt{\mu_0}\mu_1,\mu_0n^{0.25}\}\,nr\log n$ 階，則以機率 $1-c/n^3$ 唯一還原。Candès–Tao 在 strong incoherence 下改進到 $\mu_3^2nr(\log n)^6$ 階。
- 有雜訊時（Candès–Plan）：$\min\|X\|_*$ s.t. $\|P_\Omega(X-Y)\|_F\le\delta$，誤差與雜訊水準 $\delta$ 成正比。
- Gradient 法（Keshavan–Montanari–Oh）：trim → 投影到前 $r$ 個 principal components → 在 Grassmann manifold 上做 gradient descent。觀測數量為 $nr\log n$ 階時可精確還原。
- **Alternating least squares**：$X=UV^\top$，交替求最佳的 $U$ 與 $V$；「formed a major component of the winning entry in the Netflix problem」。Jain–Netrapalli–Sanghavi 的 AltMinComplete 有理論保證：$|\Omega|=O((\sigma_1^*/\sigma_k^*)^6k^7\log n\log(k\|M\|_F/\epsilon))$。
- 其他：Gauss–Newton（GNMR）、discrete-aware matrix completion；應用包括 collaborative filtering、system identification、IoT localization（2D 時 rank 2）、social network recovery。

## 對教學頁面有用的點
- **矩陣補全的條件**（學生常問）可以整理成三點：(1) 真實矩陣**低秩**（或近似低秩）；(2) 觀測位置**隨機**（均勻／Bernoulli 抽樣），且每列每欄至少要有觀測；(3) **incoherence**：資訊分散在很多格，不集中在少數格。數量上至少需要約 $nr\log n$ 個觀測。
- **與講義、ISLP 的關係**：
  - Wikipedia **沒有**描述 ISLP 的 Algorithm 12.1（先用欄平均填補，再反覆「做 PCA、只更新缺值」）。最接近的是 alternating minimization／低秩分解法。ISLP 註腳 5 說 Algorithm 12.1 即 Mazumder, Hastie & Tibshirani (2010) 的「Hard-Impute」；註腳 6 說每次迭代會讓目標 (12.14) 下降，但「not guaranteed to achieve the global optimum」。這兩點 Wikipedia 都沒有提到。
  - 講義 p.31 說「if the data is missing at random」；ISLP 12.3 節說「appropriate if the missingness is random」，並以磅秤沒電（可用）對比病人太重上不了秤（informative missingness，不可用）。Wikipedia 理論用的是**均勻／Bernoulli 抽樣觀測位置**，比統計學上的 MAR 更強：觀測與否和矩陣的值、位置都無關。頁面應說清楚，理論保證依賴的是這個較強的抽樣假設。另外，Netflix 評分大概不是隨機缺漏，因為人傾向挑自己會喜歡的片來看並評分（這是筆記者補充，Wikipedia 與 ISLP 都沒有這樣寫）。
  - ISLP 的 Algorithm 12.1 是固定 rank $M$ 的「Hard-Impute」（ISLP 註腳 5）；Wikipedia 的 nuclear-norm 形式則是凸鬆弛路線。（筆記者補充，未核對：Mazumder et al. 2010 的同一篇論文也提出對應 nuclear norm 的「Soft-Impute」；本組沒有讀該論文。）這一點可以放在收合區當延伸。
- 講義 p.34–35 的 USArrests 例子（$p=4$、$M=1$）其實違反「低秩＋大量隨機觀測」的理想條件。ISLP 自己也說「The USArrests data has only four variables, which is on the low end for methods like Algorithm 12.1 to work well」，所以只遮掉 10%、每州最多一個值。頁面可以引用這句來解釋為何相關係數只有 0.63。
- **Wikipedia 本身的可疑處**（引用時要避開或加註）：
  - 「at least $4nr-4r^2$ entries must be observed」引用的是 Xu (2018)〈The minimal measurement number for low-rank matrix recovery〉。依論文標題，該文談的是一般線性量測，不是逐格抽樣；原文未讀，對逐格觀測是否適用存疑。
  - 「If row $j$ is unobserved, the $j^{\text{th}}$ left singular vector … $u_i$ can be arbitrary」把列索引和奇異向量索引混在一起，說法不精確。
  - AltMinComplete 的回傳式「$X=\hat U^T(\hat V^T)^T$」中，上標 $T$ 同時代表「第 $T$ 次迭代」和「轉置」，意思是 $\hat U^{(T)}(\hat V^{(T)})^\top$。式子本身沒錯，但記號容易誤讀；同段迴圈中的 $\hat U$ 也少了迭代上標。
  - coherence 定義中 $\max_{i<n}$ 應為 $i\le n$。
  - 「High-rank matrix completion in general is NP-hard」與「alternating minimization … more successful in practice」都標了 `{{Citation needed}}`；Führling et al. (2023) 引文的 DOI 是佔位符 `10.1109/TSP.2023.XXXXXXX`。
