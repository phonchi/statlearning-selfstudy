"""第 12 章整節重寫 B：completion（矩陣補全）與 manifold（流形學習與 t-SNE，含新元件 w07fx）。

正文來源：講義 12（p.30–53、附錄 p.99）、ISLP §12.3、課程 Lab；講義連結與其他補充只放收合。
規格見 tools/verification/ch12-unsup-deepen-20261201/consult/synthesis.md。
"""
from ens_common import btn, select, slider
from unsup_common import (SEC, URL, detail, grab_details, grab_quiz, grab_viz, info, info_card, lab,
                          links, proof, qa, quiz, rows_card, svg, table, viz)


# ───────────────────────────── completion ─────────────────────────────

def _completion(old):
    B = old["completion"]
    mc_viz = grab_viz(B, "w07mcSvg")
    # 元件旁沒有逐格真值，所以不能叫讀者「跟旁邊的真值比」；圖表後備文字也不寫自己數的輪數。
    for a, b in [
        ("<strong>橘框裡的顏色跟旁邊的真值像不像，就是這個方法準不準。</strong>",
         "橘框裡的顏色是用其他三個變數「借」來的估計：同一州觀測到的那幾格，"
         "加上四個變數之間的相關，決定了這一格該是偏紅還是偏藍。"),
        ("演算法 12.1 的目標函數（觀測格上的均方誤差）每一輪都下降，USArrests 上大約八輪就收斂。",
         "演算法 12.1 的目標函數（觀測格上的均方誤差）每一輪都不會上升，幾輪之後就幾乎不再變化。"),
    ]:
        if mc_viz.count(a) != 1:
            raise ValueError("completion 元件找不到要改的字串：" + a[:20])
        mc_viz = mc_viz.replace(a, b)
    q_mc = grab_quiz(B, "qMc")
    lab_old = grab_details(B, "w07-detail-completion-lab")
    proof_mc = grab_details(B, "w07proof-completion")

    body = r'''
  <p>資料矩陣常常有缺值。講義列了兩種常見做法，兩種都不太理想：
  <strong>把含缺值的列整列刪掉</strong>，會浪費資料，缺的比例一高就沒剩多少列；
  <strong>用該欄觀測值的平均填補</strong>雖然方便，卻完全<strong>沒有用到變數之間的相關</strong>。
  如果某州的 Murder 缺了，但它的 Assault 與 Rape 都很高，欄平均不是好答案。</p>

  <p>這一節用主成分來補值，叫做<strong>矩陣補全</strong>（matrix completion）。
  補好的矩陣可以再交給迴歸、LDA 之類的方法。只要每一欄至少有一個觀測值，演算法就能用欄平均起步並執行；講義與 ISLP 討論補值時的前提，是缺失<strong>隨機</strong>發生（missing at random）。即使符合這個前提，仍要檢查低秩假設與補值誤差。
  ISLP 的例子是病人的體重沒記到，因為那天電子秤沒電，這是隨機的；
  如果是因為病人太重站不上秤，缺失本身就和沒看到的體重有關，就不是隨機缺失。
  有些資料的缺值則是必然的：Netflix 的評分矩陣有 $n$ 位顧客、$p$ 部電影，
  每個人只看過、評過其中極少數，矩陣絕大部分是空的。能把空格補好，就能猜出顧客對沒看過的電影會打幾分。</p>

  <h3 id="w07-mc-objective">只在觀測到的格子上求最佳低秩近似</h3>
  <p><a href="#lowrank">另一種解釋</a>那一節說過，前 $M$ 個主成分的得分與負荷量給出資料矩陣「最好」的秩 $M$ 近似。
  有缺值時，就只在<strong>觀測到的格子</strong>上要求近似得好，同時把缺值補起來：</p>

  $$\min_{A\in\mathbb R^{n\times M},\;B\in\mathbb R^{p\times M}}
    \left\{\sum_{(i,j)\in\mathcal O}\Big(x_{ij}-\sum_{m=1}^{M}a_{im}b_{jm}\Big)^2\right\},
    \qquad \hat x_{ij}=\sum_{m=1}^{M}\hat a_{im}\hat b_{jm}.$$

  <p>$\mathcal O$ 是所有觀測到的位置 $(i,j)$，只是 $n\times p$ 個格子的一部分。解出 $\hat A$、$\hat B$ 之後，
  缺掉的 $x_{ij}$ 就用 $\hat x_{ij}$ 估計，同時也（近似地）得到 $M$ 個主成分的得分與負荷量。</p>

  <p>為什麼一定要限制秩？如果不限制，缺失格填什麼都不影響目標函數，因為目標只看觀測格。
  秩不超過 $M$ 的意思是：整個矩陣只能由 $M$ 個方向組成，所以已觀測的格子會<strong>約束</strong>缺值，
  一州觀測到的變數加上變數之間的相關，提供了猜缺值的線索。$M$ 越小，這個約束越強。
  不過約束不等於唯一答案：能不能把缺值唯一補回，還取決於觀測位置與資料本身的結構。
  例如一個秩一的 $2\times2$ 矩陣只觀測到兩個對角元素，非對角的兩格只知道乘積，各自是多少仍然無法確定。</p>
'''

    algo = info("演算法 12.1（矩陣補全的迭代法）", r'''<strong>步驟 1：</strong>建一個完整的矩陣 $\tilde X$：觀測格放原值，缺失格先放該欄觀測值的平均。<br>
  <strong>步驟 2：</strong>重複下面三件事，直到 (c) 的目標不再下降：<br>
  &nbsp;&nbsp;<strong>(a)</strong> 對 $\tilde X$ 算前 $M$ 個主成分（截斷 SVD），得到 $\hat a_{im}$、$\hat b_{jm}$。<br>
  &nbsp;&nbsp;<strong>(b)</strong> 只把<strong>缺失格</strong>換成 $\sum_{m=1}^M\hat a_{im}\hat b_{jm}$，觀測格保持原值。<br>
  &nbsp;&nbsp;<strong>(c)</strong> 計算觀測格上的誤差 $\sum_{(i,j)\in\mathcal O}\big(x_{ij}-\sum_m\hat a_{im}\hat b_{jm}\big)^2$。<br>
  <strong>步驟 3：</strong>回傳補好的缺失格。''')

    usarrests = r'''
  <h3 id="w07-mc-usarrests">USArrests 的補值實驗</h3>
  <p>講義與 ISLP 用標準化後的 USArrests（$n=50$ 州、$p=4$ 個變數）示範。隨機選 20 個州，
  每州隨機挖掉四個變數中的一個，共 20／200＝10% 的格子缺失，再用 $M=1$ 個主成分跑演算法 12.1。</p>
  <p>重複 100 次，被挖掉的真值與補值之間的平均相關是 <strong>0.63</strong>（標準差 0.11）。
  作為對照，如果直接用<strong>完整資料</strong>算出的第一主成分 $\hat x_{ij}=z_{i1}\phi_{j1}$ 去估那 20 格，
  平均相關是 0.79（標準差 0.08）。補值方法比較差是預期中的事，因為對照組用到了被挖掉的真值；
  只靠剩下 90% 的資料還能做到 0.63，表現仍然不錯。ISLP 也提醒，四個變數對這個方法來說偏少。</p>
'''

    widget_intro = r'''
  <p>下面的元件在同一份標準化 USArrests 上即時跑演算法 12.1（$M=1$）。每按一次「單步」做一輪 (a)→(b)→(c)。</p>
'''

    conditions = info("使用矩陣補全前需檢查的條件", r'''<strong>1. 缺失是否隨機。</strong>電子秤沒電是隨機缺失；病人太重站不上秤則不是。
  後者的缺值和沒觀測到的數值本身有關，這時缺失就不是隨機的，補值的前提不成立。<br>
  <strong>2. 變數之間要有相關。</strong>低秩近似能補值，是因為欄與欄之間可以互相預測。<br>
  <strong>3. $M$ 要選。</strong>ISLP 的做法是再隨機遮住幾個<strong>已觀測</strong>的格子，
  用不同的 $M$ 補值，看哪個 $M$ 把這些格子補得最準。
  課本第 11 題就是這個實驗：缺失比例從 5% 掃到 30%、$M$ 從 1 掃到 8。''', "warm")

    recommender = r'''
  <h3 id="w07-mc-recommender">推薦系統</h3>
  <p>Netflix 與 Amazon 會用顧客過去看過的內容推薦其他內容。Netflix 曾讓顧客給看過的電影打 1–5 分，
  得到一個很大的 $n\times p$ 矩陣，第 $(i,j)$ 格是第 $i$ 位顧客給第 $j$ 部電影的分數，絕大多數格子是空的。
  關鍵想法是：第 $i$ 位顧客看過的電影，會和其他顧客看過的重疊，而其中有些顧客的口味和他相近。
  套用演算法 12.1，就能預測第 $i$ 位顧客會給第 $j$ 部電影幾分。</p>
  <p>ISLP 給了一個解讀：把 $M$ 個成分想成 $M$ 種「群體」與「類型」。$\hat a_{im}$ 是第 $i$ 位顧客屬於第 $m$ 個群體的程度，
  $\hat b_{jm}$ 是第 $j$ 部電影屬於第 $m$ 種類型（例如愛情片、西部片、動作片）的程度，
  預測分數 $\sum_m\hat a_{im}\hat b_{jm}$ 就是「這位顧客的口味」和「這部片的類型」逐項配對後的總和。</p>
'''

    lab_detail = detail("w07-detail-completion-lab", "方法示範與原 Lab", r'''
<p>Lab 從已標準化的 <code>USArrests_scaled</code> 開始，挖掉 20 格後實作演算法 12.1。<code>low_rank()</code> 每輪直接對目前補好的矩陣做 SVD，保留前 $M$ 項。</p>
''' + lab("挖掉 20 格", 56) + lab("步驟 2(a) 用的低秩近似", 58) + lab("步驟 1：用欄平均初始化缺值", 60)
        + lab("設定停止條件", 62) + lab("步驟 2：迭代到相對改善小於門檻", 64, 64)
        + lab("補值與真值的相關", 66, 66,
              note="這是單次挖格的結果，不必等於講義重複 100 次的平均 0.63。")
        + lab("同一個問題換用 SoftImpute 套件", 68)
        + lab("SoftImpute 補值與真值的相關", 69, 69))

    advanced = detail("w07-detail-completion-advanced", "補值怎麼驗證、什麼時候解得出來", r'''
<h3>用遮格的方式選 $M$</h3>
<p>把觀測到的格子再分成兩部分：一部分拿來擬合，另一部分先藏起來。只用擬合的那部分做初始化與迭代，再看藏起來的格子補得準不準，用這個誤差選 $M$。如果先用全部資料算好主成分再去「遮」格子，就已經偷看了要預測的答案。</p>
<h3>什麼時候補得回來</h3>
<p>這裡有三件不同的事要分開看：只要每一欄至少有一個觀測值，演算法 12.1 就能用欄平均初始化並執行；缺失機制會影響補值的解讀，但即使符合 MAR，仍要檢查低秩假設與補值誤差；真值能不能被唯一恢復，則還要看下面這些結構條件。講義連結的 Wikipedia 條目整理了矩陣補全理論常用的三個條件：矩陣是<strong>低秩</strong>的；觀測位置是<strong>均勻隨機</strong>抽出的，而且每列、每欄都要有觀測，總觀測數大約要有 $nr\log n$ 的量級（$r$ 是秩）；以及 <strong>incoherence</strong>，也就是奇異向量不能集中在少數幾列或幾欄。整列完全沒有觀測時，任何方法都無從推測那一列。條目介紹的是 nuclear norm 最小化與交替最小平方等方法；ISLP 的演算法 12.1 在文獻上叫 Hard-Impute，ISLP 也註明它不保證找到全域最佳解。</p>
''' + proof_mc + links([(URL["wiki_mc"], "Wikipedia：Matrix completion")]))

    return "\n".join([body, algo, usarrests, widget_intro, mc_viz, conditions, recommender,
                      lab_detail, q_mc, advanced])


# ───────────────────────────── manifold ─────────────────────────────

FX_VIZ = viz(
    svg("w07fxSvg", 360),
    [rows_card("目前狀態",
               [("步數", "0", "w07fxStepN"), ("階段", "—", "w07fxPhase"),
                ("作用中的 α", "—", "w07fxAlphaNow"), ("Z", "—", "w07fxZ"),
                ("KL（用 α = 1 的 P）", "—", "w07fxKL")]),
     rows_card("所選的點 i",
               [("吸引力長度", "—", "w07fxAttr"), ("斥力長度", "—", "w07fxRep"),
                ("最強的鄰居 j", "—", "w07fxNbr"), ("p_ij", "—", "w07fxPij"),
                ("q_ij", "—", "w07fxQij"), ("α·p_ij − q_ij", "—", "w07fxDiff")]),
     info_card("三支箭頭", '<span style="color:#1a6b4a;font-weight:700;">綠色</span>：所有吸引項的向量和，'
               '把 y<sub>i</sub> 拉向高維相似度大的點，整支乘上 α。<br>'
               '<span style="color:#c0392b;font-weight:700;">紅色</span>：所有排斥項的向量和，'
               '只看圖上的位置，與 α 無關。<br>'
               '<span style="color:#f39c12;font-weight:700;">橘色</span>：兩者相加，'
               '就是按下「單步」後 y<sub>i</sub> 實際移動的方向與相對大小。<br>'
               '三支箭頭共用一個比例尺。前 50 步依 α = 12 時的箭頭長度決定，整段滑桿都畫得下；'
               '之後 α 固定為 1，改依 α = 1 決定。'
               '固定位置調高 α：綠箭頭變長、紅箭頭不變，橘箭頭重新相加，長度不一定變長。')],
    "w07fxStatus",
    "24 個點擠在原點附近的小方格裡（講義的初始化）。按「單步」開始最佳化，點一下圖上的點可以換 i。",
    slider("w07fxAlpha", "α", 1, 12, 1, 12, "12", "w07fxSetAlpha()", basis="280px").replace("min-width:0;", "min-width:240px;", 1)
    + select("w07fxH", "步長 h", [("1", "1"), ("2", "2"), ("5", "5")], "w07fxSetH()").replace('<option value="5">', '<option value="5" selected>')
    + btn("step", "→ 單步", "w07fxStep()")
    + btn("play", "▶ 跑 50 步", "w07fxRun()")
    + btn("toggle", "換一個點 i", "w07fxNext()")
    + btn("reset", "重置", "w07fxReset()"),
    provenance=("simulation", "固定種子的模擬資料（10 維、3 群各 8 點、perplexity 4）；前端照講義的 t-SNE 更新式逐步計算。"))


def _manifold(old):
    B = old["manifold"]
    digits_viz = grab_viz(B, "w07tsneChart")
    for a, b in [
        ("<strong>2. 團的大小不可信</strong>——t-SNE 會把稀疏的團擴張、密的團壓縮。",
         "<strong>2. 團的大小與密度不可信</strong>：密度不會被保留。"),
        ('t-SNE 的四個陷阱 <span class="ic-badge">講義 p.51–53</span>', "t-SNE 的四個陷阱"),
        ("顏色是真實的數字標籤——<strong>", "顏色是真實的數字標籤，<strong>"),
    ]:
        if digits_viz.count(a) != 1:
            raise ValueError("manifold 數字元件找不到要改的字串：" + a[:20])
        digits_viz = digits_viz.replace(a, b)

    intro = r'''
  <p>PCA 是<strong>線性</strong>方法。得分 $z_{im}=\sum_j\phi_{jm}x_{ij}$ 是原變數的線性組合，
  重建出來的點 $\hat x_i=\sum_{m\le M}z_{im}\phi_m$ 全部落在前 $M$ 個負荷向量張成的平面上（對置中資料而言是<strong>線性子空間</strong>：
  過原點、對加法與純量乘法封閉的集合）。這個平面再怎麼轉，仍然是平的。</p>

  <p>很多資料躺在一個<strong>彎曲</strong>的低維曲面上。講義的定義是：$M$ 維<strong>流形</strong>（manifold）是 $p$ 維空間（$M&lt;p$）中，
  <strong>局部看起來像 $M$ 維超平面</strong>的一部分。瑞士捲是典型的例子：$M=2$、$p=3$，
  它就是一張捲起來的紙，紙上每一點只要兩個數就能定位（沿著捲的方向走了多遠、在紙的寬度方向的位置）。
  麻煩在於，<strong>相鄰的兩層在三維空間裡很近，沿著紙面走卻很遠</strong>。直接投影到一個平面，會把不同的層壓在一起。
  許多降維方法改為對資料所在的這個曲面建模，這叫<strong>流形學習</strong>（manifold learning）。
  影像資料的例子（一張手寫「3」實際上有幾個自由度）見主成分一節的<a href="#w07-detail-intrinsic-dim">內在維度收合</a>。</p>

  <p>這些方法都靠<strong>距離</strong>判斷誰是鄰居，所以特徵要先放到相同尺度，
  否則「誰是誰的鄰居」幾乎只由數值範圍大的特徵決定。</p>
'''

    methods_detail = detail("w07-detail-manifold-methods", "其他流形方法：Isomap、LLE 與 UMAP 各保留什麼", r'''
<p>講義附錄把流形學習列為延伸主題，並連到 scikit-learn 的流形學習說明。幾種常見方法各自想保留的東西不同：</p>
''' + table(["方法", "做法", "想保留什麼"], [
        ["Isomap", "先建近鄰圖，用圖上最短路徑估計沿著曲面走的距離，再用 classical MDS 找低維座標",
         "測地距離（沿流形走的距離）"],
        ["LLE", "先用鄰居的加權平均重建每一點，再找低維座標，讓同一組權重也能重建低維點",
         "局部的線性重建關係"],
        ["t-SNE", "把距離轉成鄰居機率，讓高維與低維的鄰居分佈接近", "誰是誰的鄰居（局部結構）"],
        ["UMAP", "建構模糊的近鄰圖，再在低維最佳化對應的交叉熵", "局部鄰接關係；可以把新資料轉換到既有的嵌入"],
    ]) + r'''
<p>Isomap、LLE、UMAP 這類方法會明確建立近鄰圖，近鄰數會影響圖的連通性：選得太小，圖會斷成好幾塊；選得太大，會出現跨過捲層的「捷徑」，把瑞士捲上不相鄰的兩層接起來。近鄰圖本身也不能證明資料真的落在某個流形上。</p>
''' + links([(URL["sk_manifold"], "scikit-learn：Manifold learning")]))

    tsne_intro = r'''
  <h3 id="w07-tsne-what">t-SNE：保留「誰是誰的鄰居」</h3>
  <p>t-SNE（t-distributed stochastic neighbor embedding）是專門用來<strong>視覺化與探索</strong>的流形學習方法。講義整理了它的四個特點：</p>
  <p>（1）給每個高維資料點 $x_i$ 一個二維或三維的位置 $y_i$，畫成一張圖。<br>
  （2）把資料點之間的相似度轉成機率，盡量讓高維中相似的點在圖上靠近、不相似的點在圖上分開。<br>
  （3）對局部結構特別敏感，能同時呈現不同尺度的結構，或同一張圖上好幾個流形。<br>
  （4）全域結構<strong>沒有</strong>被明確保留，拿它做後續分析要小心。</p>

  <h3 id="w07-sne">先看 SNE：把距離換成「選鄰居的機率」</h3>
  <p>之前的降維方法直接把每個點對應到一個座標。SNE（stochastic neighbor embedding）換一個角度：
  它問的是「$x_i$ 隨機挑一個鄰居時，挑到 $x_j$ 的機率是多少」，然後在低維保留這些機率。高維的條件機率是</p>

  $$p_{j\mid i}=\frac{\exp\!\big(-\|x_i-x_j\|^2/2\sigma_i^2\big)}{\sum_{k\ne i}\exp\!\big(-\|x_i-x_k\|^2/2\sigma_i^2\big)},
    \qquad p_{i\mid i}=0,\quad \sum_j p_{j\mid i}=1.$$

  <p>直覺上，就是以 $x_i$ 為中心放一條高斯核（常態分佈的鐘形曲線），看其他點落在曲線上多高，再除以總和變成機率。
  離得越近，$p_{j\mid i}$ 越大；稍微遠一點就迅速掉到接近 0，所以 SNE 天生著重<strong>局部結構</strong>。
  寬度 $\sigma_i$ 是每個點<strong>自己</strong>的：點密集的地方 $\sigma_i$ 小，稀疏的地方 $\sigma_i$ 大，由下面的 perplexity 決定。
  低維也定義一組條件機率，只是不用調寬度：</p>

  $$q_{j\mid i}=\frac{\exp\!\big(-\|y_i-y_j\|^2\big)}{\sum_{k\ne i}\exp\!\big(-\|y_i-y_k\|^2\big)},\qquad q_{i\mid i}=0.$$

  <p>$P_i=\{p_{1\mid i},\dots,p_{n\mid i}\}$ 與 $Q_i$ 是點 $i$ 的兩個「鄰居分佈」。SNE 最小化兩者之間的 Kullback–Leibler 散度，對所有點加總：</p>

  $$C=\sum_i\mathrm{KL}(P_i\,\|\,Q_i)=\sum_i\sum_j p_{j\mid i}\log\frac{p_{j\mid i}}{q_{j\mid i}}.$$

  <p>KL 是<strong>不對稱</strong>的，兩種錯誤的代價差很多。真正的近鄰（$p_{j\mid i}=0.8$）被放到遠處（$q_{j\mid i}=0.2$），
  這一項是 $0.8\log(0.8/0.2)=1.11$；不相似的點（$p_{j\mid i}=0.2$）被放得很近（$q_{j\mid i}=0.8$），這一項只有 $0.2\log(0.2/0.8)=-0.277$。
  所以 SNE 寧可把不相似的點放近一點，也不願意拆散真正的鄰居，這就是它偏好保留局部結構的原因。
  梯度可以寫成</p>

  $$\frac{\partial C}{\partial y_i}=2\sum_j\,(y_i-y_j)\big(p_{j\mid i}-q_{j\mid i}+p_{i\mid j}-q_{i\mid j}\big),$$

  <p>像一組彈簧。$y_i$ 同時出現在「$i$ 的鄰居分佈」與「$j$ 把 $i$ 當鄰居」兩種分佈裡，所以括號裡有兩個條件方向的差。
  兩個差合計為正（低維的機率整體比高維小）時把兩點拉近，合計為負時把兩點推開。</p>
'''

    tsne_kernel = r'''
  <h3 id="w07-crowding">擁擠問題與 t 分佈</h3>
  <p>SNE 有一個<strong>擁擠問題</strong>（crowding problem）：高維空間裡，可以有很多點同時和某一點保持「中等距離」；
  降到二維，能容納這些點的空間少很多，它們只好擠在一起。t-SNE 的解法是：低維的相似度改用自由度 1 的 Student-$t$ 核，</p>

  $$w_{ij}=\big(1+\|y_i-y_j\|^2\big)^{-1},\qquad
    q_{ij}=\frac{w_{ij}}{Z},\qquad Z=\sum_{k\ne l}\big(1+\|y_k-y_l\|^2\big)^{-1}.$$

  <p>$Z$ 對<strong>所有</strong>點對加總，所以全部的 $q_{ij}$（$i\ne j$）加起來等於 1。
  $t$ 核的尾巴比高斯核重得多：同樣小的相似度，$t$ 核對應的距離遠得多，
  於是高維中不相似的 $x_i$、$x_j$ 可以在圖上放得很遠，中等距離的點也不必全擠在一起。
  講義那張比較圖的橫軸就是兩點的距離、縱軸是核給出的相似度。在尾端（相似度很小的地方）畫一條水平線，
  它和 $t$ 核曲線的交點比和高斯核曲線的交點遠：同樣小的相似度，$t$ 核允許兩點離得更遠，這就是「重尾讓圖散開」的意思。
  在相似度較高的地方，兩條曲線的關係正好相反，所以這個比較只對尾端成立。</p>

  <h3 id="w07-tsne-sym">對稱化與梯度：吸引和排斥</h3>
  <p>SNE 的 $p_{j\mid i}$ 和 $p_{i\mid j}$ 一般不相等，因為兩點各有自己的 $\sigma$ 與分母。t-SNE 改用對稱的聯合機率，</p>

  $$p_{ij}=\frac{p_{j\mid i}+p_{i\mid j}}{2n},\qquad p_{ii}=0,\qquad \sum_{i,j}p_{ij}=1,$$

  <p>最小化 $C=\sum_{i\ne j}p_{ij}\log(p_{ij}/q_{ij})$。對稱化還有一個好處：如果 $x_i$ 是離群值，其他點挑中它當鄰居的機率 $p_{i\mid j}$ 都很小；
  但它自己那一列 $\sum_jp_{j\mid i}$ 仍加總為 1，所以對稱化之後，孤立點仍會對目標產生影響（下界推導見下面的收合）。梯度變得很簡潔：</p>

  $$\frac{\partial C}{\partial y_i}=4\sum_{j\ne i}(p_{ij}-q_{ij})\frac{y_i-y_j}{1+\|y_i-y_j\|^2}
    =4\Big[\sum_{j\ne i}p_{ij}\,q_{ij}Z\,(y_i-y_j)-\sum_{j\ne i}q_{ij}^2Z\,(y_i-y_j)\Big].$$

  <p>第二個等號用到 $(1+\|y_i-y_j\|^2)^{-1}=q_{ij}Z$。最佳化是沿著<strong>負梯度</strong>走，所以兩項的角色是：</p>
  <p><strong>第一項是吸引。</strong>乘上負號之後，方向是 $y_j-y_i$：把 $y_i$ 拉向 $y_j$。權重含 $p_{ij}$，高維相似度大的點貢獻較多吸引。</p>
  <p><strong>第二項是排斥。</strong>原本前面有負號，乘上負號後方向是 $y_i-y_j$：把 $y_i$ 推離 $y_j$。它只看圖上的位置，不管兩點在高維是不是鄰居。
  單一點對的排斥大小正比於 $d/(1+d^2)^2$（$d=\|y_i-y_j\|$）：兩點重合時是 0，在同一幀、共用同一個 $Z$ 時，距離因子 $d/(1+d^2)^2$ 在 $d=1/\sqrt3$ 達到最大，再遠就逐漸變小（實際移動點時 $Z$ 也會跟著變）。</p>
  <p>要分清楚三件事。對單一點對 $(i,j)$，淨作用由 $p_{ij}-q_{ij}$ 的正負決定：圖上的相似度比高維小就拉近，比高維大就推開。
  對點 $i$ 來說，所有點對的吸引項加總成一個向量、所有排斥項也加總成一個向量；兩個向量再相加，才是 $y_i$ 這一步實際的移動。</p>
'''

    concept_qa = qa("觀念釐清", [
        ("講義例子裡，把遠點放近的那一項是 −0.277。這樣不是會讓成本變小嗎？",
         r"<p>單一項可以是負的，但整個 KL 不會。$Q_i$ 的機率要加總為 1：把一個不相似的點放近、讓它的 $q_{j\mid i}$ 變大，"
         r"其他點（包括真正的鄰居）的 $q$ 就得跟著變小，那些項的成本會上升。以只有兩個鄰居的點為例，$P_i=(0.8,0.2)$、"
         r"$Q_i=(0.2,0.8)$，KL 是 $1.11+(-0.277)=0.83&gt;0$。KL 散度一定 $\ge 0$，只有 $Q_i=P_i$ 時才等於 0，"
         r"所以拉近遠點不可能讓總成本降到負的，講義的兩個數字是在比較兩種錯誤各自的代價。</p>"),
        ("梯度第一項寫的是 $(y_i-y_j)$，為什麼說它是把 $y_i$ 拉向 $y_j$？",
         r"<p>因為更新是沿負梯度：$y_i\leftarrow y_i-h\,\partial C/\partial y_i$。第一項的係數 $p_{ij}q_{ij}Z$ 是正的，"
         r"乘上 $-h$ 後變成 $h\,p_{ij}q_{ij}Z\,(y_j-y_i)$，而 $y_j-y_i$ 是從 $y_i$ 指向 $y_j$ 的向量，所以移動的是 $y_i$，方向朝 $y_j$。"
         r"同一時間，$y_j$ 自己的更新式裡也有對應的一項把它拉向 $y_i$，兩點互相靠近。下面元件的綠箭頭是所有這類吸引項的向量和。</p>"),
        ("PCA 為什麼叫線性方法？「線性子空間」是什麼？",
         r"<p>兩層意思。第一，新的座標（得分）$z_{im}=\sum_j\phi_{jm}x_{ij}$ 是原變數的線性組合，沒有平方、交互作用之類的非線性函數。"
         r"第二，重建出來的點全部落在前 $M$ 個負荷向量張成的空間裡。線性子空間的定義見本節開頭；"
         r"對原始（未置中）資料，PCA 的平面是這個子空間平移到資料中心的結果。彎曲的曲面不是線性子空間，PCA 只能用平面去逼近它。</p>"),
    ])

    algo = info("講義的 t-SNE 演算法", r'''<strong>輸入：</strong>資料 $X=\{x_1,\dots,x_n\}\subset\mathbb R^p$、perplexity $k$、early exaggeration 參數 $\alpha$、步長 $h&gt;0$、輪數 $T$。<br>
  <strong>1.</strong> 從 $[-0.01,0.01]^2$ 的均勻分佈抽初始值 $y_1^{(0)},\dots,y_n^{(0)}$。<br>
  <strong>2.</strong> 對 $t=0,\dots,T-1$：<br>
  &nbsp;&nbsp;&nbsp;&nbsp;$Z^{(t)}\leftarrow\sum_{i\ne j}\big(1+\|y_i^{(t)}-y_j^{(t)}\|^2\big)^{-1}$，
  $q_{ij}^{(t)}=\big(1+\|y_i^{(t)}-y_j^{(t)}\|^2\big)^{-1}/Z^{(t)}$（$i\ne j$），$q_{ii}^{(t)}=0$<br>
  &nbsp;&nbsp;&nbsp;&nbsp;$y_i^{(t+1)}\leftarrow y_i^{(t)}-h\sum_{j\ne i}\big(\alpha p_{ij}-q_{ij}^{(t)}\big)\,q_{ij}^{(t)}Z^{(t)}\,\big(y_i^{(t)}-y_j^{(t)}\big)$，$i=1,\dots,n$<br>
  <strong>3.</strong> 輸出二維嵌入 $Y=\{y_1^{(T)},\dots,y_n^{(T)}\}$。''')

    algo_text = r'''
  <h3 id="w07-tsne-algo">一步一步更新：講義的演算法</h3>
  <p>$P$ 由資料算一次就固定，每一輪只重算低維的 $q_{ij}$ 與 $Z$。更新式就是上面的負梯度：
  $q_{ij}Z=(1+\|y_i-y_j\|^2)^{-1}$，梯度裡的常數 4 併進了步長 $h$。</p>
''' + algo + r'''
  <p>唯一的新東西是 <strong>$\alpha$</strong>。它只乘在 $p_{ij}$ 上，也就是只放大<strong>吸引項</strong>，斥力不變。
  這和把步長 $h$ 調大不同：$h$ 會把吸引和排斥一起放大，$\alpha$ 只改變兩者的比例，讓高維的鄰居先快速聚在一起。
  講義在參數說明裡把最佳化分成兩個階段：前期的 <strong>early exaggeration</strong> 用 $\alpha&gt;1$，
  之後回到 $\alpha=1$ 做正常的最佳化。下面的元件照這個做法：前 50 步用滑桿的 $\alpha$，第 51 步起自動恢復 $\alpha=1$。</p>
'''

    algo_detail = detail("w07-detail-tsne-algorithm", "演算法的出處、early exaggeration 的典型值與理論保證", r'''
<h3>這個演算法框從哪裡來</h3>
<p>講義的演算法框對應 Arora、Hu、Kothari（2018，完整版 arXiv:1803.01768）的 Algorithm 1：初始化在 $[-0.01,0.01]^2$、$Z^{(t)}$ 對全部 $i\ne j$ 加總，都和講義一致。原文把步長寫成 $h/4$，所以框裡沒有梯度的常數 4。原文的寫法是 $+h\sum_j(\alpha p_{ij}-q_{ij})q_{ij}Z(y_j-y_i)$，把 $y_i-y_j$ 換成 $y_j-y_i$ 後與講義的負號寫法完全相同，都是梯度下降。為了分析方便，這個版本整個過程 $\alpha$ 固定、沒有 momentum；實務上的套件會加 momentum，並把 early exaggeration 只用在前期。</p>
<h3>early exaggeration 用多大、用多久</h3>
<p>各來源的設定不同，不是單一數字：</p>
''' + table(["來源", "α", "用在哪幾輪"], [
        ["van der Maaten 與 Hinton（2008）原始論文", "4", "前 50 輪"],
        ["Barnes–Hut t-SNE（2014）、scikit-learn 預設", "12", "前 250 輪"],
    ]) + r'''
<p>課程 Lab 用 scikit-learn 跑 digits 時，輸出先列出「前 250 輪的 early exaggeration 階段」之後的 KL，再列出 1000 輪後的 KL。前者用的是被放大過的 $P$，所以數字很大，不能和最後的值直接比較。</p>
<h3>理論上能保證什麼</h3>
<p>講義說 t-SNE 的理論保證越來越多，並連到兩篇論文。Linderman 與 Steinerberger 證明：資料分成夠清楚的群、參數選得合適時，early exaggeration 階段會把每一群收成一團；他們的分析要求 $\alpha h$ 大約在 $n/10$ 的量級，太大（接近 $n$）則會發散。Arora 等人進一步證明不同的群不會被合併。這些結果都需要很強的假設（群內距離集中、群間夠遠、群的大小相近），不是說任意資料畫出來的團都是真的群。</p>
''' + links([(URL["arora"], "Arora、Hu、Kothari（2018）"),
              (URL["linderman"], "Linderman 與 Steinerberger：Clustering with t-SNE, provably")]))

    grad_proof = proof("w07proof-tsne", "t-SNE 的梯度與吸引／排斥兩項", r'''
<p>先補正文用到的下界：$\sum_jp_{ij}=\frac{1}{2n}\big(\sum_jp_{j\mid i}+\sum_jp_{i\mid j}\big)=\frac{1}{2n}\big(1+\sum_jp_{i\mid j}\big)\ge\frac{1}{2n}$，因為每一列條件機率加總為 1，而 $p_{i\mid j}\ge0$。</p>
<p>固定 $P$，令 $w_{ij}=(1+\|y_i-y_j\|^2)^{-1}$、$q_{ij}=w_{ij}/Z$、$Z=\sum_{k\ne l}w_{kl}$。因為 $\sum_{i\ne j}p_{ij}=1$，</p>
$$C=\sum_{i\ne j}p_{ij}\log p_{ij}-\sum_{i\ne j}p_{ij}\log w_{ij}+\log Z.$$
<p>第一項與 $y$ 無關。對第二項，$\partial\log w_{ij}/\partial y_i=-2w_{ij}(y_i-y_j)$；$y_i$ 出現在有序配對 $(i,j)$ 與 $(j,i)$ 兩次，且 $p_{ij}=p_{ji}$，所以</p>
$$\frac{\partial}{\partial y_i}\Big(-\sum_{k\ne l}p_{kl}\log w_{kl}\Big)=4\sum_{j\ne i}p_{ij}w_{ij}(y_i-y_j).$$
<p>對第三項，$\partial Z/\partial y_i=-4\sum_{j\ne i}w_{ij}^2(y_i-y_j)$，除以 $Z$ 得 $-4\sum_{j\ne i}q_{ij}w_{ij}(y_i-y_j)$。兩者相加：</p>
$$\frac{\partial C}{\partial y_i}=4\sum_{j\ne i}(p_{ij}-q_{ij})\,w_{ij}\,(y_i-y_j).$$
<p>代入 $w_{ij}=q_{ij}Z$ 就是正文的兩項。若把吸引項的 $p_{ij}$ 換成 $\alpha p_{ij}$，得到講義更新式裡的方向；當 $\alpha\ne1$ 時，它已經不是原本 KL 的梯度，而是把目標裡吸引那一項放大 $\alpha$ 倍（$-\alpha\sum p_{ij}\log w_{ij}+\log Z$）之後的梯度；它也不等於直接把 $P$ 換成 $\alpha P$ 的 KL（那會連 $\log Z$ 一起放大）。所以前期之後要恢復 $\alpha=1$。</p>
''')

    widget_text = r'''
  <p>下面的元件把這個更新式拆開來看。圖上 24 個點來自 10 維空間的 3 群（顏色是真實群別，只用來上色），$P$ 用 perplexity 4 先算好。
  點一下圖上的點（或按「換一個點 i」）選定 $y_i$，從它出發畫三支箭頭：</p>
  $$\underbrace{h\,\alpha\sum_{j\ne i}p_{ij}w_{ij}(y_j-y_i)}_{\text{吸引（綠）}}
    +\underbrace{h\sum_{j\ne i}q_{ij}w_{ij}(y_i-y_j)}_{\text{排斥（紅）}}
    =\underbrace{y_i^{(t+1)}-y_i^{(t)}}_{\text{這一步的位移（橘）}}.$$
  <p>先在第 0 步把 $\alpha$ 從 12 拉到 1 再拉回來：綠箭頭隨 $\alpha$ 等比例伸縮，紅箭頭不動，
  橘箭頭是兩者重新相加的結果，方向會轉，長度不一定跟著變長（吸引與排斥可能互相抵銷）。
  再按「跑 50 步」，看三群怎麼先各自聚攏，第 51 步恢復 $\alpha=1$ 之後又怎麼稍微散開。</p>
'''

    params = r'''
  <h3 id="w07-tsne-params">五個參數</h3>
  <p>講義列了五個控制最佳化、因此也影響嵌入品質的參數：</p>
''' + table(["參數", "作用"], [
        ["Perplexity $k$", "大致是每一點的有效鄰居數。越大，每點的鄰居分佈攤得越廣、對小結構越不敏感；一般取 5 到 50。"],
        ["Early exaggeration 係數", "前期把 $p_{ij}$ 乘上這個係數，讓演算法先用夠大的 $q_{ij}$ 去配大的 $p_{ij}$。可加快收斂；係數越大，自然的群之間空出的間隔越大。"],
        ["學習率", "太小會卡在不好的局部最小；太大會讓 KL 在最佳化中不降反升。opt-SNE 的經驗法則是取「樣本數 ÷ early exaggeration 係數」。"],
        ["最大迭代次數", "通常設得夠大就好，不太需要調。"],
        ["Angle", "只用在 Barnes–Hut 近似（精確版不用）。角度越大，越大的一片區域會被近似成一個點：速度快，但比較不準。"],
    ]) + r'''
  <p>和其他流形學習方法一樣，t-SNE 靠距離判斷誰是鄰居，所有特徵要先放到同一個尺度。</p>
'''

    perp_detail = detail("w07-detail-perplexity", "Perplexity 怎麼決定每個點的 $\\sigma_i$", r'''
<p>講義附錄給了 perplexity 的定義：</p>
$$k=2^{H(P_i)},\qquad H(P_i)=-\sum_jp_{j\mid i}\log_2p_{j\mid i}.$$
<p>$H(P_i)$ 是點 $i$ 鄰居分佈的熵（以位元計）。SNE 對每個點用<strong>二分搜尋</strong>調整 $\sigma_i$，直到 $H(P_i)=\log_2k$。$\sigma_i$ 越大，高斯核越寬，鄰居機率攤得越平，熵與 perplexity 都隨之單調增加。</p>
<p>為什麼叫「有效鄰居數」？如果 $p_{j\mid i}$ 恰好平均分給 $m$ 個點、其他點都是 0，熵是 $\log_2m$，perplexity 就是 $m$。實際的權重不平均，所以 perplexity 是「近鄰數 $k$ 的連續版本」，不是硬性只看 $k$ 個點。也因為用的是高斯核，落在鄰域外的點機率掉得很快，鄰域的大小完全由 $\sigma_i$ 決定。</p>
<p>固定 perplexity 等於要求每個點都有差不多同樣多的有效鄰居：密集處的 $\sigma_i$ 小、稀疏處的 $\sigma_i$ 大。這是 t-SNE 會把不同密度「拉平」的根源，後面的注意事項會用到。</p>
<h3>學習率的兩種慣例</h3>
<p>講義的「樣本數 ÷ early exaggeration 係數」來自 opt-SNE，適用於梯度<strong>不含</strong>常數 4 的實作（FIt-SNE、openTSNE、bhtsne）。scikit-learn 的梯度含 4，<code>learning_rate='auto'</code> 取 $\max(N/\text{early\_exaggeration}/4,\,50)$；Kobak 與 Berens 也提醒，換算到 scikit-learn 要再除以 4。課程 Lab 用的就是 <code>'auto'</code>。</p>
''' + links([(URL["opentsne"], "openTSNE：t-SNE 的演算法說明"), (URL["optsne"], "opt-SNE（GitHub）"),
              (URL["smallvis"], "smallvis：perplexity 與最佳化的實驗")]))

    lab_cards = lab("t-SNE 的設定（Lab）", 74) + lab("對 digits 做 t-SNE", 75, 75,
        note="digits 有 1797 張 8×8 影像，攤平成 64 維。<code>init=\"pca\"</code> 用 PCA 的座標當起點；"
             "第一個 KL 是 early exaggeration 階段用放大過的 P 算的，不能和最後的 0.754 直接比較。")
    lab_cards += lab("openTSNE 的同一個設定", 78,
                     note="Lab 接著用 openTSNE 跑同一份資料（儲存格 79）：它的輸出把兩個階段分開列出，"
                          "先以 exaggeration=12 跑 250 輪，再以 exaggeration=1 跑 500 輪，正好對應講義說的兩階段最佳化。")
    lab_cards += lab("PHATE 降維", 98,
                     note="Lab 最後介紹 PHATE（儲存格 96–99）：它用擴散過程描述資料點之間的親和力，適合呈現連續的軌跡結構。")
    lab_detail = detail("w07-detail-manifold-lab", "方法示範與原 Lab", lab_cards)

    digits_text = r'''
  <p>下面是課程 Lab 的 digits 資料。同一批 1797 張手寫數字，用 PCA 與兩種 perplexity 的 t-SNE 壓到二維；
  顏色是真實數字，沒有參與計算。PCA 的線性投影把許多數字混在一起，t-SNE 則分出清楚的團。</p>
'''

    q_tsne = quiz("qTsne", "QUIZ · t-SNE 的讀法",
                  "一張 t-SNE 圖上，A 團與 B 團距離很遠，A 團看起來比 B 團大三倍。可以下什麼結論？", [
                      (True, "圖無法單獨支持這些推論：t-SNE 不保證保留團的大小與團間距離",
                       "對。t-SNE 只在意局部的鄰居關係：密度不被保留，全域結構也不保證。要判斷團的大小或遠近，得回到原始特徵去檢查。"),
                      (False, "A 群的樣本數大約是 B 群的三倍",
                       "不對。團在圖上的面積和樣本數無關，也不代表原始的分散程度；要知道樣本數就去數點。"),
                      (False, "A 與 B 距離遠，代表它們在原始 64 維空間裡也離得很遠",
                       "不對。t-SNE 不要求圖上的群間距離等於原始距離。若需要全域距離資訊，應另外在原始空間檢查。"),
                  ])

    caveats = r'''
  <h3 id="w07-tsne-caveats">注意事項</h3>
  <p><strong>Perplexity 要小心選。</strong>不同的 perplexity 會給出差異很大、呈現不同結構的圖。上面的 digits 元件切換 5 與 30 就看得到。</p>
  <p><strong>嵌入後的座標沒有意義，全域結構不被保留</strong>，而且每次跑的結果可能不同。用 PCA 的座標初始化（<code>init='pca'</code>，課程 Lab 就是這樣設）可以減輕這個問題。</p>
  <p><strong>密度也不被保留。</strong>圖上團的大小與緊密程度，不能拿來推論原始資料的分散程度。</p>
  <p><strong>不適合一般的降維。</strong>嵌入維度超過二、三維時效果不好。精確版每一輪都要處理全部 $n^2$ 個點對；Barnes–Hut t-SNE 把成本降到 $O(n\log n)$，但只適用於三維以下的嵌入；FIt-SNE 或 UMAP 可以處理更大的資料。</p>
  <p><strong>新資料點</strong>可以用 parametric t-SNE 加進既有的嵌入。</p>
  <p>t-SNE 很擅長呈現局部結構，是視覺化最好的工具之一；但雜訊也可能看起來像有結構，真的群也可能沒被看出來，所以一般<strong>不拿 t-SNE 來分群</strong>。UMAP 則可以當成前處理的方法。</p>
'''

    reading_detail = detail("w07-detail-tsne-reading", "讀 t-SNE 圖的三個陷阱：密度、雜訊與初始化", r'''
<p>講義連到 distill 的〈How to Use t-SNE Effectively〉，它用一連串模擬說明哪些東西不能從圖上讀：</p>
<ul>
<li><strong>團的大小沒有意義。</strong>兩群原始的分散程度差 10 倍，在 t-SNE 圖上卻可能看起來一樣大。原因就是每點的 $\sigma_i$ 依局部密度調整：這是設計使然，t-SNE 會把密的團撐開、把稀疏的團縮小。</li>
<li><strong>團與團的距離不一定有意義。</strong>群之間的距離比例在低 perplexity 下可能完全看不出來；資料點變多時，perplexity 也得跟著調大。</li>
<li><strong>雜訊也會長出團。</strong>perplexity 很小（例如 2）時，純雜訊的資料也可能畫出看似成群的結構。</li>
</ul>
<p>Kobak 與 Berens 的單細胞資料研究則說明了<strong>初始化</strong>的作用：用 PCA 的座標當起點，可以把資料的全域排列注入嵌入中，而且結果可以重現。最佳化主要改變細部，群與群的相對位置大多由初始化決定。他們也對「UMAP 保留全域結構比 t-SNE 好」這個常見說法持保留態度。</p>
<p>講義還列了一個互動展示（dash-tsne），那個應用程式已經下架；smallvis 網站有大量不同參數的實驗可以對照。</p>
''' + links([(URL["distill"], "distill：How to Use t-SNE Effectively"),
              (URL["kobak"], "Kobak 與 Berens（2019）：The art of using t-SNE"),
              (URL["smallvis"], "smallvis 的實驗")]))

    speed_detail = detail("w07-detail-tsne-speed", "加速與新資料：Barnes–Hut、FIt-SNE、parametric t-SNE 與 UMAP", r'''
<h3>為什麼要加速</h3>
<p>精確的 t-SNE 每一輪要處理全部點對：每個 $y_i$ 都要加總其他 $n-1$ 點的作用力，在 $M$ 維的嵌入裡是 $O(Mn^2)$。<strong>Barnes–Hut t-SNE</strong>（van der Maaten 2014）把梯度的兩項分開加速。</p>
<p><strong>吸引項靠近鄰。</strong>$p_{j\mid i}$ 隨距離以高斯的速度衰減，遠點的值幾乎是 0。Barnes–Hut t-SNE 只對每點最近的 $\lfloor 3u\rfloor$ 個鄰居計算 $p_{j\mid i}$（$u$ 是 perplexity；scikit-learn 取 $\min(n-1,\lfloor 3u+1\rfloor)$ 個），其餘設為 0，吸引項就只剩 $O(un)$ 項。原始的 t-SNE 沒有用近鄰搜尋，它對所有點對都算 $p_{j\mid i}$；perplexity 決定的是 $\sigma_i$，也就是有效鄰居大約有幾個，不是只取 $k$ 個鄰居。</p>
<p><strong>斥力項靠空間樹。</strong>$q_{ij}$ 用重尾的 t 分佈，遠處的點加起來仍有不小的斥力，不能直接丟掉。Barnes–Hut 把低維嵌入放進四元樹（二維）或八元樹（三維），一團夠遠、夠小的點就用它們的中心代表，乘上點數算一次，成本降到約 $O(n\log n)$；講義說的 angle 參數就是「多遠、多小才能這樣近似」的門檻。樹的每個節點沿每一維對半切，有 $2^M$ 個子格：二維 4 個、三維 8 個、十維就是 1024 個。原論文說推廣到更高維不實際，因為樹的大小隨維度指數成長，所以 scikit-learn 在 <code>n_components</code> 大於 3 時直接報錯，要改用 <code>method='exact'</code>。輸入資料不必是稠密矩陣：兩種方法都接受 CSR 稀疏矩陣。scikit-learn 1.6 的預設 <code>init='pca'</code> 還不支援稀疏輸入，要改成 <code>init='random'</code>；1.8 已取消這個限制。</p>
<p><strong>FIt-SNE</strong> 用插值加上快速傅立葉轉換（FFT）近似斥力，成本約與 $n$ 成正比，但只支援一維與二維的嵌入。這些方法改變的是數值近似，讀圖的限制不變。</p>
<h3>新資料怎麼放進來</h3>
<p>標準的 t-SNE 直接把每個 $y_i$ 當成自由參數最佳化，沒有一個從 $x$ 算出 $y$ 的函數，所以 scikit-learn 的 <code>TSNE</code> 沒有 <code>transform()</code>。<strong>Parametric t-SNE</strong>（van der Maaten 2009）改用一個神經網路 $y=f_\theta(x)$，以同樣的目標訓練 $\theta$，訓練完就能直接把新的 $x$ 映射進去；這也是講義說「可以用 parametric t-SNE 加入新資料點」的意思。</p>
<h3>UMAP 與分群</h3>
<p>UMAP 有 <code>transform()</code>，可以先在訓練資料上擬合、再轉換測試資料，所以能放進監督式學習的流程（見下面的 Lab）。UMAP 官方文件也有一頁討論「先用 UMAP 降維再分群」，文件自己也說這種用法有爭議、要小心使用。它的 MNIST 例子是：先用 PCA 降到 50 維再跑 HDBSCAN，和真實數字的一致程度（ARI）只有 0.054，而且大多數點被標成雜訊；改成先用 UMAP 降到 2 維再跑 HDBSCAN，ARI 提高到 0.924。這與講義「一般不用 t-SNE 分群，但 UMAP 可以當前處理」的說法一致。</p>
''' + lab("把資料切成訓練與測試", 83) + lab("不降維：SVC 與 KNN 的測試正確率", 84, 84)
        + lab("只用訓練資料擬合 UMAP", 86) + lab("用 UMAP 的二維座標訓練分類器", 89)
        + lab("用同一個 UMAP 轉換測試資料後的正確率", 94, 94,
              note="SVC 從 0.62 升到約 0.98；KNN 本來就很高。這是有 y 的監督式評估，UMAP 本身沒有用到標籤。")
        + links([(URL["bhtsne"], "Barnes–Hut t-SNE（JMLR 2014）"), (URL["fitsne"], "FIt-SNE（GitHub）"),
                 (URL["ptsne"], "Parametric t-SNE（AISTATS 2009）"), (URL["umap"], "UMAP 文件"),
                 (URL["umap_clust"], "UMAP：Using UMAP for Clustering")]))

    return "\n".join([
        intro, methods_detail, tsne_intro, tsne_kernel, concept_qa, grad_proof,
        algo_text, algo_detail, widget_text, FX_VIZ, params, perp_detail,
        digits_text, digits_viz, lab_detail, q_tsne, caveats, reading_detail, speed_detail,
    ])


def build(old):
    return {"completion": _completion(old), "manifold": _manifold(old)}


# ───────────────────────────── 新元件 JS ─────────────────────────────

JS = r"""
/* ---------- 流形學習：t-SNE 的吸引力與斥力（講義 p.47 的更新式） ---------- */
/* PURE BEGIN（不碰 DOM；verify/test_w07fx.py 會單獨抽出這段比對 numpy） */
const w07fxEE = 50;            /* 前 50 步用滑桿的 α，之後恢復 α = 1 */
const w07fxCAP = 3;            /* 安全截斷：單步位移上限；選單的 h ≤ 5 在這份資料上不會觸發（verify/test_w07fx.py） */
function w07fxQ(Y) {
  const n = Y.length, W = [];
  let Z = 0;
  for (let i = 0; i < n; i++) {
    const row = new Array(n).fill(0);
    for (let j = 0; j < n; j++) {
      if (i === j) continue;
      const dx = Y[i][0] - Y[j][0], dy = Y[i][1] - Y[j][1];
      row[j] = 1 / (1 + dx * dx + dy * dy);
      Z += row[j];
    }
    W.push(row);
  }
  return { W: W, Z: Z };
}
/* 講義 p.47：y_i ← y_i − h Σ_j (α p_ij − q_ij) q_ij Z (y_i − y_j)，其中 q_ij Z = w_ij */
function w07fxStepY(Y, P, a, h) {
  const n = Y.length, Q = w07fxQ(Y), out = [];
  let capped = false;
  for (let i = 0; i < n; i++) {
    let gx = 0, gy = 0;
    for (let j = 0; j < n; j++) {
      if (i === j) continue;
      const w = Q.W[i][j], c = (a * P[i][j] - w / Q.Z) * w;
      gx += c * (Y[i][0] - Y[j][0]);
      gy += c * (Y[i][1] - Y[j][1]);
    }
    let dx = -h * gx, dy = -h * gy;
    const L = Math.hypot(dx, dy);
    if (L > w07fxCAP) { dx *= w07fxCAP / L; dy *= w07fxCAP / L; capped = true; }
    out.push([Y[i][0] + dx, Y[i][1] + dy]);
  }
  return { Y: out, capped: capped };
}
function w07fxKLof(Y, P) {
  const Q = w07fxQ(Y);
  let kl = 0;
  for (let i = 0; i < Y.length; i++) {
    for (let j = 0; j < Y.length; j++) {
      if (i !== j && P[i][j] > 0) kl += P[i][j] * Math.log(P[i][j] * Q.Z / Q.W[i][j]);
    }
  }
  return kl;
}
/* 從 y_i 出發的吸引、排斥（都已乘上 h），和為這一步的位移 */
function w07fxForces(Y, P, i, a, h) {
  const Q = w07fxQ(Y), A = [0, 0], R = [0, 0];
  for (let j = 0; j < Y.length; j++) {
    if (j === i) continue;
    const w = Q.W[i][j], q = w / Q.Z, dx = Y[j][0] - Y[i][0], dy = Y[j][1] - Y[i][1];
    A[0] += h * a * P[i][j] * w * dx; A[1] += h * a * P[i][j] * w * dy;
    R[0] -= h * q * w * dx;           R[1] -= h * q * w * dy;
  }
  return { A: A, R: R, N: [A[0] + R[0], A[1] + R[1]], Z: Q.Z, W: Q.W };
}
/* PURE END */

const w07fxCL = ['#2c3e7a', '#7d3c98', '#5d6d7e'];
let w07fxY = null, w07fxT = 0, w07fxAlpha = 12, w07fxH = 5, w07fxSel = 0;
let w07fxSvc = null, w07fxTimer = null, w07fxGen = 0, w07fxCapped = false;
function w07fxA() { return w07fxT < w07fxEE ? w07fxAlpha : 1; }
function w07fxSetup() {
  w07fxSvc = HC.svg('w07fxSvg', { xd: [-1, 1], yd: [-1, 1], h: 360,
                                  pad: { l: 16, r: 16, t: 30, b: 16 } });
  const host = document.getElementById('w07fxSvg');
  if (host) host.addEventListener('click', ev => {
    if (!w07fxSvc || !w07fxY) return;
    /* 用 getScreenCTM 換回 viewBox 座標：SVG 是 xMidYMid meet，畫面變寬時左右會留白 */
    const m = host.getScreenCTM();
    if (!m) return;
    const pt = host.createSVGPoint();
    pt.x = ev.clientX; pt.y = ev.clientY;
    const v = pt.matrixTransform(m.inverse());
    let best = 0, bd = Infinity;
    w07fxY.forEach((y, i) => {
      const d = Math.hypot(w07fxSvc.X(y[0]) - v.x, w07fxSvc.Y(y[1]) - v.y);
      if (d < bd) { bd = d; best = i; }
    });
    w07fxSel = best;
    w07fxRender();
  });
}
function w07fxArrow(g, x0, y0, vx, vy, k, color, sw) {
  const s = w07fxSvc;
  const dx = vx * k, dy = -vy * k;             /* SVG 的 y 軸朝下；不逐支截長，長度一律照共同比例尺 */
  const L = Math.hypot(dx, dy);
  if (L < 0.5) return;
  const x1 = x0 + dx, y1 = y0 + dy, ux = dx / L, uy = dy / L, hs = Math.min(9, 0.45 * L);
  s.add('line', { x1: x0, y1: y0, x2: x1, y2: y1, stroke: color, 'stroke-width': sw,
                  'stroke-linecap': 'round' }, g);
  s.add('polygon', { points: [x1, y1, x1 - hs * ux + hs * 0.5 * uy, y1 - hs * uy - hs * 0.5 * ux,
                              x1 - hs * ux - hs * 0.5 * uy, y1 - hs * uy + hs * 0.5 * ux].join(','),
                     fill: color }, g);
}
function w07fxRender() {
  const s = w07fxSvc, F = FRAMES_w07fx, Y = w07fxY;
  if (!s || !Y) return;
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  Y.forEach(p => { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); });
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  const r = Math.max(x1 - x0, y1 - y0, 1e-9) / 2 * 1.3;
  s.domain([cx - r * s.iw / s.ih, cx + r * s.iw / s.ih], [cy - r, cy + r]);
  const g = s.clearLayer('fx');
  s.add('rect', { x: s.X(s.xd[0]), y: s.Y(s.yd[1]), width: s.iw, height: s.ih, rx: 6,
                  fill: '#fff', stroke: HC.tok.cardBorder }, g);
  const a = w07fxA(), i = w07fxSel;
  const amax = w07fxT < w07fxEE ? 12 : 1;     /* 一般階段 α 固定為 1，滑桿不再作用 */
  const f = w07fxForces(Y, F.P, i, a, w07fxH), f1 = w07fxForces(Y, F.P, i, 1, w07fxH),
        f12 = w07fxForces(Y, F.P, i, amax, w07fxH);
  /* 所選點到高維最強的三個鄰居：細灰線 */
  const order = F.P[i].map((v, j) => [v, j]).filter(t => t[1] !== i).sort((u, v) => v[0] - u[0]);
  order.slice(0, 3).forEach(t => s.seg(Y[i][0], Y[i][1], Y[t[1]][0], Y[t[1]][1],
                                       { stroke: HC.tok.muted, sw: 1, dash: '3 3' }, g));
  Y.forEach((p, j) => s.dot(p[0], p[1], { r: j === i ? 7 : 4.6, fill: w07fxCL[F.labels[j] % 3],
                                          stroke: j === i ? HC.tok.ink : '#fff', sw: j === i ? 2.4 : 1 }, g));
  /* 共同比例尺：early exaggeration 階段取目前位置下 α = 12 的吸引、斥力，以及 α = 1 與 α = 12 的合力四者最長者，
     讓整段滑桿都畫得下；比例尺不隨目前的 α 改變，所以調 α 時只有綠箭頭等比例伸縮。
     一般階段 α 固定為 1，改以 α = 1 的三支箭頭定比例尺。 */
  const ref = Math.max(Math.hypot(f12.A[0], f12.A[1]), Math.hypot(f12.R[0], f12.R[1]),
                       Math.hypot(f1.N[0], f1.N[1]), Math.hypot(f12.N[0], f12.N[1]), 1e-12);
  const k = 140 / ref;
  const px = s.X(Y[i][0]), py = s.Y(Y[i][1]);
  w07fxArrow(g, px, py, f.A[0], f.A[1], k, '#1a6b4a', 3);
  w07fxArrow(g, px, py, f.R[0], f.R[1], k, '#c0392b', 3);
  w07fxArrow(g, px, py, f.N[0], f.N[1], k, '#f39c12', 4);
  s.txtPx(s.pad.l + 4, 20, '第 ' + w07fxT + ' 步 · ' + (w07fxT < w07fxEE ? 'early exaggeration（α = ' + a + '）' : '一般階段（α = 1）')
          + ' · 座標本身沒有單位', { cls: 'axtitle' }, g);
  const nb = order[0][1];
  $('w07fxStepN').textContent = String(w07fxT);
  $('w07fxPhase').textContent = w07fxT < w07fxEE ? 'early exaggeration：前 ' + w07fxEE + ' 步（已走 ' + w07fxT + ' 步）' : '一般階段';
  $('w07fxAlphaNow').textContent = String(a);
  $('w07fxZ').textContent = HC.fmt(f.Z, 2);
  $('w07fxKL').textContent = HC.fmt(w07fxKLof(Y, F.P), 4);
  $('w07fxAttr').textContent = Math.hypot(f.A[0], f.A[1]).toExponential(2);
  $('w07fxRep').textContent = Math.hypot(f.R[0], f.R[1]).toExponential(2);
  const q = f.W[i][nb] / f.Z;
  $('w07fxNbr').textContent = '第 ' + (nb + 1) + ' 點（' + (F.labels[nb] === F.labels[i] ? '同一群' : '不同群') + '）';
  $('w07fxPij').textContent = F.P[i][nb].toExponential(2);
  $('w07fxQij').textContent = q.toExponential(2);
  $('w07fxDiff').textContent = (a * F.P[i][nb] - q).toExponential(2);
  setStatus('w07fxStatus', w07fxCapped
    ? '這一步有點的位移超過上限，已截短。步長太大時更新會震盪，試著把 h 調小。'
    : (w07fxT === 0
      ? '第 0 步：24 個點還擠在 [−0.01, 0.01]² 的小方格裡。選定的是第 ' + (i + 1) + ' 點；拉動 α 看綠箭頭的變化，再按「單步」。'
      : '第 ' + w07fxT + ' 步：橘箭頭是第 ' + (i + 1) + ' 點下一步的位移。'
        + (w07fxT < w07fxEE ? 'α = ' + a + ' 放大了綠色的吸引。' : 'α 已恢復為 1，吸引和排斥回到原本的比例。')));
}
function w07fxStep() {
  if (!w07fxY) return false;
  const r = w07fxStepY(w07fxY, FRAMES_w07fx.P, w07fxA(), w07fxH);
  if (!r.Y.every(p => Number.isFinite(p[0]) && Number.isFinite(p[1]))) { w07fxReset(); return false; }
  w07fxY = r.Y; w07fxT += 1; w07fxCapped = r.capped;
  w07fxRender();
  return true;
}
function w07fxRun() {
  const gen = ++w07fxGen;
  if (w07fxTimer) clearTimeout(w07fxTimer);
  let left = 50;
  const tick = () => {
    if (gen !== w07fxGen) return;
    if (left-- > 0 && w07fxStep()) w07fxTimer = setTimeout(tick, 40);
    else w07fxTimer = null;
  };
  tick();
}
function w07fxSetAlpha() {
  w07fxAlpha = parseInt($('w07fxAlpha').value, 10);
  $('w07fxAlphaVal').textContent = String(w07fxAlpha);
  w07fxRender();
}
function w07fxSetH() {
  w07fxH = parseFloat($('w07fxH').value) || 5;
  w07fxRender();
}
function w07fxNext() { w07fxSel = (w07fxSel + 1) % FRAMES_w07fx.n; w07fxRender(); }
function w07fxReset() {
  w07fxGen += 1;
  if (w07fxTimer) { clearTimeout(w07fxTimer); w07fxTimer = null; }
  w07fxY = FRAMES_w07fx.Y0.map(p => p.slice());
  w07fxT = 0; w07fxCapped = false;
  w07fxRender();
}
w07fxSetup();
w07fxReset();
"""
