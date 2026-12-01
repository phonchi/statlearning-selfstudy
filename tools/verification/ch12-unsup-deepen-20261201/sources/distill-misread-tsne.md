# How to Use t-SNE Effectively（Wattenberg, Viégas, Johnson；Distill, 2016-10-13，doi:10.23915/distill.00002）
- URL: https://distill.pub/2016/misread-tsne/
- 講義頁: p.51（錨文字：標題「Caveats」與頁面下方的網址本身）
- 抓取狀態: 部分。`curl` HTTP 200，靜態 HTML 文字全文讀過；文中互動圖（tsnejs 即時計算的 t-SNE 動畫與各 perplexity 縮圖）需 JS 渲染，未看到圖像本身，只能依文字描述。頁尾註明 "Edited on Oct. 18, 2016 to describe and correct issues when perplexity is defined to be larger than the number of points"。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- Perplexity 的直觀："says (loosely) how to balance attention between local and global aspects of your data. The parameter is, in a sense, a guess about the number of close neighbors each point has." 對原論文 "fairly robust … between 5 and 50" 的回應："the story is more nuanced than that. Getting the most from t-SNE may mean analyzing multiple plots with different perplexities."
- 第一個例子用 5 個 perplexity 值比較，之後各例也並排多個 perplexity（文字明確提到的值有 2、30、50、100；完整清單在互動圖中，未渲染）；除特別說明外 "5,000 iterations"、learning rate（"often called 'epsilon'"）= 10。

### 六個教訓（依原文小節）
1. **Those hyperparameters really matter**：兩個分開的 2D 群；perplexity 2 時 "local variations dominate"；perplexity 100 時群合併，"for the algorithm to operate properly, the perplexity really should be smaller than the number of points"。迭代不夠會出現 "strange 'pinched' shapes"（perplexity 30 在 10、20、60、120 步停止的例子），"there's no fixed number of steps that yields a stable result"；"the most important thing is to iterate until reaching a stable configuration"。
2. **Cluster sizes in a t-SNE plot mean nothing**：兩個 Gaussian，一個的分散度是另一個的 10 倍，t-SNE 圖上兩群 "look about same size"。原因："The t-SNE algorithm adapts its notion of 'distance' to regional density variations in the data set. As a result, it naturally expands dense clusters, and contracts sparse ones, evening out cluster sizes … density equalization happens by design"。"you cannot see relative sizes of clusters in a t-SNE plot."
3. **Distances between clusters might not mean anything**：三個各 50 點的 Gaussian，一對的距離是另一對的 5 倍。perplexity 50 時全域幾何看得出來，較低 perplexity 時三群 "look equidistant"，perplexity 100 時一群 "falsely, much smaller"。把每群加到 200 點後 "none of the trial perplexity values gives a good result"——"If we add more points to each cluster, the perplexity has to increase to compensate"；"perplexity is a global parameter"。結論："distances between well-separated clusters in a t-SNE plot may mean nothing."
4. **Random noise doesn't always look random**：500 點、100 維標準 Gaussian；perplexity 2 "seems to show dramatic clusters"，但都是雜訊。perplexity 30 時點 "suspiciously evenly distributed"——這其實反映高維 Gaussian 近似球面上的均勻分布，"the t-SNE plot is more accurate than any linear projection could be"。
5. **You can see some shapes, sometimes**：50 維軸對齊 Gaussian（第 i 座標標準差 1/i）在夠高 perplexity 下看得出拉長形狀；兩條平行線（各 75 點）在某個 perplexity 範圍內看起來正確，但 "the lines are slightly curved outwards"，因為 "t-SNE tends to expand denser regions of data"。
6. **For topology, you may need more than one plot**：兩組各 75 點、50 維同心 Gaussian（一組緊 50 倍），perplexity 30 拓撲正確但小群被誇大；perplexity 50 時外圍變成一個圓，容易被誤讀成一維結構。trefoil knot 在 perplexity 2 跑五次，2 次得到圓、3 次出現人工斷裂；perplexity 50 五次結果（對稱意義下）相同——"some problems are easier than others to optimize"。
- 結論："it's incredibly flexible, and can often find structure where other dimensionality-reduction algorithms cannot. Unfortunately, that very flexibility makes it tricky to interpret."

## 對教學頁面有用的點
- 回答「t-SNE 圖上的群大小、群間距離能不能解讀？」的主要依據就是本文 §2、§3，例子具體（10 倍分散度看起來一樣大；5 倍距離在低 perplexity 下看起來等距；群變大後 perplexity 也得跟著變大）。
- 「群大小沒意義」的機制解釋：每點 σ_i 依局部密度調整（perplexity 固定 → 密集區 σ 小），等於把密度拉平；可連到講義 p.52 "The density also not preserved"。
- 「雜訊也會長出群」：perplexity 太低（如 2）時要特別警覺，對應講義 p.53 "Noise may appear to have some structure"。
- 「跑不夠久會有 pinched 形狀」與「不同 run 可能不同」：對應講義 p.52 "the results obtain in each run may be different"。
- 講義 p.51 寫 "A more direct way to think about perplexity is that it is the continuous analogy to the k number of nearest neighbors for which we will preserve distances"——這句不是出自本文，而與 openTSNE 頁 "Perplexity can be thought of as a continuous analogue to the k nearest neighbours, to which t-SNE will attempt to preserve distances" 幾乎一字不差。頁面引用時應標 openTSNE。
- 本文的「perplexity 要小於點數」以及「同一 perplexity 在不同 n 下意義不同」可與 smallvis 的 "think of perplexity in terms of the fraction of the size of the dataset"、Kobak & Berens 的 n/100 建議互相呼應。
- 互動圖無法在離線頁面重現；若頁面要描述圖，只能依上述文字，不要捏造圖中細節。
