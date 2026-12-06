"""第 12 章 kmeans、hclust、density（新節）、practical、reference 整節重寫（2026-12-01，HANDOFF §33）。

正文只用講義 12、ISLP 第 12 章與課程中文 Lab；講義連結（tools/verification/ch12-unsup-deepen-20261201/sources/）
與其他補充只放收合。規格見同目錄 consult/synthesis.md（三方定案）與 audit.md。
新元件 w07db（DBSCAN 的核心點、邊界點、雜訊點）的資料是 FRAMES_w07db（tools/frames/gen_unsup.py）。
"""
from ens_common import btn, slider
from unsup_common import (SEC, URL, detail, grab_block, grab_details, grab_qa, grab_quiz, grab_viz, info, lab,
                          links, proof, qa_wrap, quiz, rows_card, svg, table, viz)


def _swap(s, old, new):
    """沿用上游的字串更正：old 必須恰好出現一次。"""
    if s.count(old) != 1:
        raise ValueError(f"unsup_c：要更正的字串出現 {s.count(old)} 次：{old[:40]}")
    return s.replace(old, new)


# ───────────────────────────── kmeans ─────────────────────────────

def _kmeans(old):
    b = old["kmeans"]
    km_viz = grab_viz(b, "w07kmSvg")
    km_viz = _swap(km_viz, "這就是式 12.18 保證的事。曲線壓平就是收斂了。",
                   "這就是式 12.18 保證的事。曲線持平不等於收斂，要等到<strong>指派不再改變</strong>才算停下來。")
    km_lab = grab_details(b, "w07-detail-kmeans-lab")
    km_proof = grab_details(b, "w07proof-kmeans")
    old_pr = old["practical"]
    gmm_proof = grab_details(old_pr, "w07proof-gmm")
    qa_pca = grab_qa(old_pr, "Q：PCA 與分群都在「找結構」，差在哪？")
    qa_pca = _swap(qa_pca, "（lab 儲存格 178 就對 NCI60 的前五個得分向量做階層式分群）",
                   "（Lab 就對 NCI60 的前五個得分向量做階層式分群）")

    opening = r'''
  <h3 id="w07-cluster-what">分群在做什麼</h3>
  <p>分群（clustering）是在資料裡找子群：把觀測分成幾個不重疊的組，讓同一組裡的觀測彼此相似。
  分完群之後，結果還能再利用。講義列了四種用途：</p>
  <ol>
    <li><strong>特徵學習</strong>：可以量每筆資料和每一群有多親近，例如到 $K$ 個群心的距離。
    這樣 $p$ 維資料就換成 $K$ 維的新表示。</li>
    <li><strong>對觀測分群，也可以對特徵分群</strong>：前者找觀測的子群；後者把相似的變數歸在一起（feature clustering），可以拿來降維。</li>
    <li><strong>半監督學習</strong>：只有少數標籤時，先分群，再把標籤傳給同一群的其他資料。</li>
    <li><strong>異常偵測</strong>：和每一群都不親近的點，可能是異常。</li>
  </ol>
''' + table(["", "PCA", "分群"], [
        ["共同點", "用少數摘要化簡資料", "用少數摘要化簡資料"],
        ["找什麼", "能解釋大部分變異的低維表示", "彼此同質的子群"],
        ["每筆資料得到", "一組連續的新座標（得分）", "一個群標籤"],
    ]) + r'''
  <p>分群之前，要先說清楚兩筆觀測「相似」是什麼意思。這通常是領域問題，要依對資料的了解決定；
  距離的選擇在<a href="#practical">分群的實務問題</a>一節再談。</p>

<div class="info-box">
  <span class="info-label">好的探索式分群演算法要滿足什麼</span>
  <strong>1. 寧可不給答案，也不要給錯：</strong>做探索式分析是為了認識資料，錯誤的群比沒有結果更糟，所以演算法要保守。<br>
  <strong>2. 參數直覺：</strong>對資料所知不多時，參數也要能大致設對。<br>
  <strong>3. 群要穩定：</strong>換一組隨機初始值、換一份子樣本，或稍微改參數，群都應該大致相同，或以可預期的方式改變。<br>
  <strong>4. 效能：</strong>要能處理大資料；子樣本若小到不具代表性，分群就失去意義。
</div>
''' + table(["方法", "要先決定群數嗎", "每一點都要入群嗎", "本頁"], [
        ["K-means", "要，先指定 $K$", "要", "本節"],
        ["階層式分群", "不用；一棵樹狀圖一次給出 1 到 $n$ 群", "要", SEC("hclust", "階層式分群")],
        ["DBSCAN", "不用", "不用；只抽出密集的群，稀疏的背景標成雜訊", SEC("density", "密度分群")],
    ])

    uses_detail = detail("w07-detail-cluster-uses", "分群當特徵、標籤傳播，以及乳癌樣本的例子", r'''
<h3>把分群結果當成監督式模型的輸入</h3>
<p>講義附錄列了三種做法。第一，把群標籤當成一個新的類別特徵：群把特徵之間複雜的關係切成較簡單的幾塊，模型可以一塊一塊學。第二，用到各群心的距離 $d_{i1},\dots,d_{iK}$ 當連續特徵；講義的例子是用經緯度分群，再加上 D_C0、…、D_C3 四欄距離。第三，對特徵分群後，用平均之類的 pooling 函數把同群的特徵合併（feature agglomeration，見<a href="#hclust">階層式分群</a>一節的收合）。</p>
<p>群編號只是名稱，0、1、2 沒有大小順序，要當類別處理。做交叉驗證時，分群也要只在每個訓練折上擬合，否則測試資料的資訊會漏進特徵。</p>
<h3>半監督學習：先分群，再標註代表點</h3>
<p>標籤很少、未標記資料很多時，可以先分群，再請人標註最靠近群心的那幾筆。用這些代表點訓練，通常比隨機挑資料標註好。進一步把標籤傳給同一群的其他點，叫做標籤傳播（label propagation）。這依賴「同一群大致屬於同一類」的假設；群不等於類別，一群裡混了不同類別時，錯誤也會跟著傳出去。</p>
<p>一群裡已標記的點若有不同類別，就不能直接把其中一個標籤傳給整群。常見的處理有幾種：多數決；軟標籤，依群內已知標籤的比例給機率，例如 3 個 A、1 個 B 就給 0.75 與 0.25；把 $K$ 調大，或只對這一群再分一次，看不同類別能不能分開；衝突太嚴重就先不傳。另一條路是不整群一起貼，改在相似度圖上逐點擴散標籤：scikit-learn 的 <code>LabelPropagation</code> 固定已知標籤，<code>LabelSpreading</code> 允許已知標籤稍微改變，比較能容忍標錯的資料。</p>
<h3>乳癌組織樣本的例子</h3>
<p>講義附錄的例子：$n$ 筆觀測是乳癌病人的組織樣本，$p$ 個特徵是腫瘤分期、分級等臨床量測，或基因表現量。若有理由相信樣本之間存在幾種未知的亞型，分群可以用來找出這些子群。這是非監督問題，因為我們要從資料本身找結構，沒有現成的亞型標籤。</p>
''' + links([(URL["wiki_cluster"], "Wikipedia：Cluster analysis"),
              ("https://scikit-learn.org/stable/modules/semi_supervised.html", "scikit-learn：Semi-supervised learning")]))

    compare_detail = detail("w07-detail-cluster-compare", "scikit-learn 的分群方法比較圖怎麼讀（含 Mini-batch K-means）", r'''
<p>講義引用了 scikit-learn 使用手冊的分群總覽：同一組模擬資料（同心圓、彎月、幾團斑點、均勻雜訊）跑過十多種方法並排比較。讀這張圖時，可以先問三件事：方法要不要先給群數；能不能處理非球狀的群；擬合後能不能直接替新資料指派群。K-means、高斯混合模型可以對新點預測群；DBSCAN、HDBSCAN、譜分群與凝聚式分群只替訓練資料貼標籤，沒有直接的 predict。</p>
<p>圖中另外幾個方法的想法：MiniBatch K-means 每次隨機抽一小批資料（scikit-learn 預設 1024 筆），把批內每一點指派給最近的群心，再把群心往這些點移一點：</p>
$$\mu_k\leftarrow(1-\eta_k)\,\mu_k+\eta_k\,x_i,\qquad \eta_k=\frac{1}{N_k},$$
<p>$N_k$ 是到目前為止分到第 $k$ 群的累計樣本數（同一筆被抽到幾次就算幾次）。各筆權重相同、群心沒有被重新初始化時，群心一直等於「所有分到它的樣本」的平均；它也正好是對 $\tfrac12\|x_i-\mu_k\|^2$ 做一步學習率 $1/N_k$ 的隨機梯度下降（Sculley 2010），因為這個損失對 $\mu_k$ 的梯度是 $\mu_k-x_i$。所以它不只是抽一個子樣本跑一般的 K-means，而是邊抽邊更新，學習率隨累計樣本數變小。每一批只要 $O(bKp)$ 的計算（$b$ 是批量），速度快，代價是每一步不保證整份資料的目標下降，結果通常比完整的 K-means 稍差。</p>
<p>BIRCH 先把資料壓成可合併的小摘要 $(N,\sum x_i,\sum\|x_i\|^2)$，再對摘要分群。Affinity propagation 在點之間傳遞「誰適合當代表點」的訊息，挑出代表點（exemplar）。這些模擬資料上的表現只說明各方法的偏好，沒有哪一種方法在所有資料上都最好。</p>
<p>K-means 的互動視覺化（Naftali Harris）可以自己放點、看每一輪指派與更新；若隨機挑 $K$ 個點當初始群心，而且 $K$ 個真實群的大小相近，這 $K$ 個點剛好各落在不同真實群的機率約為 $K!/K^K$，$K$ 一大就很小，這也是要多跑幾組初始值的原因。</p>
''' + links([(URL["sk_cluster"], "scikit-learn：Clustering 使用手冊"),
              (URL["nh_kmeans"], "Naftali Harris：K-means 互動視覺化"),
              ("https://scikit-learn.org/stable/modules/clustering.html#mini-batch-k-means", "scikit-learn：Mini Batch K-Means")]))

    metric_detail = detail("w07-detail-metric-learning", "距離學習（metric learning）", r'''
<p>講義提到，若不知道該用什麼相似度，可以考慮 metric learning：從資料學一個 Mahalanobis 型的距離</p>
$$d_M(x,x')=\sqrt{(x-x')^TM(x-x')},\qquad M\succeq0.$$
<p>把 $M$ 寫成 $L^TL$，就等於先做線性轉換 $x\mapsto Lx$，再算普通的歐氏距離。學 $M$ 需要額外的資訊，例如哪些配對「應該相似」、哪些「不該相似」，所以它是弱監督或監督式的方法。用這種距離做分群時，評估也要避免拿同一批配對資訊去檢驗結果。</p>
''' + links([(URL["metric_learn"], "metric-learn：What is metric learning?")]))

    objective = r'''
  <h3 id="w07-kmeans-objective">K-means 的目標</h3>
  <p>令 $C_1,\dots,C_K$ 是各群觀測的編號集合。它們要滿足兩個條件：每一筆觀測至少屬於一群，而且群與群不重疊：</p>
  $$C_1\cup C_2\cup\cdots\cup C_K=\{1,\dots,n\},\qquad C_k\cap C_{k'}=\emptyset\quad(k\ne k').$$
  <p>好的分群讓<strong>群內變異</strong>盡量小。第 $k$ 群的群內變異 $W(C_k)$ 通常用平方歐氏距離定義，
  K-means 就是要解（ISLP 式 12.17）</p>
  $$\min_{C_1,\dots,C_K}\left\{\sum_{k=1}^{K}W(C_k)\right\},\qquad
    W(C_k)=\frac{1}{|C_k|}\sum_{i,i'\in C_k}\sum_{j=1}^{p}(x_{ij}-x_{i'j})^2 .$$
  <p>$W(C_k)$ 是群內所有有序點對的平方距離加總，再除以群的大小。直接找最佳分割行不通：
  每一筆資料各選一個群編號，共有 $K^n$ 種指派（含有空群的情形）；要求每群非空、又不計群的編號，
  精確的分割數是第二類 Stirling 數 $S(n,K)$，$n$ 大時約為 $K^n/K!$。ISLP 說「將近 $K^n$ 種」，
  指的就是這個隨 $n$ 指數成長的量級。幸好有一個很簡單的演算法，能找到局部最佳解。</p>

<div class="info-box">
  <span class="info-label">演算法 12.2（K-means）</span>
  <strong>步驟 1：</strong>隨機給每一筆資料一個 1 到 $K$ 的群編號，當作初始指派。<br>
  <strong>步驟 2：</strong>重複下面兩件事，直到指派不再改變：<br>
  &nbsp;&nbsp;<strong>(a)</strong> 算出每一群的<strong>形心</strong>，也就是群內每個特徵的平均。<br>
  &nbsp;&nbsp;<strong>(b)</strong> 把每一筆資料指派給<strong>最近</strong>的形心（歐氏距離）。
</div>

  <p>為什麼這兩步有效？關鍵是 ISLP 式 12.18：群內有序點對的平方距離總和除以群的大小，等於各點到群心平方距離總和的兩倍，</p>
  $$\frac{1}{|C_k|}\sum_{i,i'\in C_k}\sum_{j=1}^{p}(x_{ij}-x_{i'j})^2
    =2\sum_{i\in C_k}\sum_{j=1}^{p}(x_{ij}-\bar x_{kj})^2,\qquad
    \bar x_{kj}=\frac{1}{|C_k|}\sum_{i\in C_k}x_{ij}.$$
  <p>右邊只看每一點到自己群心的距離。步驟 2(a) 取平均，正是讓每群右邊最小的位置；
  步驟 2(b) 把點改派到更近的形心，也只會讓它那一項變小。所以目標函數每一步都<strong>不會增加</strong>，
  指派不再改變時演算法停下來。</p>
  <p>式 12.18 也看得出 $W(C_k)$ 和一般的變異數差在哪。固定一個特徵 $j$，右邊屬於 $j$ 的那一項 $\sum_{i\in C_k}(x_{ij}-\bar x_{kj})^2$ 除以 $|C_k|-1$，就是這個特徵在這一群裡的樣本變異數 $s_{kj}^2$（群裡至少要有兩點），所以
  $W(C_k)=2(|C_k|-1)\sum_{j}s_{kj}^2$。它沒有除掉群的大小，量的是整群的總分散：兩群一樣分散時，點多的那群在目標裡占的分量比較大，
  相當於每一筆觀測的分量相同。</p>
  <p>ISLP 圖 12.8 一步步畫出這個過程：一開始的形心幾乎重疊在一起，因為初始指派是隨機的；
  之後每一輪，形心逐漸分開。</p>
  <p>停下來的地方是<strong>局部</strong>最佳，不一定是全域最小，結果取決於步驟 1 的隨機指派。
  ISLP 圖 12.9 在同一份資料上跑六次，得到三種不同的結果，目標值最小的是 235.8；
  所以實務上要用多組隨機初始值各跑一次，留下目標函數最小的那一組。
  講義同一頁的右圖則畫出不同 $K$ 的目標值，並在 $K=4$ 標出肘點（elbow）：從 3 群到 4 群目標值還降很多，4 群之後曲線明顯變平。
  最佳的目標值不會隨 $K$ 上升，所以不能直接挑目標值最小的 $K$；這條曲線怎麼讀，見下面的<a href="#w07-detail-kmeans-k">K 要取多少</a>。
  講義也提醒：K-means 和高斯混合模型關係很密切（見下面的收合）。</p>
'''

    adv_detail = detail("w07-detail-kmeans-advanced", "K-means 的分割數、停止條件與證明", r'''
<h3>停止條件</h3>
<p>實作上要約定兩件事：某一群變成空的怎麼辦（例如重新初始化），以及一點到兩個形心一樣近時怎麼分（例如保留原指派）。在各群都非空、同距時保留原指派的前提下，每一個沒有停止的步驟都會嚴格降低目標；而指派方式只有有限多種，所以一定會停。若用重新初始化處理空群，這個論證要另外處理。停下來的分割是兩步交替的固定點，不保證是全域最小。固定點只代表「單獨改指派」或「單獨移群心」都無法再降低目標；同時改動指派與群心，仍可能找到更小的值。ISLP 圖 12.9 裡目標值 310.9 與 320.9 的兩次結果都停住了，但 235.8 更小。</p>
<h3>一維的小例子</h3>
<p>這裡的目標是各點到<strong>所屬</strong>群心的平方和。群心取群平均時，依式 12.18 它正好是 $\sum_k W(C_k)$ 的一半，最小化哪一個都一樣；演算法停下來時，它也就是 scikit-learn 的 inertia（各點到最近群心的平方和）。為了數字好算，從任意一組群心與指派開始：四個點 $1,3,7,9$，$K=2$，群心是 $2$ 與 $6$，而 $7$ 還掛在群心 $2$ 那一群，目標是 $1+1+25+9=36$。指派步把 $7$ 改派給比較近的 $6$，目標變成 $1+1+1+9=12$。更新步把群心移到群平均 $2$ 與 $8$，目標再降到 $1+1+1+1=4$。之後指派不再改變，演算法停下來。改用式 12.17 的 $\sum_k W(C_k)$ 計算，最後兩群 $\{1,3\}$、$\{7,9\}$ 的值是 $4+4=8$。</p>
''' + km_proof)

    k_detail = detail("w07-detail-kmeans-k", "K 要取多少：最佳目標值不會隨 K 上升，手肘法只是經驗法則", r'''
<p>令 $J_K^*$ 是 $K$ 群時目標函數的全域最小值。這裡用 scikit-learn 的 inertia，也就是各點到最近群心的平方和；它的全域最小值剛好是式 12.17 全域最小值的一半：</p>
$$J_K^*=\min_{\mu_1,\dots,\mu_K}\sum_{i=1}^{n}\min_{1\le k\le K}\|x_i-\mu_k\|^2 .$$
<p>多給一個群心，每一點到最近群心的距離只會變短或不變，所以 $J_{K+1}^*\le J_K^*$；$n$ 個相異點分成 $n$ 群時 $J_n^*=0$。因此不能直接挑目標值最小的 $K$：最大的 $K$ 一定讓最佳目標值降到最低（也可能和較小的 $K$ 並列）。</p>
<p><strong>手肘法</strong>把目標值對 $K$ 畫出來，找下降幅度 $\Delta_K=J_K-J_{K+1}$ 突然變小的地方。在那之前，多一群能把原本混在一起的子群分開，目標值大降；在那之後，只是把已經很緊密的群再切開，降得有限。這和挑主成分個數時看<a href="#pve">碎石圖的肘點</a>是同一個想法。它只是經驗法則：$J_K^*$ 一定單調不增，但 $\Delta_K$ 不一定愈來愈小，曲線可能沒有明顯的肘點，也可能有好幾個。</p>
<p>實際跑出來的曲線還可能往上翹，因為每個 $K$ 跑到的都是局部最佳。本站的模擬：五團資料、200 點，$K=2$ 跑 30 組初始值最好是 5938.2；$K=3$ 用隨機初始值只跑一次（<code>random_state=7</code>）停在 7396.4，比 $K=2$ 還大；$K=3$ 跑 30 組則降到 1836.2。所以畫這條曲線時，每個 $K$ 都要多跑幾組初始值。其他選 $K$ 的指標，例如輪廓係數，見實務問題一節的<a href="#w07-detail-cluster-metrics">分群的評估指標</a>。</p>
''' + links([("https://scikit-learn.org/stable/modules/clustering.html#k-means", "scikit-learn：K-means")]))

    gmm_detail = detail("w07-detail-mixtures", "K-means 與高斯混合模型：EM、責任值與變分貝氏", r'''
<p>高斯混合模型（Gaussian mixture model, GMM）把資料的密度寫成 $K$ 個常態分配的加權和：</p>
$$p(x)=\sum_{k=1}^{K}\pi_k\,\mathcal N(x;\mu_k,\Sigma_k),\qquad \pi_k\ge0,\ \sum_k\pi_k=1 .$$
<p>它用 EM 演算法估計參數。E 步算每一點屬於各成分的後驗機率（責任值）；M 步用責任值當權重，更新權重、平均與共變異數：</p>
$$r_{ik}=\frac{\pi_k\mathcal N(x_i;\mu_k,\Sigma_k)}{\sum_{\ell}\pi_\ell\mathcal N(x_i;\mu_\ell,\Sigma_\ell)},\quad
N_k=\sum_ir_{ik},\quad \pi_k=\frac{N_k}{n},\quad \mu_k=\frac{\sum_ir_{ik}x_i}{N_k},\quad
\Sigma_k=\frac{\sum_ir_{ik}(x_i-\mu_k)(x_i-\mu_k)^T}{N_k}.$$
<h3>與 K-means 的關係</h3>
<p>把每個成分的共變異數固定成 $\sigma^2I$、權重相等，再讓 $\sigma\to0$：每一點的責任值會全部集中到最近的平均，E 步變成「指派給最近的群心」，M 步變成「群心等於群平均」，正好就是 K-means 的兩步。所以 K-means 可以看成「硬分配」的 GMM；GMM 則給每一點一組機率，是軟分群。這也是 ISLP 建議用混合模型處理離群值的背景：混合模型可以另外放一個寬的雜訊成分，但一般的 GMM 仍會把每一點分給某些成分。</p>
<h3>實務上要注意</h3>
<p>EM 每一輪都不會降低觀測資料的對數概似，但只保證局部最佳，要比較多組初始值。共變異數不加限制時，一個成分可以縮到只剩一點，使概似無上界，所以實作會在共變異數加上小的正則化。</p>
''' + gmm_proof + r'''
<h3>變分貝氏混合</h3>
<p>scikit-learn 的 <code>BayesianGaussianMixture</code> 在權重上放 Dirichlet（或 Dirichlet process）先驗，對平均與精度矩陣放共軛先驗，再用變分推論近似後驗。給一個成分數的上限，多出來的成分權重會被壓到接近 0；壓得多快由 <code>weight_concentration_prior</code> 控制。它不是自動找到「真正」群數的保證，結果仍受上限與先驗影響。</p>
''' + links([(URL["se489459"], "Cross Validated：GMM 與 K-means 的差別"),
              (URL["cs229_7b"], "Stanford CS229：Mixtures of Gaussians 與 EM"),
              (URL["vbgmm"], "scikit-learn：Variational Bayesian Gaussian Mixture")]))

    fuzzy_detail = detail("w07-detail-fuzzy", "模糊分群：一筆資料可以同時屬於幾群", r'''
<p>K-means 的群不重疊，每一筆只屬於一群。模糊分群（fuzzy clustering）改用隸屬度 $u_{ik}\in[0,1]$、$\sum_ku_{ik}=1$。Fuzzy c-means 最小化</p>
$$\sum_{i=1}^{n}\sum_{k=1}^{K}u_{ik}^{m}\|x_i-c_k\|^2,\qquad m>1 .$$
<p>固定隸屬度時，群心是加權平均 $c_k=\sum_iu_{ik}^mx_i/\sum_iu_{ik}^m$；固定群心且距離都不為零時，</p>
$$u_{ik}=\left[\sum_{\ell=1}^{K}\left(\frac{\|x_i-c_k\|}{\|x_i-c_\ell\|}\right)^{2/(m-1)}\right]^{-1}.$$
<p>$m$ 愈接近 1，隸屬度愈接近 0 或 1，結果趨近 K-means；沒有其他資訊時常取 $m=2$。這裡的隸屬度是由距離定出的權重，不是高斯混合模型那種後驗機率。</p>
''' + links([(URL["fuzzy"], "Wikipedia：Fuzzy clustering")]))

    qa_km = qa_wrap("觀念釐清", [
        '''<details class="qa-item"><summary>Q：K-means 為什麼每次跑可能給不同答案？該怎麼辦？（多重初始化與 K-means++）</summary>
    <div class="qa-a"><p>因為演算法 12.2 的第 1 步是<strong>隨機</strong>指派。之後每一步只保證目標函數不增加，不保證走到全域最小；停在哪一個局部最佳，取決於初始指派。候選指派至多 $K^n$ 種，沒有已知的快速方法能保證找到全域最小，所以實務上接受局部最佳，再用多組初始值降低風險。</p><p>ISLP 圖 12.9 把同一份資料跑六次，得到三個不同的局部最佳：目標函數 235.8（四次）、310.9、320.9，其中 235.8 把三群分得最開。若只跑一次、剛好停在 320.9，程式不會提醒你。</p><p>標準做法是<strong>多重初始化</strong>：跑很多組初始值，回報目標函數最小的那一次。Lab 的 <code>n_init=20</code> 就是這件事；再設 <code>random_state</code> 讓結果可重現。上面元件的「換初始值」按鈕按幾次，就看得到這個現象。</p><p>另一個做法是把初始值選好一點。scikit-learn 的 <code>KMeans</code> 預設 <code>init='k-means++'</code>，所以 Lab 的 <code>n_init=20</code> 是換 20 組用 K-means++ 挑出的初始群心，留目標值最小的那次。原版 K-means++ 的第一個群心從資料點裡均勻抽一個；之後每一點被選為下一個群心的機率是 $D(x_i)^2/\\sum_jD(x_j)^2$，$D(x_i)$ 是它到目前最近群心的距離。例如四個點 $0,1,10,11$，第一個群心抽到 $0$，下一個群心落在 $1,10,11$ 的機率是 $1:100:121$。離現有群心愈遠愈容易被選，初始群心因此分散在不同的群。它用機率抽，不固定取最遠的點，比較不會每次都被同一個離群值帶走；但離群值離得遠，仍可能被抽中。scikit-learn 用的是貪婪版：每一步按這個機率抽 $2+\\lfloor\\ln K\\rfloor$ 個候選，留下讓目標值最小的那個。Arthur 與 Vassilvitskii（2007）證明，光是原版 K-means++ 的初始群心，目標值的期望就不超過全域最小值的 $8(\\ln K+2)$ 倍；之後的迭代仍然只保證局部最佳。</p><p>延伸閱讀：<a href="https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf" target="_blank" rel="noopener">Arthur &amp; Vassilvitskii（2007）：k-means++</a>。</p></div>
  </details>''', qa_pca])

    q_km = quiz("qKm", "QUIZ · K-means",
                "演算法 12.2 為什麼一定會停下來？",
                [(True, "步驟 2(a) 取平均、步驟 2(b) 改派到最近的形心，兩步都不會讓目標變大；約定同距時維持原指派，而指派方式只有有限多種",
                  "對。目標函數每一步不增加，而且（約定好同距與空群的處理後）沒停止的步驟會嚴格下降。有限多種指派不可能無限下降，所以一定會停；停下來的是局部最佳。"),
                 (False, "因為每一步都會減少群數，群數減到 K 就停了",
                  "不對。K-means 的群數從第一步起就固定是 K。逐步合併群的是下一節的階層式分群。"),
                 (False, "因為 scikit-learn 設了 max_iter 上限，跑到上限就停",
                  "max_iter 只是保險。停止的數學理由是目標函數不增加、指派方式有限；正常情況下遠在上限之前就收斂。")])

    return (opening + uses_detail + compare_detail + metric_detail + objective + adv_detail + k_detail
            + km_viz + "\n" + km_lab + "\n" + gmm_detail + fuzzy_detail + qa_km + "\n" + q_km)


# ───────────────────────────── hclust ─────────────────────────────

def _hclust(old):
    b = old["hclust"]
    d_viz = grab_viz(b, "w07dendroSvg")
    d_viz = _swap(d_viz, "把 linkage 換成 <strong>centroid</strong>，注意有些合併會出現<strong>反轉</strong>（inversion）：兩群合併的高度比它們各自的高度還低，線段變成往上長。這種樹很難解讀，所以統計上偏好 complete 與 average。",
                  "一般資料用 <strong>centroid</strong> 時，可能出現<strong>反轉</strong>（inversion）：後一次合併的高度比前一次還低，切線難以解讀。"
                  "這份模擬資料的四棵樹剛好都沒有反轉，合併高度一路往上。元件只有四種 linkage，Ward 不在其中。")
    d_lab = grab_details(b, "w07-detail-hclust-lab")
    ward_proof = grab_details(b, "w07proof-ward")
    q_hc = grab_quiz(b, "qHc")

    intro = r'''
  <p>K-means 有個明顯的麻煩：<strong>得先決定 K</strong>。階層式分群不必。
  它最後得到一棵樹狀圖（dendrogram），從 1 群到 $n$ 群的結果都在這棵樹裡。
  這裡講的是最常見的<strong>凝聚式</strong>（agglomerative，bottom-up）做法：
  每一點先自成一群，每一輪挑兩群合併，直到只剩一群；樹從葉子一路長到樹幹。
  它也可以拿來對特徵分群，當作降維的方法。</p>

<div class="info-box">
  <span class="info-label">演算法 12.3（階層式分群）</span>
  <strong>步驟 1：</strong>每一筆資料自己是一群，
  算出所有 $\binom{n}{2}$ 對的相異度。<br>
  <strong>步驟 2：</strong>從 $i = n$ 做到 2：<br>
  &nbsp;&nbsp;<strong>(a)</strong> 在目前 $i$ 群裡找<strong>最相似</strong>的一對，把它們合併。
  這一對的相異度就是樹上合併的<strong>高度</strong>。<br>
  &nbsp;&nbsp;<strong>(b)</strong> 重算剩下 $i - 1$ 群之間的相異度。
</div>

  <h3 id="w07-read-dendro">怎麼讀樹狀圖</h3>
  <p>在某個高度水平切一刀，切到幾條垂直線就得到幾群；往上切群數變少，往下切變多；合併高度逐次嚴格上升時，水平切樹可以得到 1 到 $n$ 之間任何群數。
  實務上常看著合併高度，用肉眼挑一個合理的群數。講義的例子：45 個二維觀測，用 complete linkage 與歐氏距離分群，
  切在高度 9 得到兩群，切在高度 5 得到三群（ISLP 圖 12.11）。</p>

<div class="info-box warm">
  <span class="info-label">用合併高度讀樹狀圖</span>
  兩筆資料有多相似，看的是<strong>它們所在的分支第一次合併的高度</strong>，
  水平方向的距離由排版決定。<br>
  ISLP 圖 12.12 的例子：第 9 號與第 2 號在圖上左右相鄰，
  但第 9 號跟第 2、8、5、7 號都是在同一個高度（約 1.8）才合併的，
  所以它們在這棵樹上首次共同合併的高度相同（原始的點對距離可以不同）。<br>
  原因是每一次合併都可以把左右兩支<strong>對調</strong>而不改變樹的意義，
  $n$ 個葉子有 $2^{n-1}$ 種等價的畫法。水平位置只是其中一種排法而已。
</div>

  <h3 id="w07-nested">「階層」是一個假設</h3>
  <p>切低一點得到的群，一定包在切高一點得到的某個群裡面，這就是「階層」的意思：切線高度 $h_1 &lt; h_2$ 時，
  高度 $h_1$ 的每一群 $C^{(h_1)}_i$ 都包含在高度 $h_2$ 的某一群裡，$C^{(h_1)}_i\subseteq C^{(h_2)}_j$，
  因為由下往上只有合併、沒有拆開。K-means 沒有這個保證：分別跑 $K=2$ 與 $K=3$，同一群的點可能被拆到不同群。
  但真實的群不一定有這種巢狀結構。ISLP 的例子：一群人由美國人、日本人、法國人組成，男女各半。
  最好的兩群可能按性別分，最好的三群可能按國籍分；三群並不是從兩群再切一刀得來的，
  一棵樹狀圖沒辦法同時表達這兩種分法。這時階層式分群的結果可能不如 K-means 準確。</p>

  <h3 id="w07-linkage">兩群之間的距離：五種 linkage</h3>
  <p>步驟 2 要比較的是「兩<strong>群</strong>之間」的相異度，定義方式叫做 linkage。</p>
''' + table(["Linkage", "兩群 A、B 之間的相異度", "說明"], [
        ["Complete", "A 與 B 之間所有配對距離的<strong>最大</strong>值", "樹較平衡"],
        ["Single", "所有配對距離的<strong>最小</strong>值", "容易形成一大群把單點一顆顆黏上去的鏈狀結構"],
        ["Average", "所有配對距離的<strong>平均</strong>", "樹較平衡"],
        ["Centroid", "A、B 兩個形心（長度 $p$ 的平均向量）之間的距離", "可能出現反轉：後一次合併的高度比前一次低"],
        ["Ward", "合併前後群內變異（平方和）的增加量", "以最小化變異為目標，和 K-means 的目標很像"],
    ]) + r'''
  <p>講義引用的比較（取自 scikit-learn 的示範）整理了幾條經驗法則。凝聚式分群有「富者愈富」的傾向，
  群的大小常常很不平均；在那組比較裡 single linkage 最嚴重，Ward 得到的群大小最均勻。但 Ward 只能配歐氏距離，
  要用其他相異度時，average linkage 是不錯的替代。single linkage 對雜訊不穩健，
  不過計算很有效率，對非球狀的群也可能表現得好。ISLP 補充：complete 與 average 給的樹通常比較平衡，
  統計上較常用。</p>
  <p>為什麼 single 容易把相隔很遠的點串成一群，complete 不會？在高度 $h$ 切一刀，single 得到的群是把「距離不超過 $h$ 的點對」連起來之後的連通塊：
  只要有一串點彼此相鄰，兩端相隔多遠都在同一群，這就是鏈狀效應。complete 得到的群，任兩點的距離都不超過 $h$，群的直徑被切線高度限制住。
  打個比方，single 是「朋友的朋友就算同一群」，complete 要求「群裡每個人彼此都熟」。所以 complete 限制的是群的直徑，點數多的群照樣可能出現。</p>
  <p>linkage 之前，還要先選觀測之間的相異度（歐氏距離或相關係數距離），
  這會影響所有分群方法，放在<a href="#practical">分群的實務問題</a>一節。</p>
  <p>下面的元件用同一份模擬資料比較四種 linkage。換成 single，觀察樹如何變成鏈狀：</p>
'''

    adv = detail("w07-detail-hclust-advanced", "深入階層方法：Ward 的增加量、反轉、分裂式與特徵分群", r'''
<h3>Ward 的合併成本</h3>
<p>Ward linkage 每次選擇讓群內平方和增加最少的兩群合併。合併 $A$、$B$ 增加的平方和是</p>
$$\Delta(A,B)=\frac{|A|\,|B|}{|A|+|B|}\,\|\bar x_A-\bar x_B\|^2 .$$
<p>它同時看群心距離與群的大小：兩個大群即使群心不太遠，合併成本也高，所以 Ward 傾向先併小群，群的大小也比較平均。推導用到平方和分解，只對歐氏距離成立，這就是不能隨意把相關係數距離代進 Ward 的原因。</p>
''' + ward_proof + r'''
<h3>centroid 的反轉：三點的例子</h3>
<p>三點 $A=(-1,0)$、$B=(1,0)$、$C=(0,1.8)$。$d(A,B)=2$，$d(A,C)=d(B,C)=\sqrt{1+1.8^2}\approx2.06$，所以先合併 $A$、$B$，高度 2。合併後的形心是 $(0,0)$，到 $C$ 只有 $1.8$，下一次合併的高度 $1.8$ 比上一次低，樹狀圖上的線往下長，這就是反轉。群的巢狀結構還在，壞掉的是「合併高度一路不降」，切線因此難以解讀。</p>
<p>single、complete、average 與 Ward 不會這樣。若 $A$、$B$ 是目前最近的一對，single 的新距離 $\min\{d(A,C),d(B,C)\}$、complete 的 $\max$、average 的加權平均都不小於 $d(A,B)$，Ward 也有同樣的性質，所以合併高度不會下降。centroid（以及 median linkage）的新距離可以比兩者都小。</p>
<p>同樣用一維的例子看 single 與 complete 的差別：五個點 $0,1,2,3,4$，切在高度 $1.5$。相鄰兩點都只差 1，single 把五點連成一群；complete 的群直徑不能超過 1.5，切出三群，例如 $\{0,1\}$、$\{2,3\}$、$\{4\}$。相鄰距離都一樣，先併哪一對由同距時的規則決定，但一定是兩對加一個單點。這也是同高度合併的例子：single 的樹從五群直接跳到一群，切不出中間的群數。</p>
<h3>分裂式（divisive）分群</h3>
<p>分裂式由上往下：全部資料先是一群，每一輪挑一群切成兩群。一種常見做法是：在目前直徑最大的群裡，找出和其他點平均相異度最大的點，讓它另立新群；接著把「到原群的平均距離減去到新群的平均距離」為正、而且最大的點一顆顆移過去，直到沒有點值得移動。重複這個步驟直到每點自成一群或達到指定群數。另一個看法：在最小生成樹上反覆切掉最長的邊，得到的就是 single linkage 的樹。</p>
<h3>對特徵分群：FeatureAgglomeration</h3>
<p>把資料矩陣轉置，對「欄」做凝聚式分群，就能把相似的特徵歸成一組，再用平均之類的 pooling 函數把每組合成一個新特徵。scikit-learn 的 <code>FeatureAgglomeration</code> 就是這樣做，預設用 Ward linkage；它的說明文件用手寫數字的例子，把 64 個畫素合成 32 個特徵。</p>
<h3>切樹時的一個細節</h3>
<p>若好幾次合併剛好發生在同一個高度，切線經過那裡時會一次跳過好幾個群數，有些群數切不出來。</p>
<h3>Lab 怎麼畫樹與切樹</h3>
<p>Lab 用 <code>compute_linkage</code> 把 scikit-learn 的合併結果轉成 scipy 的格式，再用 <code>dendrogram</code> 畫樹、<code>cut_tree</code> 取群標籤。<code>color_threshold</code> 只決定樹的上色門檻，改顏色不會產生新的群標籤。</p>
''' + links([(URL["ward506"], "Stats 506：Ward's method 教學"),
              (URL["divisive"], "Divisive clustering 手算例"),
              (URL["featagg"], "scikit-learn：FeatureAgglomeration")]))

    return intro + d_viz + "\n" + d_lab + "\n" + q_hc + "\n" + adv


# ───────────────────────────── density（新節） ─────────────────────────────

def _density(old):
    b = old["practical"]
    old_db_lab = grab_details(b, "w07-detail-density-lab")
    db_card = grab_block(old_db_lab, '<div class="deck-extra">')
    lap_proof = grab_details(b, "w07proof-laplacian")

    intro = r'''
  <p>K-means 與階層式分群都會把<strong>每一點</strong>分進某一群。
  DBSCAN（density-based spatial clustering of applications with noise）換了一個想法：
  群是資料<strong>密集</strong>的區域，稀疏的背景標成<strong>雜訊</strong>，不必事先決定群數，
  也不必替每一點都找一個群。</p>

<div class="info-box">
  <span class="info-label">DBSCAN 的三種點</span>
  以距離 $\varepsilon$ 定義每一點的鄰域，鄰域<strong>包含點自己</strong>：
  $$N_\varepsilon(p)=\{q:\ d(p,q)\le\varepsilon\}.$$
  <strong>核心點</strong>：鄰域裡至少有 minPts 個點，即 $|N_\varepsilon(p)|\ge\text{minPts}$。<br>
  <strong>邊界點</strong>：本身不是核心點，但落在某個核心點的鄰域裡。<br>
  <strong>雜訊點</strong>：既不是核心點，也不在任何核心點的鄰域裡。<br>
  從一個核心點出發，鄰域裡的點都可以直接到達；到達的點若也是核心點，再從它繼續往外。
  能這樣一路到達的點合成一群。邊界點會加入群，但<strong>不會</strong>再往外擴張。
</div>

  <p>流程很直接：</p>
  <ol>
    <li>挑一個還沒處理的點。若它的 $\varepsilon$ 鄰域裡至少有 minPts 個點，就把這些點都歸成一群；
    再檢查新加入的點有哪些也是核心點，從它們繼續往外擴張。</li>
    <li>擴張到沒有新點可加，就挑下一個還沒處理的點，重複同樣的事。</li>
    <li>挑到的點若鄰域不夠密，先暫時標為雜訊；之後若有核心點擴張到它，就改成邊界點。
    最後沒有被任何群收進去的點，才是雜訊點。</li>
  </ol>
  <p>邊界點有一個細節：它可能同時落在兩群核心點的鄰域裡。這時它歸給<strong>先擴張到它</strong>的那一群，
  所以結果會受處理順序影響。核心點連成的群和雜訊點的判定都不受順序影響，會變的只有這種共享的邊界點。</p>
  <p>下面的元件刻意放了這樣一個點：原點只和左右兩個橋點相鄰。預設 $\varepsilon=1$、minPts = 4 時，
  原點的圓裡只有 3 個點（含自己），不是核心點，卻同時落在左右兩個核心點的圓裡。
  把 minPts 降到 3，原點變成核心點，左右兩群就接成一群。</p>
'''

    db_viz = viz(
        svg("w07dbSvg", 420),
        [rows_card("這組參數的結果",
                   [("ε", "1.00", "w07dbEpsR"), ("minPts（含自身）", "4", "w07dbMinR"),
                    ("群數", "—", "w07dbK"), ("核心點", "—", "w07dbCore"),
                    ("邊界點", "—", "w07dbBorder"), ("雜訊點", "—", "w07dbNoise"),
                    ("可歸兩群的邊界點", "—", "w07dbShared"), ("走訪順序", "由小到大", "w07dbOrder")]),
         rows_card("點選的那一點",
                   [("編號", "—", "w07dbPickN"), ("圓內點數（含自身）", "—", "w07dbPickC"),
                    ("類型", "—", "w07dbPickT")]),
         '''    <div class="info-card">
      <div class="ic-title">怎麼看</div>
      實心是<strong>核心點</strong>，空心是<strong>邊界點</strong>，灰色 × 是<strong>雜訊點</strong>，顏色代表群。
      有雙色外框的是兩群都能到達的邊界點。點一下任何一點，會畫出它的 ε 圓（與座標等比例）。<br>
      按「反轉走訪順序」：核心點組成的群不變，只有共享的邊界點換群。
    </div>'''],
        "w07dbStatus", "拖動 ε 與 minPts，觀察核心點、邊界點與雜訊點怎麼變；點一下任何一點看它的 ε 圓。",
        slider("w07dbEps", "ε", 0.2, 1.6, 0.05, 1, "1.00", "w07dbSetEps(this.value)", "200px")
        + slider("w07dbMin", "minPts", 2, 10, 1, 4, "4", "w07dbSetMin(this.value)", "170px")
        + btn("toggle", "⇄ 反轉走訪順序", "w07dbToggleRev()")
        + btn("toggle", "核心點連線", "w07dbToggleLinks()")
        + btn("reset", "重置", "w07dbReset()"),
        provenance=("illustrative", "本站構造的 37 點資料：兩個密盤、兩個橋點、原點、一個稀疏群、兩個孤點。"))

    pros = r'''
  <h3 id="w07-dbscan-pros">DBSCAN 的長處與短處</h3>
  <p>講義用<a href="#kmeans">好的探索式分群演算法</a>那四個條件來看 DBSCAN：</p>
''' + table(["條件", "DBSCAN"], [
        ["寧可不給答案，也不要給錯", "群不必是球狀，雜訊也不會被硬塞進群裡。但密度差很多的群，可能沒有一組參數能同時處理好"],
        ["參數直覺", "$\\varepsilon$ 是距離值，實務上既不直覺，也不容易選對"],
        ["群要穩定", "同一組參數多跑幾次，結果相同（共享邊界點除外）；參數重新調過的話，對子樣本也大致穩定。但 $\\varepsilon$ 與 minPts 一變，結果可能變很多"],
        ["效能", "很有效率，能處理的資料量比大多數分群方法大"],
    ]) + r'''
  <p>在上面的元件把 minPts 固定在 4，比較三個 ε：0.55 時兩個密盤已經成群，上方稀疏的那群卻全是雜訊；
  0.65 時三群並存，一直到 1.45 都還是三群；到 1.50，橋點把三群接成一群（左上的孤點仍是雜訊）。
  這份資料剛好有一段 ε 能同時處理密集與稀疏的群。Lab 在雙密度資料上換了四組 <code>eps</code> 與 <code>min_samples</code>，重跑它的程式可以看到：
  <code>eps=2</code> 時兩團分得開，但 <code>min_samples</code> 從 50 加到 100，稀疏那團被標成雜訊的點從 20 個變成 107 個；
  <code>eps=3</code> 時兩團併成一群。換一組參數，答案就大不相同，這正是 HDBSCAN 要解決的問題。</p>

  <h3 id="w07-hdbscan">HDBSCAN：讓密度不同的群並存</h3>
  <p>HDBSCAN（hierarchical DBSCAN）的目標就是處理密度不同的群。它把 DBSCAN 改成階層式：
  想像 $\varepsilon$ 從大到小掃過去，群會分裂，點會一顆顆脫落，整個過程形成一棵密度的階層樹；
  最後從樹上挑出存在得最久、最穩定的那些群，沒被選進去的點就是雜訊。</p>
  <p>它不需要 $\varepsilon$，改用 <code>min_cluster_size</code>：分裂出來的一支小於這個大小時，
  當作「點從群裡脫落」，而不是長出新群。這個參數比 $\varepsilon$ 好選得多，很適合探索式分析。
  Lab 在同一份兩團資料上換四個 <code>min_cluster_size</code>，兩團一直都在，變的是外圍有多少點被當成雜訊（原因見下面的<a href="#w07-detail-density-lab">原 Lab</a>收合）。</p>
'''

    q_db = quiz("qDb", "QUIZ · DBSCAN 的三種點",
                "minPts = 4（含自身）。A 的 ε 圓裡有 5 點；B 的圓裡只有 2 點，但 B 落在 A 的圓裡；C 的圓裡只有它自己。三點分別是什麼？",
                [(True, "A 是核心點、B 是邊界點、C 是雜訊點",
                  "對。A 的鄰域有 5 ≥ 4 點，是核心點；B 自己不夠密，但在核心點 A 的鄰域裡，所以是邊界點，會加入 A 的群但不再往外擴張；C 兩者都不是。"),
                 (False, "A、B 都是核心點，C 是雜訊點",
                  "B 的鄰域只有 2 點，少於 minPts，不是核心點。落在核心點旁邊只會讓它成為邊界點。"),
                 (False, "A 是核心點，B、C 都是雜訊點",
                  "B 落在核心點 A 的鄰域裡，所以會被 A 的群收進去，是邊界點而不是雜訊。")])

    hdb_detail = detail("w07-detail-density", "HDBSCAN 的密度階層：核心距離、相互可達距離與穩定度", r'''
<p>HDBSCAN 的流程可以分成五步。</p>
<ol>
<li><strong>核心距離</strong>：對每一點 $x$，取它到第 $k$ 個近鄰的距離 $d_{\rm core}(x)$（$k$ 由 <code>min_samples</code> 決定，scikit-learn 預設與 <code>min_cluster_size</code> 相同）。密集區域的核心距離小，稀疏區域的大。<code>min_samples</code> 愈大，判定入群愈保守，通常更多點被標成雜訊。</li>
<li><strong>相互可達距離</strong>：把兩點的距離改成
$$d_{\rm mr}(a,b)=\max\{d_{\rm core}(a),\,d_{\rm core}(b),\,d(a,b)\}.$$
稀疏區域的點即使偶然靠得很近，也會被較大的核心距離隔開，不容易用一條橋把兩群接起來。</li>
<li><strong>最小生成樹</strong>：以 $d_{\rm mr}$ 為邊長建最小生成樹，再由長到短把邊切掉，得到一棵 single-linkage 式的階層。</li>
<li><strong>壓縮樹</strong>（condensed tree）：沿著這棵樹，用密度 $\lambda=1/d_{\rm mr}$ 當縱軸；分裂出來的一支小於 <code>min_cluster_size</code> 時，視為點脫落，不算新群。</li>
<li><strong>依穩定度選群</strong>：一個群的穩定度大約是「群裡每一點從群誕生到它脫落之間的 $\lambda$ 長度」的總和。從葉子往上比較：子群穩定度的和比父群大就留子群，否則留父群。最後選出的群互不重疊，其他點是雜訊。</li>
</ol>
<p>和 DBSCAN 的關係：固定一個 $\varepsilon$ 在這棵階層上水平切一刀，得到的是 DBSCAN* 的群，也就是只由核心點組成、非核心點一律當雜訊的版本；一般的 DBSCAN 還會把邊界點接到相鄰的核心群上。HDBSCAN 則在不同高度挑不同的群，所以密度不同的群可以並存。</p>
<h3>OPTICS</h3>
<p>OPTICS 也想擺脫單一的 $\varepsilon$。它依「可達距離」排出一個走訪順序，畫成可達距離圖；圖上的谷地就是密集的群，從不同深度切下去可以得到不同密度的群。</p>
<h3>參數要怎麼選</h3>
<p>DBSCAN 常見的經驗法則：minPts 至少取資料維度加 1，常用的是維度的兩倍；$\varepsilon$ 可以先畫出每點到第 minPts 個近鄰的距離並排序，取曲線轉彎處。minPts 取 2 時，DBSCAN 和 single linkage 樹在高度 $\varepsilon$ 切下去的結果，大小至少 2 的群完全相同；差別只在孤立點：DBSCAN 把它標成雜訊，切樹則把它當成單點群。</p>
''' + links([(URL["wiki_dbscan"], "Wikipedia：DBSCAN"),
              (URL["nh_dbscan"], "Naftali Harris：DBSCAN 互動視覺化")]))

    db_lab = detail("w07-detail-density-lab", "原 Lab：DBSCAN 與 HDBSCAN", r'''
<h3>三個中心的模擬資料</h3>
<p>Lab 先產生三個中心的資料並標準化，再以 <code>eps=0.3, min_samples=10</code> 執行 DBSCAN。<code>labels_</code> 是每筆資料的群編號，<code>-1</code> 代表雜訊，所以算群數時要排除這個標籤。<code>core_sample_indices_</code> 指向核心點，「不是核心點」的還要再分成邊界點與雜訊。這份模擬資料保留了已知的 <code>labels_true</code>，Lab 因此能算 ARI 等外部指標；真實的未標記資料沒有這個答案，指標的意義見<a href="#w07-detail-cluster-metrics">分群的評估指標</a>。</p>
''' + db_card + r'''
<h3>密度不同的兩團資料</h3>
<p>Lab 接著產生兩團資料，一團標準差 2.0、另一團 0.5，密度差很多。先用四組 <code>eps</code>／<code>min_samples</code> 跑 DBSCAN，再用四個 <code>min_cluster_size</code> 跑 HDBSCAN，各畫成四張並排的圖。讀圖時同時看哪些點被留在群裡、哪些被標成雜訊（黑色），不要只比群數。</p>
<p>用 scikit-learn 重跑這份資料：DBSCAN 的四組參數依序得到兩群（雜訊 20 點）、兩群（雜訊 107 點）、一群（雜訊 0 點）、一群（雜訊 4 點），雜訊全在稀疏那團。HDBSCAN 的 <code>min_cluster_size</code> 取 5、10、30、50，四次都是兩群，雜訊依序是 28、48、78、96 點，也全在稀疏那團。Lab 的程式用的是另一個套件 <code>hdbscan</code>，它算 <code>min_samples</code> 時不含點自己，scikit-learn 含，所以照 Lab 跑出來的雜訊點數會略有不同，趨勢相同。</p>
<p>為什麼 <code>min_cluster_size</code> 愈大、雜訊愈多？<code>min_samples</code> 沒指定時等於 <code>min_cluster_size</code>（兩個套件都是這樣），所以加大它，也同時加大估密度用的近鄰數 $k$。稀疏那團的第 $k$ 近鄰距離長得比密集那團快，外圍的點就先脫落成雜訊。固定 <code>min_samples=5</code>、只改 <code>min_cluster_size</code>，這份資料的雜訊一直是 28 點。講義 p.85 的四張圖用 5、10、30、100（Lab 第四組是 50），也是同一個現象；scikit-learn 在 100 時雜訊是 137 點。圖上密集的那團幾乎不變，稀疏的那團隨參數變大而縮小；兩團顏色互換只是群編號不同。</p>
''' + lab("產生兩團密度不同的資料", 143)
        + lab("四組 DBSCAN 參數", 145)
        + lab("逐一跑 DBSCAN（只列迴圈開頭）", 146, end="  y_pred")
        + lab("四個 min_cluster_size", 148)
        + lab("逐一跑 HDBSCAN（只列迴圈開頭）", 149, end="  y_pred"))

    spectral = detail("w07-detail-spectral", "譜分群：從相似度圖到連通分量", r'''
<p>譜分群（spectral clustering）先建一張相似度圖：用 $k$ 近鄰或高斯相似度定出非負、對稱的權重 $W$，令 $D_{ii}=\sum_jW_{ij}$，未正規化的圖 Laplacian 是 $L=D-W$。取 $L$ 最小的 $K$ 個特徵值對應的特徵向量排成新座標，再在新座標上跑 K-means。</p>
<p>它和 DBSCAN 的關係在一個特例下最清楚。若圖只看「距離是否 $\le\varepsilon$」的 0／1 鄰接，而且只連核心點，那麼 DBSCAN 的核心群正好是這張圖的連通分量。圖有幾個連通分量，$L$ 的特徵值 0 就有幾重，對應的特徵空間由各分量的指示向量張成；譜分群在理想情況下找的也是這些分量。所以 DBSCAN 可以看成這種特例下、不必算特徵向量的高效率做法。一般的譜分群用加權圖與特徵向量嵌入，和 DBSCAN 是不同的演算法；鄰接圖怎麼建、核的尺度與群數，都會改變答案。</p>
''' + lap_proof + links([(URL["wiki_spectral"], "Wikipedia：Spectral clustering"),
                          (URL["smallvis_spec"], "smallvis：譜方法")]))

    meanshift = detail("w07-detail-meanshift", "Mean shift：往密度的高峰爬", r'''
<p>講義附錄介紹 mean shift。它也不必先指定群數，而且和 K-means 一樣以中心為基礎，但找出的是密度的高峰，不是一個強制的分割。想法是：資料來自某個機率密度，群心應該放在密度的局部最大值。它用核密度估計近似這個密度，最重要的參數是核的頻寬（bandwidth）。</p>
<p>做法是在某一點放一個半徑為 $r$ 的視窗，把視窗中心移到視窗內點的平均，再看一次、再移，直到幾乎不再移動。寫成一般的核函數，候選中心 $c$ 每一輪更新為</p>
$$c^{(t+1)}=\frac{\sum_i g\!\left(\|x_i-c^{(t)}\|^2/h^2\right)x_i}{\sum_i g\!\left(\|x_i-c^{(t)}\|^2/h^2\right)},$$
<p>其中 $h$ 是頻寬，$g\ge0$ 是權重函數；取視窗內權重為 1、視窗外為 0，就是「移到視窗內的平均」。中心一路往密度高的地方移動。從很多起點同時做，收斂到同一個峰的起點歸成一群。</p>
<p>頻寬小會看到很多小峰，連雜訊也可能自成一群；頻寬大會把不同的峰抹平合併。講義的例子用顏色與位置當特徵做影像分割，群的意義由選用的特徵決定。</p>
''')

    return (intro + db_viz + "\n" + pros + q_db + "\n" + hdb_detail + db_lab + spectral + meanshift)


# ───────────────────────────── practical ─────────────────────────────

def _practical(old):
    b = old["practical"]
    p_viz = grab_viz(b, "w07practSvg")
    p_viz = _swap(p_viz, "所以這一個點會硬生生把一整群拉過去，剩下八位全部被擠進另一群。<br>課本的建議是改用混合模型（mixture model，K-means 的「軟」版本），或者先把明顯的離群值挑出來單獨處理。",
                  "用原始次數時，這一點自己成一群，其他八位合成另一群；換成標準化或花費金額，這組資料變成四對五，"
                  "離群值被併進沒買電腦的那一群，把它的群心拉偏。<br>講義建議改用混合模型或 DBSCAN：DBSCAN 可以把這種點標成雜訊；混合模型則需要另外設計雜訊成分。")
    p_viz = _swap(p_viz, "電腦終於有影響力——分群變成「有買電腦」與「沒買電腦」。",
                  "電腦終於有影響力，這組資料的分群變成「有買電腦」與「沒買電腦」。")
    p_viz = _swap(p_viz, "分群其實由誰決定", "分群由誰決定")
    qa_valid = grab_qa(b, "Q：分群結果「對不對」要怎麼判斷？")
    qa_valid = _swap(qa_valid, "<strong>（1）穩定性</strong>——換設定", "<strong>（1）穩定性</strong>：換設定")
    qa_valid = _swap(qa_valid, "<strong>（2）可解釋性</strong>。每一群", "<strong>（2）可解釋性</strong>：每一群")
    qa_valid = _swap(qa_valid, "<strong>（3）外部驗證</strong>——在獨立", "<strong>（3）外部驗證</strong>：在獨立")
    q_prac = grab_quiz(b, "qPrac")
    q_prac = _swap(q_prac, "ISLP §12.4.3 明確提到這一點，並建議混合模型（K-means 的軟版本）。DBSCAN／HDBSCAN 也是一條路。它們把密度不足的點標成雜訊，不強迫入群。",
                   "ISLP §12.4.3 明確提到這一點。DBSCAN 可以把離群值標成雜訊；混合模型則可另外設計雜訊成分來容納它們。")
    q_prac = _swap(q_prac, "；該先辨識並單獨處理，或改用允許「不屬於任何群」的方法",
                   "；可改用能把點標成雜訊的 DBSCAN，或在混合模型中加入雜訊成分")
    nci = grab_details(b, "w07-detail-nci60-lab")

    intro = r'''
  <p>實際分群時，有幾個小決定會實質改變結果。ISLP §12.4.3 把它們列成一張清單：</p>
  <ul>
    <li>要不要先<strong>標準化</strong>？用什麼<strong>相異度</strong>？</li>
    <li>階層式分群：用什麼 <strong>linkage</strong>？樹要<strong>切在哪</strong>？</li>
    <li>K-means：<strong>K 取多少</strong>？</li>
    <li>資料裡的<strong>離群值</strong>怎麼辦？</li>
  </ul>
  <p>選群數沒有公認的方法，ESL 第 14 章有更多討論。下面依序看這幾件事。</p>

  <h3 id="w07-dissimilarity">相異度：歐氏距離還是相關係數？</h3>
  <p>前面一直用歐氏距離。另一種選擇是<strong>相關係數距離</strong> $1-r_{ii'}$：
  兩筆觀測的特徵高度相關，就算相似。它看的是輪廓的<strong>形狀</strong>，不看大小。</p>
  <p>講義的例子：一家網路商店想依購買紀錄替顧客分群。資料矩陣的列是顧客、欄是商品，
  每一格是這位顧客買這件商品的次數。用歐氏距離，買得很少的顧客會被分在一起，
  因為他們的數字都接近 0，這通常不是我們要的；用相關係數距離，<strong>偏好相似</strong>的顧客會被分在一起，
  不論買多買少（ISLP 圖 12.15）。哪一種對，取決於分析想回答的問題。</p>

  <h3 id="w07-cluster-scaling">尺度：要不要先標準化？</h3>
  <p>距離會受變數的尺度影響。ISLP 圖 12.16 用襪子與電腦的購買紀錄說明：
  用購買次數、標準化後的次數、或花費金額，分群結果可能完全不同。
  下面的元件沿用這個情境，八位顧客的數字是本站自訂的示意值。</p>
'''

    after_viz = r'''
  <p>三種尺度哪一個對？要看分群想回答什麼問題，ISLP 的說法是要不要先標準化取決於應用。想依花費區分高、低消費的顧客，金額就是對的尺度；
  希望兩種商品都影響分群，就先標準化。把一個變數乘上 $a$，等於在平方距離裡給它權重 $a^2$，所以選尺度就是在選各變數的權重。
  不知道哪個變數比較重要時，標準化是常見的預設；但變異數相同不代表一樣重要，原本變異很小的雜訊變數也會跟著被放大。</p>

  <h3 id="w07-cluster-validate">找到的群是真的嗎？</h3>
  <p>K-means 與階層式分群一定會把資料分成群，即使資料只是雜訊。我們想知道的是：
  這些群代表資料裡真實的子群，還是只是把雜訊切開？這很難回答。文獻有幾種替一個群算 $p$ 值的方法，
  檢查證據是否強過偶然，但還沒有公認最好的做法（細節見 ESL）。能做的是幾件比較樸素的事：</p>
''' + table(["做法", "怎麼做", "在檢查什麼"], [
        ["換設定重跑", "換 linkage、換距離、換 K、標準化與否", "哪些結構每次都出現；那些比較可信"],
        ["抽子樣本重跑", "隨機拿掉一部分觀測再分群一次", "分群對擾動穩不穩；通常不太穩"],
        ["對照外部標籤", "有領域標籤時，用交叉表或 ARI 比對", "分群有沒有抓到已知的結構；只作事後檢查，不拿來調參數"],
        ["看得出解釋嗎", "每一群的變數平均長什麼樣，能不能講成一句話", "群有沒有實質意義，還是只切開了一片連續的雲"],
    ]) + r'''

  <h3 id="w07-outliers">離群值與穩定性</h3>
  <p>K-means 與階層式分群都會把每一筆觀測分進某一群，這不一定恰當。若有一小部分觀測彼此不像、
  也不像其他人，強迫它們入群會把找到的群扭曲。DBSCAN 可以把這種點標成雜訊；混合模型（見 K-means 一節的<a href="#w07-detail-mixtures">高斯混合模型收合</a>）則可以另外設計一個雜訊成分來容納它們，一般的高斯混合模型仍會把每一點分給某些成分。</p>
  <p>分群對資料的擾動通常也不穩健。分完 $n$ 筆之後，隨機拿掉一部分觀測再分一次，
  我們希望兩次的群很像，但常常不是如此。</p>

  <h3 id="w07-cluster-advice">怎麼用、怎麼報告</h3>
  <p>分群用得恰當，是有用、也站得住腳的統計工具。但標準化方式、linkage 這些小決定都可能大幅影響結果，
  所以建議用不同的設定多做幾次，看哪些模式一再出現。報告分群結果時也要謹慎：它不是資料的絕對真相，
  而是發展科學假設、做進一步研究的起點，最好再用一份獨立的資料檢驗。</p>

  <h3 id="w07-categorical">類別資料怎麼分群</h3>
  <p>K-means 需要能算群平均的數值資料；HDBSCAN 只需要點與點之間的相異度，可以直接吃一個適當定義的相異度矩陣，
  但最常見的用法仍是數值特徵配歐氏距離。資料裡有類別變數時，講義列了四種做法：</p>
  <ol>
    <li>只用連續特徵做 K-means 或 HDBSCAN。</li>
    <li>先把類別資料編碼成數值，再做 K-means 或 HDBSCAN。</li>
    <li>用 k-prototypes 直接對混合型資料分群。</li>
    <li>先用混合資料的因素分析（factor analysis of mixed data, FAMD）把資料轉成一組連續特徵，再分群。</li>
  </ol>

  <h3 id="w07-unsup-conclusion">本章結語</h3>
  <p>非監督式學習幫我們理解一組未標記資料的變異與分群結構，也可以當作監督式學習的前處理。
  它比監督式學習難：沒有像反應變數那樣的標準答案，也沒有像測試集正確率那樣的單一目標。
  這是很活躍的研究領域，ESL 第 14 章有更多方法。講義列出的延伸方向包括流形學習、自監督學習、深度學習、
  圖模型與貝氏資料分析。</p>
'''

    metrics_detail = detail("w07-detail-cluster-metrics", "分群的評估指標：哪些需要真實標籤", r'''
<p>scikit-learn 把分群指標分成兩類。需要真實標籤的<strong>外部指標</strong>：Rand index 與校正機率後的 ARI、互資訊類的 MI／NMI／AMI（只有 AMI 校正了機率）、homogeneity、completeness、V-measure、Fowlkes–Mallows。它們比較的是「哪些觀測被放在同一群」，不要求群編號相同。</p>
<p>不需要標籤的<strong>內部指標</strong>：輪廓係數、Calinski–Harabasz、Davies–Bouldin。以輪廓係數為例，$a_i$ 是點 $i$ 到同群其他點的平均距離，$b_i$ 是到最近的其他群的平均距離，</p>
$$s_i=\frac{b_i-a_i}{\max(a_i,b_i)}\in[-1,1].$$
<p>這三個內部指標都偏好緊密、凸形的群，用來評 DBSCAN 這類密度群時會吃虧；有雜訊點時，還要說明雜訊是否算成一群。內部指標量的是在所選距離下群有多緊密，不是群存在的 $p$ 值。距離的種類可以參考 scikit-learn 的 pairwise metrics 說明。</p>
''' + links([(URL["sk_metrics"], "scikit-learn：Pairwise metrics, affinities and kernels")]))

    corr_detail = detail("w07-detail-corr-distance", "原 Lab：相關係數距離與 fastcluster", r'''
<p>Lab 在階層式分群的最後示範相關係數距離：先算 $n\times n$ 的相關係數矩陣，再用 1 減去它當相異度矩陣（<code>metric='precomputed'</code>）。相關係數是在每筆觀測的各個特徵之間計算，所以至少要有 3 個特徵才有意義；只有兩個特徵時，只要兩筆觀測各自的兩個特徵值不相等，相關係數絕對值都是 1；兩個值相等時標準差為 0，相關係數沒有定義。Lab 也示範了 <code>fastcluster</code>，用法和 scipy 相同、速度較快。</p>
''')

    pvalue_detail = detail("w07-detail-cluster-pvalue", "替分群算 p 值：一個 Monte Carlo 例子", r'''
<p>講義連到的問答討論二元資料的分群是否顯著。被採納的回答用 Monte Carlo 檢定：先對原資料分群，記下群內誤差；再用 swap randomization 產生許多「每列、每欄的 1 的個數都和原資料相同」的隨機資料，同樣分群並記下群內誤差。若原資料的群內誤差比幾乎所有隨機資料都小，就有證據說群結構不是偶然。另一個回答建議用 bootstrap 重抽樣看每一群多常重新出現（例如 R 的 <code>fpc::clusterboot</code>）。兩種做法回答的問題不同。Monte Carlo 檢定要先選定虛無模型（這裡是保留每列、每欄 1 的個數的隨機資料），檢驗的是整份分群是否比隨機資料緊密；虛無模型選得不同，結論也可能不同。clusterboot 重抽觀測，比較每一群在重抽後的成員重疊度，量的是穩定度，不直接給出 p 值。這正是講義說「沒有共識」的原因。</p>
''' + links([(URL["se723"], "Cross Validated：二元資料的分群顯著性")]))

    mixed_detail = detail("w07-detail-mixed-clustering", "混合型資料：類別編碼、k-prototypes 與 FAMD", r'''
<h3>類別編碼會改變「相似」的意思</h3>
<p>把名目類別寫成 0、1、2，會憑空加入大小順序與距離。One-hot 編碼消除了順序，卻增加欄位數，也改變各變數的權重：類別多的變數、稀有類別或大量二元欄可能主導距離。只用連續特徵可以避開錯誤的類別距離，但也可能丟掉重要的類別資訊。</p>
<h3>k-prototypes</h3>
<p>k-prototypes 把數值部分的平方距離和類別部分的不相符次數加起來：</p>
$$\sum_i\Big[\sum_{j\in\mathcal N}(x_{ij}-\mu_{c_i j})^2+\gamma\sum_{j\in\mathcal C}I(x_{ij}\ne m_{c_i j})\Big].$$
<p>固定分群時，數值中心更新為平均、類別中心更新為眾數；固定中心時，每一點改派到成本最小的群。$\gamma$ 決定類別不一致和數值距離的相對分量；<code>kmodes</code> 套件預設取數值欄標準差平均的一半，所以數值欄有沒有先標準化會影響結果。純類別資料的版本叫 k-modes。</p>
<h3>FAMD</h3>
<p>混合資料的因素分析把連續欄標準化，類別欄展開成指示變數並依類別頻率加權，再像 PCA 一樣求低維座標。得到的列座標是連續的，可以直接拿去分群。</p>
<p>講義連到的比較研究在模擬資料上比了多種 R 套件，以 ARI 評估時，k-prototypes、KAMILA、潛在類別模型表現較好，Gower 距離配 PAM 或階層式分群較差；結論依賴他們的模擬設定。</p>
''' + links([(URL["kmodes"], "kmodes：k-modes 與 k-prototypes 套件"),
              ("https://maxhalford.github.io/prince/famd/", "Prince：FAMD 文件"),
              (URL["nature_mixed"], "Scientific Reports：混合型資料分群方法比較")]))

    ssl_detail = detail("w07-detail-ssl", "延伸方向：自監督學習與實務課題", r'''
<p>講義附錄把自監督學習（self-supervised learning）列為下一步。李宏毅的 BERT 投影片這樣定義：把一筆資料 $x$ 拆成兩部分 $x'$、$x''$，用 $x'$ 去預測 $x''$。例如遮住一句話裡的幾個字，讓模型從上下文猜回來；目標來自資料本身，不需要人工另外標註。投影片也引用 LeCun 的話：「unsupervised」這個詞容易混淆，所以改叫 self-supervised。它通常先在大量未標記資料上預訓練，再用少量標記資料調整到下游任務；學到的表示好不好，仍要在下游任務上驗證。</p>
<p>講義結語也列了實務課題：資料清理與特徵工程、資料庫與 SQL、模型部署、預訓練與遷移學習、高效能與分散式計算，連到老師另一門課的教材清單。</p>
''' + links([(URL["bert"], "李宏毅：Self-supervised Learning（BERT 投影片）"),
              (URL["math608"], "NSYSU MATH608 教材清單")]))

    return (intro + p_viz + "\n" + after_viz + qa_wrap("觀念釐清", [qa_valid]) + "\n" + q_prac + "\n"
            + corr_detail + metrics_detail + pvalue_detail + mixed_detail + nci + ssl_detail)


# ───────────────────────────── reference ─────────────────────────────

def _reference(old):
    r = old["reference"]
    r = _swap(r, "<thead><tr><th></th><th>PCA</th><th>K-means</th><th>階層式分群</th></tr></thead>",
              "<thead><tr><th></th><th>PCA</th><th>t-SNE</th><th>K-means</th><th>階層式分群</th><th>DBSCAN</th></tr></thead>")
    rows = [
        ("<tr><td>產出</td><td>連續的低維座標（得分）</td><td>K 個離散群標籤</td><td>一棵樹（1 到 n 群都在裡面）</td></tr>",
         "<td>二維或三維座標，只供視覺化</td>", "<td>群標籤＋雜訊點</td>"),
        ("<tr><td>要先決定</td><td>M（留幾個主成分）</td><td>K</td><td>相異度、linkage、切在哪</td></tr>",
         "<td>perplexity、learning rate 等</td>", "<td>ε、minPts</td>"),
        ("<tr><td>有隨機性嗎</td><td>精確分解無隨機性；近似求解器可能有</td><td><strong>有</strong>（初始指派）</td><td>沒有</td></tr>",
         "<td><strong>常用隨機初始化</strong>；固定初值與參數後，更新是確定的</td>", "<td>沒有；共享邊界點依處理順序</td>"),
        ("<tr><td>結果唯一嗎</td><td>相異特徵值的方向僅差符號；重根可旋轉</td><td>局部極小，換初值會變</td><td>無距離 ties 且規則固定時確定；左右翻轉只改畫法</td></tr>",
         "<td>不唯一；換種子或參數圖就會變</td>", "<td>核心群與雜訊確定；共享邊界點不唯一</td>"),
        ("<tr><td>要標準化嗎</td><td>依單位與變異差異的意義決定</td><td>依距離的各欄權重決定</td><td>依相異度與各欄尺度決定</td></tr>",
         "<td>各特徵要同尺度；鄰居由距離決定</td>", "<td>依距離決定；ε 跟著尺度走</td>"),
        ("<tr><td>對離群值</td><td>會被拉走（變異最大化）</td><td>強迫入群，會扭曲</td><td>常自己掛高處，吃掉群額度</td></tr>",
         "<td>對稱化的 $p_{ij}$ 讓孤立點仍有鄰居權重</td>", "<td>標成雜訊，不入群</td>"),
        ("<tr><td>常見用途</td><td>視覺化、去雜訊、補值、當特徵</td><td>市場區隔、量化子群</td><td>探索階層結構、基因體學</td></tr>",
         "<td>視覺化、探索局部結構；一般不拿來分群</td>", "<td>任意形狀的群、探索式分析</td>"),
    ]
    for row, tsne, dbscan in rows:
        k = row.index("</td>", row.index("</td>") + 5) + 5          # 第二格（PCA）之後
        r = _swap(r, row, row[:k] + tsne + row[k:-5] + dbscan + "</tr>")
    r = _swap(r, "<h3>四種 linkage</h3>", "<h3>五種 linkage</h3>")
    r = _swap(r, "<tr><td>Centroid</td><td>兩群<strong>形心</strong>的距離</td><td>不定</td><td><strong>會</strong></td><td>基因體學常用，讀圖要小心</td></tr>",
              "<tr><td>Centroid</td><td>兩群<strong>形心</strong>的距離</td><td>不定</td><td><strong>會</strong></td><td>基因體學常用，讀圖要小心</td></tr>"
              "<tr><td>Ward</td><td>合併後群內平方和的<strong>增加量</strong></td><td>講義比較圖中群大小最均勻</td><td>不會</td><td>只能配歐氏距離</td></tr>")
    r = _swap(r, "<td>式 12.18，演算法 12.2 的根據</td></tr>",
              "<td>式 12.18，演算法 12.2 的根據</td></tr>"
              "<tr><td>Ward 合併成本</td><td>$\\Delta(A,B)=\\frac{|A||B|}{|A|+|B|}\\|\\bar x_A-\\bar x_B\\|^2$</td><td>群內平方和的增加量</td></tr>"
              "<tr><td>SNE 的鄰居機率</td><td>$p_{j\\mid i}=\\dfrac{\\exp(-\\|x_i-x_j\\|^2/2\\sigma_i^2)}{\\sum_{k\\ne i}\\exp(-\\|x_i-x_k\\|^2/2\\sigma_i^2)}$</td><td>$\\sigma_i$ 由 perplexity 決定</td></tr>"
              "<tr><td>t-SNE 的機率</td><td>$p_{ij}=\\dfrac{p_{j\\mid i}+p_{i\\mid j}}{2n}$，$q_{ij}=\\dfrac{(1+\\|y_i-y_j\\|^2)^{-1}}{\\sum_{k\\ne l}(1+\\|y_k-y_l\\|^2)^{-1}}$</td><td>低維用重尾的 t 核</td></tr>"
              "<tr><td>t-SNE 梯度</td><td>$\\dfrac{\\partial C}{\\partial y_i}=4\\sum_{j\\ne i}(p_{ij}-q_{ij})\\dfrac{y_i-y_j}{1+\\|y_i-y_j\\|^2}$</td><td>沿負梯度：$p_{ij}&gt;q_{ij}$ 拉近，反之推開</td></tr>"
              "<tr><td>DBSCAN 核心點</td><td>$|\\{q: d(p,q)\\le\\varepsilon\\}|\\ge\\text{minPts}$</td><td>鄰域含點自己</td></tr>")
    return r


TERMS = [("常態分配", "常態分佈"), ("分布", "分佈"), ("偏誤", "偏差"), ("畫素", "像素"), ("離群點", "離群值")]


def _terms(html):
    for a, b in TERMS:
        html = html.replace(a, b)
    return html


def build(old):
    out = {"kmeans": _kmeans(old), "hclust": _hclust(old), "density": _density(old),
           "practical": _practical(old), "reference": _reference(old)}
    return {k: _terms(v) for k, v in out.items()}


# ───────────────────────────── JS：w07db（DBSCAN） ─────────────────────────────

JS = r"""
/* ---------- density：DBSCAN 的核心點、邊界點、雜訊點（講義 p.81–83，FRAMES_w07db） ---------- */
let w07dbEps = 1.0, w07dbMin = 4, w07dbRev = false, w07dbLinks = false, w07dbSel = 26;
let w07dbSvc = null, w07dbRes = null;
/* 每一點在構造時屬於哪一塊（只用來決定群的顏色，讓拖滑桿時顏色不亂跳）：
   0–11 左密盤、12–23 右密盤、24 左橋點、25 右橋點、26 原點、27–34 稀疏群、35–36 孤點 */
const w07dbBase = FRAMES_w07db.pts.map((_, i) => (i < 12 || i === 24) ? 0 : (i < 24 || i === 25) ? 1
  : i === 26 ? 2 : i < 35 ? 3 : i === 35 ? 4 : 5);
const w07dbPAL = [HC.tok.a, HC.tok.b, HC.tok.accent2, HC.tok.c, HC.tok.held, HC.tok.accent3];

/* DBSCAN 本體：鄰域含自己、d ≤ ε；只有核心點能擴張；邊界點歸給先擴張到它的群。
   reverse = true 時由大到小走訪。回傳 nb（鄰域）、core、lab（-1 = 雜訊）、k（群數）、shared（可歸兩群的邊界點）。 */
function w07dbRun(pts, eps, minPts, reverse) {
  const n = pts.length, nb = [];
  for (let i = 0; i < n; i++) {
    const r = [];
    for (let j = 0; j < n; j++) {
      if (Math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]) <= eps) r.push(j);
    }
    nb.push(r);
  }
  const core = nb.map(r => r.length >= minPts);
  const lab = new Array(n).fill(-1);
  const order = [...Array(n).keys()];
  if (reverse) order.reverse();
  let k = 0;
  for (const p of order) {
    if (lab[p] !== -1 || !core[p]) continue;
    lab[p] = k;
    const queue = [p];
    while (queue.length) {
      const q = queue.shift();
      for (const r of nb[q]) {
        if (lab[r] === -1) { lab[r] = k; if (core[r]) queue.push(r); }
      }
    }
    k += 1;
  }
  const shared = [];
  for (let i = 0; i < n; i++) {
    if (core[i] || lab[i] === -1) continue;
    const cs = new Set(nb[i].filter(j => core[j]).map(j => lab[j]));
    if (cs.size > 1) shared.push(i);
  }
  return { nb, core, lab, k, shared };
}
/* end w07dbRun */

/* 群的顏色：依群裡索引最小的核心點決定，與走訪順序無關 */
function w07dbColors(res) {
  const minCore = new Array(res.k).fill(Infinity);
  res.lab.forEach((c, i) => { if (c >= 0 && res.core[i] && i < minCore[c]) minCore[c] = i; });
  const ids = [...Array(res.k).keys()].sort((a, b) => minCore[a] - minCore[b]);
  const used = new Set(), col = new Array(res.k);
  for (const c of ids) {
    let want = w07dbBase[minCore[c]] % w07dbPAL.length;
    for (let t = 0; t < w07dbPAL.length && used.has(want); t++) want = (want + 1) % w07dbPAL.length;
    used.add(want);
    col[c] = w07dbPAL[want];
  }
  return col;
}
function w07dbSetup() {
  w07dbSvc = HC.svg('w07dbSvg', { xd: [-3.3, 3.3], yd: [-1.5, 2.8], h: 420,
                                   pad: { l: 16, r: 16, t: 16, b: 16 } });
  if (!w07dbSvc) return;
  /* 等比例座標，ε 圓才是真的圓 */
  const span = (w07dbSvc.xd[1] - w07dbSvc.xd[0]) * w07dbSvc.ih / w07dbSvc.iw, mid = 0.62;
  w07dbSvc.domain(null, [mid - span / 2, mid + span / 2]);
  const host = w07dbSvc.el;
  host.addEventListener('click', ev => {
    /* 用 getScreenCTM 換回 viewBox 座標：SVG 是 xMidYMid meet，寬高比不同時會留白，不能用外框寬高各自換算 */
    const m = host.getScreenCTM();
    if (!m) return;
    const pt = host.createSVGPoint();
    pt.x = ev.clientX; pt.y = ev.clientY;
    const v = pt.matrixTransform(m.inverse()), P = FRAMES_w07db.pts;
    let best = -1, bd = 18;
    P.forEach((q, i) => {
      const d = Math.hypot(w07dbSvc.X(q[0]) - v.x, w07dbSvc.Y(q[1]) - v.y);
      if (d < bd) { bd = d; best = i; }
    });
    if (best >= 0) { w07dbSel = best; w07dbDraw(); }
  });
  /* end click */
}
function w07dbType(i) {
  const R = w07dbRes;
  if (R.core[i]) return '核心點';
  if (R.lab[i] === -1) return '雜訊點';
  return R.shared.includes(i) ? '邊界點（兩群都能到達）' : '邊界點';
}
function w07dbDraw() {
  const s = w07dbSvc;
  if (!s) return;
  const P = FRAMES_w07db.pts, n = P.length;
  w07dbRes = w07dbRun(P, w07dbEps, w07dbMin, w07dbRev);
  const R = w07dbRes, col = w07dbColors(R);
  const ppu = s.iw / (s.xd[1] - s.xd[0]);
  const gL = s.clearLayer('links'), gC = s.clearLayer('circle'), gP = s.clearLayer('pts');
  if (w07dbLinks) {
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
      if (R.core[i] && R.core[j] && R.nb[i].includes(j)) {
        s.add('line', { x1: s.X(P[i][0]), y1: s.Y(P[i][1]), x2: s.X(P[j][0]), y2: s.Y(P[j][1]),
                        stroke: col[R.lab[i]], 'stroke-width': 1.3, 'stroke-opacity': 0.55 }, gL);
      }
    }
  }
  if (w07dbSel !== null) {
    const q = P[w07dbSel];
    s.add('circle', { cx: s.X(q[0]), cy: s.Y(q[1]), r: w07dbEps * ppu, fill: HC.tok.ink,
                      'fill-opacity': 0.05, stroke: HC.tok.ink, 'stroke-opacity': 0.55, 'stroke-width': 1.5,
                      'stroke-dasharray': '5 4' }, gC);
  }
  for (let i = 0; i < n; i++) {
    const x = s.X(P[i][0]), y = s.Y(P[i][1]);
    if (R.lab[i] === -1) {
      const d = 4.5;
      s.add('line', { x1: x - d, y1: y - d, x2: x + d, y2: y + d, stroke: HC.tok.muted, 'stroke-width': 2 }, gP);
      s.add('line', { x1: x - d, y1: y + d, x2: x + d, y2: y - d, stroke: HC.tok.muted, 'stroke-width': 2 }, gP);
    } else if (R.core[i]) {
      s.add('circle', { cx: x, cy: y, r: 5.5, fill: col[R.lab[i]], stroke: '#fff', 'stroke-width': 1 }, gP);
    } else {
      if (R.shared.includes(i)) {
        const others = [...new Set(R.nb[i].filter(j => R.core[j]).map(j => R.lab[j]))]
          .filter(c => c !== R.lab[i]);
        s.add('circle', { cx: x, cy: y, r: 9.5, fill: 'none', stroke: col[others[0]],
                          'stroke-width': 2.4, 'stroke-dasharray': '4 3' }, gP);
      }
      s.add('circle', { cx: x, cy: y, r: 5, fill: '#fff', stroke: col[R.lab[i]], 'stroke-width': 2.4 }, gP);
    }
    if (i === w07dbSel) {
      s.add('circle', { cx: x, cy: y, r: 15, fill: 'none', stroke: HC.tok.ink, 'stroke-opacity': 0.6,
                        'stroke-width': 1 }, gP);
    }
  }
  s.txtPx(24, 30, '● 核心點　○ 邊界點　× 雜訊點', { cls: 'axtitle' }, gP);
  const nCore = R.core.filter(Boolean).length, nNoise = R.lab.filter(c => c === -1).length;
  $('w07dbEpsR').textContent = HC.fmt(w07dbEps, 2);
  $('w07dbMinR').textContent = String(w07dbMin);
  $('w07dbK').textContent = String(R.k);
  $('w07dbCore').textContent = String(nCore);
  $('w07dbBorder').textContent = String(n - nCore - nNoise);
  $('w07dbNoise').textContent = String(nNoise);
  $('w07dbShared').textContent = String(R.shared.length);
  $('w07dbOrder').textContent = w07dbRev ? '由大到小' : '由小到大';
  const sel = w07dbSel, cnt = R.nb[sel].length, typ = w07dbType(sel);
  $('w07dbPickN').textContent = (sel + 1) + (sel === FRAMES_w07db.origin ? '（原點）' : '');
  $('w07dbPickC').textContent = String(cnt);
  $('w07dbPickT').textContent = typ;
  let msg = '第 ' + (sel + 1) + ' 點的 ε 圓裡有 ' + cnt + ' 點（含自己），'
    + (cnt >= w07dbMin ? '至少 minPts = ' + w07dbMin + '，是核心點。'
                       : '少於 minPts = ' + w07dbMin + '，不是核心點；');
  if (!R.core[sel]) {
    msg += R.lab[sel] === -1 ? '它也不在任何核心點的圓裡，所以是雜訊點。'
      : (R.shared.includes(sel)
        ? '它同時落在兩群核心點的圓裡，現在歸給先擴張到它的那一群。按「反轉走訪順序」看它換群。'
        : '它落在某個核心點的圓裡，所以是邊界點，會入群但不再往外擴張。');
  }
  setStatus('w07dbStatus', msg + ' 目前 ' + R.k + ' 群、' + nNoise + ' 個雜訊點。');
}
function w07dbSetEps(v) {
  w07dbEps = parseFloat(v);
  $('w07dbEpsVal').textContent = HC.fmt(w07dbEps, 2);
  w07dbDraw();
}
function w07dbSetMin(v) {
  w07dbMin = parseInt(v, 10);
  $('w07dbMinVal').textContent = String(w07dbMin);
  w07dbDraw();
}
function w07dbToggleRev() { w07dbRev = !w07dbRev; w07dbDraw(); }
function w07dbToggleLinks() { w07dbLinks = !w07dbLinks; w07dbDraw(); }
function w07dbReset() {
  w07dbEps = FRAMES_w07db.eps0; w07dbMin = FRAMES_w07db.minpts0;
  w07dbRev = false; w07dbLinks = false; w07dbSel = FRAMES_w07db.origin;
  $('w07dbEps').value = String(w07dbEps); $('w07dbMin').value = String(w07dbMin);
  $('w07dbEpsVal').textContent = HC.fmt(w07dbEps, 2);
  $('w07dbMinVal').textContent = String(w07dbMin);
  w07dbDraw();
}
w07dbSetup();
w07dbReset();
"""
