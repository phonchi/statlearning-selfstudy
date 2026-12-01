"""第 12 章整節重寫 A：prologue、pca、biplot、lowrank、pve、scaling。

正文來源：講義 12、ISLP §12.1–12.2、課程 Lab；講義連結與其他補充只放收合。規格見
tools/verification/ch12-unsup-deepen-20261201/consult/synthesis.md。
"""
from unsup_common import (SEC, URL, detail, grab_details, grab_quiz, grab_viz, info, lab, links, proof,
                          qa_wrap, quiz, table)

JS = ""


def _rep(s, old, new):
    """恰好替換一次；找不到就報錯（上游改了要第一時間知道）。"""
    if s.count(old) != 1:
        raise ValueError(f"要替換的字串出現 {s.count(old)} 次：{old[:40]}")
    return s.replace(old, new)


# ───────────────────────────── prologue ─────────────────────────────

def _prologue(old):
    B = old["prologue"]
    q_why = grab_quiz(B, "qWhy")

    intro = r'''
  <p>前面十幾週，每一章都有一個 <span class="orange">y</span>：每筆資料同時有特徵 $X_1,\dots,X_p$
  和反應變數 $Y$，目標是用 $X$ 預測 $Y$。有了 $Y$，就能切測試集、算 MSE 或錯誤率，
  <strong>「哪個模型比較好」有客觀答案</strong>。</p>

  <p>這一章把 $Y$ 拿掉，手上只剩 $X_1,\dots,X_p$。這時候不談預測，因為沒有指定要預測的反應變數 $Y$；
  問題變成<strong>這批資料本身有什麼結構</strong>：能不能用兩個座標軸就把 6830 個基因的樣本畫在紙上？
  64 個細胞株是不是可以分成幾個自然的群？</p>

  <h3>為什麼要學沒有標籤的方法</h3>
  <ul>
    <li><strong>沒有標籤的資料容易取得得多。</strong>儀器或電腦直接產生的資料不用人工處理；
    標籤卻要準備標註手冊、定義類別、雇人標記、做標註介面與儲存流程。</li>
    <li><strong>有些資料本來就很難標。</strong>例如一則影評整體算正面還是負面，連人都不一定說得準。</li>
    <li><strong>認知上的動機。</strong>動物和嬰兒學習時，絕大部分的經驗都沒有人告訴它「答案」。</li>
  </ul>

  <p>代價是<strong>非監督式學習比監督式主觀得多</strong>：沒有「預測 $Y$」這種簡單的目標，
  也就沒有一個大家都同意的分數。它通常是<strong>探索式資料分析</strong>（exploratory data analysis）的一部分，
  產出的是值得進一步檢驗的假設。即使如此，它的應用愈來愈廣：依基因表現把癌症病人分成亞群、
  依瀏覽與購買紀錄把顧客分群、依觀眾評分把電影分組，或依相似使用者的點擊紀錄設計搜尋引擎。</p>
'''

    goals = r'''
  <h3>非監督式學習的四個目標</h3>
''' + table(["目標", "在做什麼", "本頁對應"], [
        ["降維", "加速訓練、減輕維度詛咒，也讓高維資料能畫出來看",
         SEC("pca", "PCA") + "、" + SEC("manifold", "t-SNE")],
        ["分群", "資料分析、推薦系統、搜尋引擎、半監督式學習、影像分割，也能當降維", SEC("kmeans", "K-means") + "、"
         + SEC("hclust", "階層式") + "、" + SEC("density", "DBSCAN")],
        ["異常偵測", "先學「正常」資料長什麼樣，再找出異常的樣本，例如產線上的瑕疵品或時間序列的新趨勢",
         "分群與密度估計的延伸用途"],
        ["密度估計", "估計資料的機率密度函數；落在密度很低區域的樣本可能是異常，也能用於分析、視覺化與生成新資料",
         "見下方收合"],
    ])

    families = r'''
  <h3>本章的兩大類方法</h3>
''' + table(["", "方法", "什麼時候用", "本頁的節"], [
        ["降維與視覺化", "主成分分析（PCA）",
         "最常用的線性投影；可以視覺化，也可以在監督式方法之前當前處理。延伸出" + SEC("completion", "矩陣補全"),
         SEC("pca", "主成分是什麼") + "～" + SEC("completion", "矩陣補全")],
        ["", "t-SNE", "非線性的流形學習，專門用來看資料的局部結構", SEC("manifold", "流形學習與 t-SNE")],
        ["分群", "K-means", "速度快、直覺，適合群數不多的情況", SEC("kmeans", "K-means")],
        ["", "階層式分群", "不必先決定群數，群數很多時也適用", SEC("hclust", "階層式分群")],
        ["", "DBSCAN／HDBSCAN", "不必先決定群數，允許部分點不屬於任何群，適合探索", SEC("density", "密度分群")],
    ]) + r'''
  <p>PCA 與分群都在「化簡資料」，但產出不同：PCA 給每筆資料一組<strong>連續的低維座標</strong>，
  要先決定留幾個主成分；分群給每筆資料一個<strong>離散的群編號</strong>，K-means 與階層式分群要先決定群數或樹切在哪裡。
  兩者的完整對照在 ''' + SEC("kmeans", "K-means") + r''' 一節的開頭。</p>

''' + info("探索結果需要哪些證據", r'''解讀非監督式學習的結果時，要留意<strong>過度解讀</strong>。
  K-means 與階層式分群會把每一筆資料都分進某一群，所以只要拿資料去跑，它們<em>一定</em>會給你群；
  問題是那些群是真的子群，還是只是把雜訊切開。ISLP §12.4.3 的建議是換不同設定多跑幾次，
  看哪些結構每次都出現；報告時把結果當成需要再驗證的假設。''', "warm")

    other = detail("w07-detail-other-goals", "延伸：密度估計、異常偵測與新奇偵測", r'''
<h3>密度估計估的是什麼？</h3>
<p>密度估計從沒有標籤的樣本估計資料背後的機率密度 $\hat f(x)$。估出來之後，可以看分佈有幾個峰、偏向哪一邊，可以畫等高線，也可以從 $\hat f$ 抽樣產生新資料。異常偵測常用「低密度」當線索：同樣大小的小區域裡，$\hat f$ 愈低的地方愈少有樣本出現。不過低密度只是候選，不等於資料一定錯誤；在高維空間，單憑密度值判斷是否「典型」也不可靠。</p>
<h3>估出來的東西可以當 PDF 用嗎？</h3>
<p>可以，前提是它本身是合法的密度：非負且積分為 1。例如核密度估計 $\hat f_h(x)=\frac1{nh^p}\sum_{i=1}^nK\big((x-x_i)/h\big)$，只要核 $K$ 非負、積分為 1、頻寬 $h&gt;0$，$\hat f_h$ 就滿足這兩個條件；高斯混合模型（見 ''' + SEC("kmeans", "K-means") + r''' 一節的收合）也一樣。它是有限樣本的估計，品質受頻寬與樣本數影響，維度一高就很差；計算區間機率仍要對密度積分。</p>
<h3>異常偵測與新奇偵測差在哪？</h3>
<p>兩者都屬於異常偵測，差別在訓練資料的假設。<strong>離群值偵測</strong>（outlier detection）的訓練資料本身就混有異常，要在這批受污染的資料裡把例外找出來；<strong>新奇偵測</strong>（novelty detection）假設訓練資料都是正常的，學好「正常」的樣子之後，再判斷新進的觀測是否偏離。講義第 5 頁把兩者一起歸在異常偵測之下。</p>
<h3>Hinton 的一句話</h3>
<p>講義引用 Geoffrey Hinton 的話：大腦約有 $10^{14}$ 個突觸，人一生卻只活大約 $10^9$ 秒，參數遠比資料多；所以我們一定做了大量的非監督式學習。意思是：一生能拿到的「有標籤經驗」太少，不足以撐起這麼多參數，大部分學習必定來自沒有標籤的資料。</p>
''')

    return intro + goals + families + other + "\n" + q_why


# ───────────────────────────── pca ─────────────────────────────

def _pca(old):
    B = old["pca"]
    spin = grab_viz(B, "w07spinSvg")
    spin = _rep(spin, ' <span class="ic-badge">P03</span>', "")
    spin = _rep(spin, "這就是 P03 那一節要講的另一種解釋。",
                "這就是" + SEC("lowrank", "「另一種解釋」") + "一節要講的內容。")
    lab_pca = grab_details(B, "w07-detail-pca-lab")
    lab_pca = _rep(lab_pca, "</div></div></details>",
                   "</div>\n" + lab("PCA 擬合後的 <code>mean_</code>：資料已置中", 25, 25,
                                    note="<code>StandardScaler</code> 已讓每欄平均為 0，所以 <code>mean_</code> 只剩浮點誤差。"
                                         "這就是正文說「得分平均為 0」的前提：先把每欄置中。")
                   + "</div></details>")

    opening = r'''
  <p>真實資料的訓練樣本通常不會均勻散在所有維度上：有些特徵幾乎是常數，有些特徵彼此高度相關。
  結果是所有樣本都落在高維空間裡一個<strong>低得多的子空間</strong>附近。降維就是要找出這個低維結構，
  同時盡量保留距離、拓撲或密度這類原始空間的性質。</p>

  <p>先想一個很現實的問題：有 $n$ 筆觀測、$p$ 個特徵，想畫散佈圖看資料長什麼樣。
  兩兩畫的話有 $\binom{p}{2}$ 張，$p=10$ 就有 45 張；看不完，而且每一張都只含一小部分資訊。
  我們想要的是一個<strong>低維表示</strong>，用很少幾個座標就留住大部分資訊。</p>

  <p>PCA 用「變異」衡量資訊：觀測值沿某個方向散得愈開，那個方向帶的資訊就愈多。
  它找出一串彼此不相關、<strong>變異最大的線性組合</strong>。除了畫圖，這些組合也可以當成監督式學習的新特徵（第 6 章的主成分迴歸就是這樣用）。</p>

  <h3>第一主成分</h3>
  <p>第一主成分是特徵的<strong>正規化線性組合</strong>中變異最大的那一個：</p>
  $$Z_1=\phi_{11}X_1+\phi_{21}X_2+\cdots+\phi_{p1}X_p,\qquad \sum_{j=1}^p\phi_{j1}^2=1.$$
  <p>係數 $\phi_{11},\dots,\phi_{p1}$ 叫做第一主成分的<strong>負荷量</strong>（loading），合起來是<strong>負荷向量</strong>
  $\phi_1=(\phi_{11},\dots,\phi_{p1})^T$。限制平方和為 1 是必要的：不限制的話，把係數放大就能讓變異數要多大有多大。</p>

  <p>實際計算時先把每一欄<strong>置中</strong>（減掉該欄平均）。第 $i$ 筆觀測在 $\phi_1$ 上的值
  $$z_{i1}=\phi_{11}x_{i1}+\phi_{21}x_{i2}+\cdots+\phi_{p1}x_{ip}$$
  叫做第一主成分的<strong>得分</strong>（score）。因為每一欄的平均都是 0，得分的平均也是 0：
  $\bar z_1=\sum_j\phi_{j1}\bar x_j=0$。所以 $\frac1n\sum_iz_{i1}^2$ 就是得分的樣本變異數，負荷向量要解的問題是</p>
  $$\max_{\phi_{11},\dots,\phi_{p1}}\left\{\frac1n\sum_{i=1}^n\Big(\sum_{j=1}^p\phi_{j1}x_{ij}\Big)^2\right\}
    \quad\text{subject to}\quad\sum_{j=1}^p\phi_{j1}^2=1.$$
  <p>負荷向量 $\phi_1$ 定義特徵空間中<strong>資料變異最大的方向</strong>；把 $n$ 筆觀測投影到這個方向上，
  投影值就是得分 $z_{11},\dots,z_{n1}$。這個問題可以用資料矩陣的奇異值分解或共變異數矩陣的特徵分解求解，
  做法在''' + SEC("scaling", "尺度、符號與計算") + r'''一節。</p>

  <p>下面這個元件把「找最大變異方向」用手轉一遍：拖動角度，看投影後的變異數怎麼變。</p>
'''

    further = r'''
  <h3>第二主成分以後</h3>
  <p>第二主成分是<strong>所有與 $Z_1$ 不相關、同樣滿足 $\sum_j\phi_{j2}^2=1$ 的線性組合中變異最大的那一個</strong>，得分是
  $z_{i2}=\phi_{12}x_{i1}+\phi_{22}x_{i2}+\cdots+\phi_{p2}x_{ip}$。
  要求 $Z_2$ 與 $Z_1$ 不相關，等價於要求方向 $\phi_2$ 與 $\phi_1$ <strong>垂直</strong>；第三個以後依此類推。
  置中後的資料，變異不為 0 的主成分最多有 $\min(n-1,\,p)$ 個。</p>
'''

    adv = detail("w07-detail-pca-advanced", "深入：得分平均為 0、不相關與垂直、主成分個數的上限", r'''
<h3>得分的平均為什麼是 0？</h3>
<p>得分是置中資料的線性組合：$\bar z_m=\frac1n\sum_i\sum_j\phi_{jm}x_{ij}=\sum_j\phi_{jm}\bar x_j$。每欄平均 $\bar x_j=0$，所以 $\bar z_m=0$。這只用到「先置中」，跟負荷向量是不是最佳解無關。反過來，如果拿新資料、用訓練資料的平均置中，新資料的得分平均就不一定是 0。</p>
<h3>不相關為什麼等於垂直？</h3>
<p>以下 $X$ 是置中後的 $n\times p$ 矩陣，$S=X^TX/n$，$v_m$ 是 $S$ 對應特徵值 $\lambda_m$ 的單位特徵向量（''' + SEC("scaling", "尺度、符號與計算") + r''' 一節會說明負荷向量就是它們）。兩組得分 $z_j=Xv_j$、$z_k=Xv_k$ 的樣本共變異數是</p>
$$\frac1nz_j^Tz_k=v_j^TSv_k=\lambda_kv_j^Tv_k.$$
<p>所以方向垂直時得分不相關；反過來，當 $\lambda_k&gt;0$，得分不相關就迫使 $v_j^Tv_k=0$。關鍵在於 $v_k$ 是 $S$ 的特徵向量：任取兩個垂直的方向，投影出來的得分一般是相關的。另外，「不相關」不等於統計獨立，要推到獨立還需要像聯合常態這樣的分佈假設。</p>
<h3>變異不為 0 的主成分為什麼最多 $\min(n-1,p)$ 個？</h3>
<p>置中後每一欄的總和都是 0，也就是 $\mathbf 1^TX=0$：$X$ 的每一欄都落在與 $\mathbf 1$ 垂直的 $n-1$ 維空間裡，所以欄空間（column space，線性代數課本常稱「行空間」）至多 $n-1$ 維。另一方面 $X$ 只有 $p$ 欄，秩也不會超過 $p$。變異大於 0 的主成分個數等於 $\operatorname{rank}(X)\le\min(n-1,p)$。直觀的例子：兩個點不論在幾維空間，置中後都只決定一條直線。</p>
<h3>特徵值相同時</h3>
<p>若兩個特徵值相等，對應的特徵空間裡任一組正交基都是合法的負荷向量，此時主成分不只差正負號，整個子空間可以旋轉；能比較的是那個子空間的投影與累積解釋變異。</p>
''' + links([(URL["se153928"], "為什麼主成分得分互不相關"),
              (URL["se123318"], "為什麼最多 n−1 個主成分")]))

    pf = proof("w07proof-pca", "第 $m$ 個主成分是 $S$ 第 $m$ 大特徵值對應的特徵向量", r'''
<p>設 $S=V\Lambda V^T$，$\lambda_1\ge\cdots\ge\lambda_p\ge0$。任何單位向量都能寫成 $v=Va$，$\sum_ja_j^2=1$，於是</p>
$$v^TSv=\sum_{j=1}^p\lambda_ja_j^2\le\lambda_1\sum_ja_j^2=\lambda_1,$$
<p>等號在 $v=v_1$ 時成立，所以第一負荷向量是最大特徵值的特徵向量，得分變異數就是 $\lambda_1$。再限制 $v\perp v_1$，即 $a_1=0$，同樣的不等式給出上界 $\lambda_2$，在 $v=v_2$ 達到；依此歸納得到第 $m$ 個主成分。</p>
''')

    intrinsic = detail("w07-detail-intrinsic-dim", "環境維度與內在維度：一張手寫「3」有幾維？", r'''
<p>講義用一串手寫數字「3」說明降維。若所有影像都是<strong>同一個字形</strong>只做水平平移、垂直平移與旋轉產生的，那麼每張圖雖然有幾百個像素（每個像素都是輸入空間的一個座標，這叫<strong>環境維度</strong>），能自由變動的卻只有三個參數。描述資料實際變化所需的獨立座標數叫<strong>內在維度</strong>；這個例子的內在維度至多是 3，三種變化都能彼此區分時恰好是 3。</p>
<p>那些像素並沒有消失，只是它們<strong>不能獨立變動</strong>：字形一移動，許多像素會同時一起改變。降維就是要找出這幾個自由度。這些影像通常落在一個彎曲的低維集合上，而不是平坦的子空間，這也是''' + SEC("manifold", "流形學習") + r'''要處理的問題。</p>
''')

    q_pc = quiz("qPc", "QUIZ · 負荷量與得分",
                "USArrests 的 <code>pcaUS.components_</code> 是 4×4、<code>scores</code> 是 50×4。哪個描述正確？", [
                    (True, "<code>components_</code> 的每一列是一個負荷向量（長度 p = 4），<code>scores</code> 的每一列是一個州的四個得分",
                     "對。負荷向量的長度是變數個數 p，得分向量的長度是樣本數 n。<code>components_</code> 是 4 個主成分 × 4 個變數，<code>scores</code> 是 50 個州 × 4 個主成分。"),
                    (False, "<code>components_</code> 的每一列是一個州在四個主成分上的座標",
                     "不對，那是 <code>scores</code> 的一列。<code>components_</code> 跟「州」無關，只描述新座標軸的方向；換一批州、同樣四個變數，形狀仍是 4×4。"),
                    (False, "兩者都是 50×4，因為 PCA 對每一筆資料各算一組負荷量",
                     "不對。負荷量是整批資料共用的一組係數（座標軸只有一組），每筆資料有自己的得分。"),
                ])

    return (opening + spin + further + adv + "\n" + pf + "\n" + intrinsic + "\n" + lab_pca + "\n" + q_pc)


# ───────────────────────────── biplot ─────────────────────────────

def _biplot(old):
    B = old["biplot"]
    bi = grab_viz(B, "w07biSvg")
    bi = _rep(bi, "CA／NV／FL（犯罪率高）、ND（犯罪率低）", "CA／NV／FL（逮捕率高）、ND（逮捕率低）")
    bi = _rep(bi, "HI（都市化高但犯罪低）", "HI（都市化高但逮捕率低）")
    q_bi = grab_quiz(B, "qBi")
    q_bi = _rep(q_bi, "對三個犯罪變數的負荷", "對三個逮捕變數的負荷")
    q_bi = _rep(q_bi, "PC1 主要綜合犯罪程度", "PC1 主要綜合逮捕率")

    body = r'''
  <p>先看一個只有兩個變數的例子：100 個城市的人口（pop）與廣告支出（ad）。
  第一主成分方向是資料沿著散得最開的那條線（ISLP 圖 6.14 的綠色實線），
  第二主成分是與它垂直的方向（藍色虛線）。資料有更多變數時，就沒辦法直接看到這兩條線，
  只能把觀測與變數同時投影到前兩個主成分上，這就是 biplot。</p>

  <p><strong>USArrests</strong> 記錄美國 50 個州每十萬居民中因 Assault、Murder、Rape 三種罪名被逮捕的人數，
  以及 UrbanPop（住在都市地區的人口百分比）。所以得分向量的長度是 $n=50$，負荷向量的長度是 $p=4$。
  PCA 之前，每個變數都先標準化成平均 0、標準差 1。</p>

  <p><strong>biplot</strong>（雙標圖）同時畫出前兩個主成分的得分（州名，讀下方與左方的座標軸）
  與負荷向量（箭頭）。在講義與課本的原圖裡，州名讀下方與左方的座標軸，箭頭讀上方與右方的座標軸：
  Rape 在第一主成分的負荷量是 0.54、在第二主成分是 0.17，所以 Rape 這個字標在 $(0.54,\,0.17)$。
  本站下面的元件把箭頭乘上了一個繪圖倍率，箭頭長度只用來看方向，確切的負荷量請讀側欄的表。讀圖可以從三個角度：</p>

  <ul>
    <li><strong>箭頭的座標 → 變數在兩個主成分中的負荷量。</strong>
    Murder、Assault、Rape 在第一主成分的負荷量都很大，而且大小相近，所以第一主成分大致是「整體逮捕率」；
    UrbanPop 主要落在第二主成分上，第二主成分大致是「都市化程度」。</li>
    <li><strong>州在箭頭方向上的位置 → 該州在那個變數上的高低（以前兩個主成分近似）。</strong>
    加州在 Rape 與 UrbanPop 方向都很遠，兩者都高；北達科他在三個逮捕變數方向的另一端，逮捕率低。</li>
    <li><strong>州與州的距離 → 兩州在前兩個主成分上的相似程度。</strong>
    印第安納接近原點，代表逮捕率與都市化都接近平均。</li>
  </ul>

  <p>下面這個 biplot 用的是課本的資料。切換標準化設定，觀察它的影響：
  <strong>按下「未標準化」，整張圖會變形。</strong></p>
'''

    reading = detail("w07-detail-biplot-reading", "深入：biplot 的兩套刻度、近似式與 Lab 的畫法", r'''
<p>州名的位置是得分，箭頭的位置是負荷量，兩者用不同的刻度畫在同一張圖上，所以不能把箭頭尖端與州名的距離當成統計距離。「州在箭頭方向上較遠，所以該變數較高」讀的是前兩個主成分給出的近似值：</p>
$$\hat x_{ij}^{(2)}=z_{i1}\phi_{j1}+z_{i2}\phi_{j2}.$$
<p>這是標準化後的值；要回到原單位，還要乘回該欄標準差、再加上平均。它只是前兩維的投影摘要，不是每一欄原值的完整重建（完整的意義見''' + SEC("lowrank", "另一種解釋") + r'''一節）。</p>
<p>這張圖畫的是原始負荷量，箭頭之間的夾角不能直接換算成變數之間的相關係數；只有在特定的 biplot 縮放方式、而且前兩維保留了足夠資訊時，夾角才大致反映相關性。</p>
<p>Lab 的畫法：先用 <code>fit</code> 與 <code>transform</code> 取得得分，箭頭的座標直接讀 <code>pcaUS.components_</code> 的第 0、1 列。中文 Lab 一開始算出的第二個負荷向量是 UrbanPop $+0.873$、Rape $+0.167$，與講義同號。接著 Lab 把第二組得分與第二個負荷向量<strong>一起</strong>乘上 $-1$，再畫一次：這相當於把圖上下翻轉，$(x,y)\mapsto(x,-y)$，展示的是另一個同樣合法的方向（見 ''' + SEC("scaling", "尺度、符號與計算") + r''' 一節）。Lab 的第二張圖也把箭頭放大兩倍，方便看清楚。</p>
<p>USArrests 是 1973 年的資料。四個變數的標準差從 4.36 到 83.34，變異數相差三百多倍，這就是 PCA 前要先標準化的原因。</p>
''' + links([(URL["usarrests"], "ISLP：USArrests 資料說明")]))

    return body + bi + "\n" + q_bi + "\n" + reading


# ───────────────────────────── lowrank ─────────────────────────────

def _lowrank(old):
    B = old["lowrank"]
    q_low_old = grab_quiz(B, "qLow")  # noqa: F841  （改寫回饋中的舊節號，重新產生）

    body = r'''
  <p>到目前為止，主成分的定義是「變異最大的方向」。現在換一個角度：
  主成分給出的是<strong>離資料最近</strong>的低維線性曲面。</p>

  <p>第一主成分的負荷向量有一個特別的性質：它所定義的直線，是 $p$ 維空間中
  <strong>離 $n$ 筆觀測平均平方歐氏距離最近</strong>的那條線。這個想法可以往上推：
  前兩個主成分張出的平面，是離所有觀測最近的平面（ISLP 圖 12.2 左）；
  前 $M$ 個主成分張出的是最近的 $M$ 維超平面。</p>

  <h3>用前 $M$ 個主成分重建資料</h3>
  <p>前 $M$ 個得分向量與負荷向量合起來，給出第 $i$ 筆觀測的最佳 $M$ 維近似：</p>
  $$x_{ij}\approx\sum_{m=1}^Mz_{im}\phi_{jm}.$$
  <p>為什麼可以這樣重建？負荷向量 $\phi_1,\phi_2,\dots$ 彼此垂直、長度都是 1，像一組新的座標軸；
  得分 $z_{im}$ 就是第 $i$ 筆觀測在第 $m$ 根軸上的座標。用上全部的軸，觀測就完全還原；
  只取前 $M$ 根，就是保留變異最大的 $M$ 個座標、捨棄其餘，得到近似。</p>

  <p>這個近似是最好的。假設資料矩陣 $X$ 已經逐欄置中，在所有 $x_{ij}\approx\sum_{m=1}^Ma_{im}b_{jm}$
  形式的近似裡，要找殘差平方和最小的一組：</p>
  $$\min_{A\in\mathbb R^{n\times M},\;B\in\mathbb R^{p\times M}}
    \left\{\sum_{j=1}^p\sum_{i=1}^n\Big(x_{ij}-\sum_{m=1}^Ma_{im}b_{jm}\Big)^2\right\}.$$
  <p>對任何 $M$，取 $\hat a_{im}=z_{im}$、$\hat b_{jm}=\phi_{jm}$，也就是前 $M$ 個主成分的得分與負荷向量，
  就是一組最佳解。「投影後散得最開」與「近似得最好」是同一件事的兩種說法，
  兩者的代數關係在下一節 ''' + SEC("pve", "PVE") + r''' 說明。</p>
'''

    adv = detail("w07-detail-lowrank-advanced", "深入：重建式的推導、為什麼通過中心、最佳解不唯一", r'''
<h3>重建式從哪裡來</h3>
<p>設 $\phi_1,\dots,\phi_p$ 是 $\mathbb R^p$ 的一組正交單位基底（$\phi_m^T\phi_k$ 在 $m=k$ 時為 1，否則為 0）。任何一筆置中觀測都能寫成 $x_i=\sum_{k=1}^pc_{ik}\phi_k$。兩邊左乘 $\phi_m^T$：</p>
$$\phi_m^Tx_i=\sum_{k=1}^pc_{ik}\,\phi_m^T\phi_k=c_{im},$$
<p>因為除了 $k=m$ 那一項，其餘的 $\phi_m^T\phi_k$ 都是 0。而 $\phi_m^Tx_i$ 正是得分 $z_{im}$，所以 $x_i=\sum_{m=1}^pz_{im}\phi_m$ 完全成立。只取前 $M$ 項，捨棄的部分是 $\sum_{m&gt;M}z_{im}\phi_m$，它的長度平方是 $\sum_{m&gt;M}z_{im}^2$。置中資料只有前 $\operatorname{rank}(X)\le\min(n-1,p)$ 個得分可能不為 0，所以用這麼多項就已經精確。</p>
<h3>最近的直線為什麼通過資料的中心</h3>
<p>考慮任一條直線 $\{a+t\phi:t\in\mathbb R\}$，$\|\phi\|=1$，令 $P_\perp=I-\phi\phi^T$ 為垂直於 $\phi$ 的投影。觀測到直線的距離平方和是</p>
$$\sum_i\|P_\perp(x_i-a)\|^2=\sum_i\|P_\perp(x_i-\bar x)\|^2+n\|P_\perp(\bar x-a)\|^2,$$
<p>交叉項因 $\sum_i(x_i-\bar x)=0$ 而消失。第二項只有在 $\bar x$ 落在直線上時才為 0，所以最佳直線一定通過樣本平均。置中之後平均就是原點，這也是 PCA 先置中的理由。</p>
<h3>最佳解並不唯一</h3>
<p>對任一可逆的 $M\times M$ 矩陣 $R$，$(AR)(BR^{-T})^T=AB^T$，乘積相同，目標值也相同。所以這個最佳化問題只決定了近似矩陣 $AB^T$（以及它張出的子空間）；若 $d_M=d_{M+1}$，連最佳的近似矩陣本身都可能不唯一。主成分的得分與負荷向量是其中一組特別的解：它們額外滿足負荷向量正交、得分彼此不相關。</p>
''' + links([(URL["se32174"], "最大化變異與最小化重建誤差的關係")]))

    pf = proof("w07proof-lowrank", "截斷 SVD 是最佳的秩 $M$ 近似", r'''
<p>設置中矩陣 $X=UDV^T$，奇異值 $d_1\ge d_2\ge\cdots\ge d_r&gt;0$。對任何秩不超過 $M$ 的矩陣 $Y$，它的列空間（row space，所有列向量張成的空間）落在某個至多 $M$ 維的子空間 $W\subset\mathbb R^p$。固定 $W$ 時，誤差最小的 $Y$ 就是把 $X$ 的每一列正交投影到 $W$，誤差為 $\|X\|_F^2-\|XP_W\|_F^2$。再在所有 $W$ 裡讓保留的平方和 $\|XP_W\|_F^2=\operatorname{tr}(P_WX^TXP_W)$ 最大，由特徵值的排序得到 $W$ 由前 $M$ 個右奇異向量 $v_1,\dots,v_M$ 張成。於是最佳近似是</p>
$$X_M=U_MD_MV_M^T=XV_MV_M^T,\qquad \|X-X_M\|_F^2=\sum_{m&gt;M}d_m^2,$$
<p>得分是 $XV_M=U_MD_M$，負荷向量是 $V_M$ 的欄。這個結果叫 Eckart–Young 定理。</p>
''')

    tensor = detail("w07-detail-tensor", "延伸：資料有三個以上的軸時，張量分解", r'''
<p>PCA 處理的是「觀測 × 特徵」兩個軸的矩陣。有些資料天生有更多軸，例如「受試者 × 腦區 × 時間」。先把它攤平成矩陣會丟掉軸的結構，張量分解則把多個軸一起表示：</p>
$$\text{CP：}\ \mathcal X_{ijk}\approx\sum_{r=1}^Ra_{ir}b_{jr}c_{kr},\qquad
\text{Tucker：}\ \mathcal X_{ijk}\approx\sum_{a,b,c}\mathcal G_{abc}U_{ia}V_{jb}W_{kc}.$$
<p>CP 是 $R$ 個秩一張量相加；Tucker 另外保留一個核心張量 $\mathcal G$ 描述各軸之間的交互作用。只有兩個軸時，它們都退回矩陣的低秩分解。講義把它列為延伸主題。</p>
''' + links([(URL["tensorly"], "TensorLy：Python 的張量分解套件")]))

    qa = qa_wrap("觀念釐清", [r'''<details class="qa-item"><summary>Q：既然「變異最大」與「近似最好」是同一件事，為什麼課本要講兩次？</summary>
    <div class="qa-a"><p>因為它們通往不同的用途。</p><p>「變異最大」的說法讓你<strong>解讀</strong>主成分：負荷量告訴你這個方向由哪些變數組成，「第一主成分是整體逮捕率、第二主成分是都市化」這種話就是從這裡讀出來的。</p><p>「近似最好」的說法讓你<strong>把 PCA 當工具用</strong>。既然前 $M$ 個主成分是最佳的秩 $M$ 近似，就可以拿來壓縮（把 $p$ 個原值壓成 $M$ 個得分）、去雜訊（NCI60 那種資料常先取前幾個主成分再分群），以及填補缺失值。''' + SEC("completion", "矩陣補全") + r'''整個建立在這個解釋上。</p></div>
  </details>'''])

    q_low = quiz("qLow", "QUIZ · 最佳低維近似",
                 "前 $M$ 個主成分給出置中資料矩陣的最佳 $M$ 維近似。把 $M$ 從 2 增加到 3，完整資料上的重建誤差會怎樣？", [
                     (True, "不會變大；多一個方向只會多保留一些平方和，殘差平方和不增",
                      "對。前 3 個主成分張出的子空間包含前 2 個的子空間，投影到較大的子空間，誤差只會變小或不變。"),
                     (False, "可能變大，因為第三個主成分可能是雜訊",
                      "不對。在<strong>同一份資料</strong>上的重建誤差不會因為多一個方向而變大；雜訊的問題要在新資料或被遮住的格子上評估，見下一節的收合。"),
                     (False, "只有在資料標準化過時才一定變小",
                      "不對。這個性質只需要每一欄置中，不需要縮放。標準化影響的是主成分本身長什麼樣。"),
                 ])

    return body + adv + "\n" + pf + "\n" + tensor + "\n" + qa + "\n" + q_low


# ───────────────────────────── pve ─────────────────────────────

def _pve(old):
    B = old["pve"]
    scree = grab_viz(B, "w07screeChart")
    scree = _rep(scree, "」——第三個只解釋不到 10%、第四個不到一半的一半。",
                 "」：第三個只解釋不到 10%，第四個還不到第三個的一半。")
    lab_pve = grab_details(B, "w07-detail-pve-lab")
    q_pve = grab_quiz(B, "qPve")

    body = r'''
  <p>壓到 2 維畫出來很方便，但<strong>丟掉了多少東西？</strong>這個問題的答案叫做
  <strong>解釋變異比例</strong>（proportion of variance explained, PVE）。</p>

  <p>假設每一欄已經置中，資料的<strong>總變異</strong>與第 $m$ 個主成分的變異分別是</p>
  $$\sum_{j=1}^p\operatorname{Var}(X_j)=\sum_{j=1}^p\frac1n\sum_{i=1}^nx_{ij}^2,\qquad
    \operatorname{Var}(Z_m)=\frac1n\sum_{i=1}^nz_{im}^2=\frac1n\sum_{i=1}^n\Big(\sum_{j=1}^p\phi_{jm}x_{ij}\Big)^2.$$
  <p>令 $r=\operatorname{rank}(X)\le\min(n-1,p)$，也就是變異不為 0 的主成分個數。前 $r$ 個主成分的變異加起來，正好等於總變異。更一般地，取前 $M$ 個主成分時有</p>
  $$\underbrace{\sum_{j=1}^p\frac1n\sum_{i=1}^nx_{ij}^2}_{\text{總變異}}
    =\underbrace{\sum_{m=1}^M\frac1n\sum_{i=1}^nz_{im}^2}_{\text{前 }M\text{ 個主成分的變異}}
    +\underbrace{\frac1n\sum_{j=1}^p\sum_{i=1}^n\Big(x_{ij}-\sum_{m=1}^Mz_{im}\phi_{jm}\Big)^2}_{M\text{ 維近似的 MSE}}.$$
  <p>左邊只跟資料有關、是固定的，所以<strong>中間那一項變大，右邊那一項就一定變小</strong>：
  最大化保留的變異，等於最小化重建誤差。這就是上一節「最近的子空間」與「變異最大的方向」等價的代數理由。</p>

  <p>第 $m$ 個主成分的 PVE 是它的變異占總變異的比例，介於 0 與 1 之間：</p>
  $$\mathrm{PVE}_m=\frac{\sum_{i=1}^nz_{im}^2}{\sum_{j=1}^p\sum_{i=1}^nx_{ij}^2}
    =\frac{\sum_{i=1}^n\big(\sum_{j=1}^p\phi_{jm}x_{ij}\big)^2}{\sum_{j=1}^p\sum_{i=1}^nx_{ij}^2}.$$
  <p>全部的 PVE 加起來是 1。常把它們累加成<strong>累積 PVE</strong>；由上面的分解，前 $M$ 個的累積 PVE 等於
  $1-\mathrm{RSS}_M/\mathrm{TSS}$，也就是用前 $M$ 個主成分近似資料矩陣的 $R^2$。</p>
'''

    howmany = r'''
  <h3>要留幾個主成分？</h3>
  <p>把主成分當成資料的摘要時，要幾個才夠？<strong>沒有簡單的答案</strong>，
  因為這時沒有反應變數，交叉驗證不像監督式問題那樣直接可用。常見的做法是看上面的 scree plot，
  找<strong>肘點</strong>（elbow）：PVE 在那之後明顯掉下來。USArrests 在第二個主成分之後有一個肘點，
  前兩個合起來解釋了將近 87% 的變異。也可以改用資訊準則，但在高維的情況下要選對很不容易。</p>
  <p>如果主成分是拿來做監督式學習，例如主成分迴歸，情況就簡單了：把 $M$ 當成調整參數，用交叉驗證選。</p>
'''

    decomp = proof("w07-proof-pve-decomp", "總變異 ＝ 保留的變異 ＋ 重建的 MSE", r'''
<p>令 $\hat x_i=\sum_{m=1}^Mz_{im}\phi_m$ 是第 $i$ 筆觀測投影到前 $M$ 個負荷向量張出的子空間。殘差 $x_i-\hat x_i=\sum_{m&gt;M}z_{im}\phi_m$ 與 $\hat x_i$ 垂直，所以由畢氏定理</p>
$$\|x_i\|^2=\|\hat x_i\|^2+\|x_i-\hat x_i\|^2=\sum_{m=1}^Mz_{im}^2+\|x_i-\hat x_i\|^2.$$
<p>對 $i$ 加總再除以 $n$，左邊是 $\frac1n\sum_{i,j}x_{ij}^2$，右邊第一項是 $\sum_{m\le M}\frac1n\sum_iz_{im}^2$，第二項是 $\frac1n\sum_{i,j}(x_{ij}-\sum_{m\le M}z_{im}\phi_{jm})^2$，這就是正文的分解式。也可以直接展開平方：交叉項利用 $\sum_j\phi_{jm}x_{ij}=z_{im}$ 得到 $-2\sum_m\sum_iz_{im}^2$，平方項利用負荷向量正交得到 $+\sum_m\sum_iz_{im}^2$，結果相同。</p>
<p>這個等式只用到「負荷向量正交、長度為 1」，對任何 $M$ 個正交方向都成立；主成分的特別之處在於它們讓中間那一項最大。</p>
''' + links([(URL["se32174"], "PCA 的目標函數：最大化變異與最小化誤差")]))

    rank = detail("w07-detail-pca-rank-selection", "深入：選幾個主成分的交叉驗證、偏差與變異、AIC／BIC", r'''
<h3>$M$ 愈大，偏差愈小、變異愈大嗎？</h3>
<p>要分清楚是哪一種「變異」。在<strong>同一份資料</strong>上，$M$ 愈大，累積 PVE 愈大、重建誤差愈小，這是單調的，沒有權衡。偏差與變異的權衡出現在「預測新東西」的時候：例如用前 $M$ 個主成分做迴歸（主成分迴歸），$M$ 大時模型偏差小，但要估計的係數多，估計的變異也大；或是用低秩近似去補沒看到的格子，$M$ 太大會把雜訊也擬合進去。這時要在<strong>沒參與擬合</strong>的資料上評估。</p>
<h3>PCA 的交叉驗證要怎麼做</h3>
<p>直覺的做法是逐列留一：用其他列算主成分，再把留下來的那一列投影上去、量重建誤差。這個做法是錯的：留下來的那一列自己參與了投影，誤差會隨 $M$ 一路下降，永遠選最大的 $M$。正確的做法是<strong>逐格遮住</strong>：隨機遮掉一部分已觀測的格子，只用其餘的格子擬合（例如''' + SEC("completion", "矩陣補全") + r'''的演算法 12.1），再比較被遮住格子的預測誤差。ISLP §12.3 選 $M$ 的方式也是這個想法。</p>
<h3>AIC 與 BIC 怎麼用在 PCA 上</h3>
<p>普通的 PCA 沒有機率模型，沒有概似函數可以代入。要用資訊準則，得先假設一個模型，最常見的是<strong>機率 PCA</strong>（probabilistic PCA）：資料等於 $M$ 維的潛在因子加上各向同性的雜訊 $\sigma^2I$。以 $S$ 的特徵值 $\lambda_1\ge\cdots\ge\lambda_p$（分母用 $n$）表示，最大對數概似是</p>
$$\hat\ell_M=-\frac n2\Big[p\log(2\pi)+\sum_{m=1}^M\log\lambda_m+(p-M)\log\hat\sigma_M^2+p\Big],\qquad
\hat\sigma_M^2=\frac1{p-M}\sum_{m&gt;M}\lambda_m.$$
<p>自由參數個數是 $k_M=pM-M(M-1)/2+1$（負荷矩陣扣掉可以旋轉的自由度，再加上 $\sigma^2$；平均的 $p$ 個參數對每個 $M$ 都一樣）。於是 $\mathrm{AIC}=-2\hat\ell_M+2k_M$、$\mathrm{BIC}=-2\hat\ell_M+k_M\log n$，取使所選準則最小的 $M$。</p>
<p>這套做法假設母體共變異數矩陣尾端的 $p-M$ 個特徵值都相等（樣本特徵值不會剛好相等），實際資料常不成立。在高維（$p$ 與 $n$ 同階、甚至 $p\ge n$）時更麻煩：$p\ge n$ 時尾端特徵值會是 0，$\hat\sigma_M^2$ 可能為 0 而使 $\log$ 發散；訊號太弱的方向也根本分辨不出來。講義連結的論文就在處理這個問題，提出高維下的廣義資訊準則，它選出的維度通常介於 BIC 與 AIC 之間。</p>
''' + links([(URL["se93845"], "PCA 選維度時的交叉驗證"),
              (URL["gic"], "高維 PCA 的廣義資訊準則")]))

    return body + scree + "\n" + howmany + "\n" + decomp + "\n" + rank + "\n" + lab_pve + "\n" + q_pve


# ───────────────────────────── scaling ─────────────────────────────

def _scaling(old):
    B = old["scaling"]
    q_scale = grab_quiz(B, "qScale")

    scale = r'''
  <p>這一節處理三件實務上的事：做 PCA 之前要不要標準化、算出來的符號可以信到什麼程度，
  以及 PCA 實際上怎麼算。</p>

  <h3>一、尺度：不標準化就等於在比單位</h3>
  <p>PCA 找的是變異最大的方向，而變異數<strong>跟單位有關</strong>。USArrests 的 Assault 變異數約 6945，
  Murder 只有 18.97（兩者都是每十萬人的逮捕數，但 Assault 的人數本來就多得多）。
  不標準化的話，第一主成分幾乎整支押在 Assault 上（負荷量 0.995），其他三個變數等於沒參與；
  把 ''' + SEC("biplot", "biplot 元件") + r''' 切到「未標準化」就看得到。
  更糟的是這個結果<strong>取決於單位的選擇</strong>：把 Assault 改成「每一百人的人數」，
  變異數變成原來的百萬分之一，它就從主宰者變成陪襯。</p>
  <p>所以講義與 ISLP 的建議是：<strong>變數單位不同時，先把每個變數標準化成標準差 1</strong>；
  變數都是同一種單位時，可以標準化也可以不標準化，看分析目的。</p>
''' + info("同單位時不一定要標準化", r'''變數本來就同單位、而且尺度差異本身有意義時，縮成標準差 1 會把真實的變異差異抹掉。
  例如基因表現量：所有基因用同一種方法、同一個單位量測，某些基因變異大本身就是資訊。
  Lab 對 NCI60 仍然做了 <code>StandardScaler()</code>，但也註明這裡其實可以合理主張不要縮放。''', "warm")

    sign = r'''
  <h3>二、符號：翻掉不影響任何結論</h3>
  <p>特徵值不重複時，每個負荷向量在<strong>正負號之外是唯一的</strong>：不同的軟體會算出相同的負荷向量，只是正負號可能相反。
  負荷向量描述的是一個方向，$\phi_1$ 與 $-\phi_1$ 指的是同一條直線；得分也一樣，$Z$ 與 $-Z$ 的變異數相同。</p>
  <p>關鍵在於<strong>要一起翻</strong>：近似式用的是乘積 $z_{im}\phi_{jm}$，兩個都乘 $-1$，乘積不變，
  重建出來的資料一模一樣。Lab 畫 biplot 時就是把第二組得分與第二個負荷向量成對乘上 $-1$。</p>
'''

    compute = r'''
  <h3>三、PCA 怎麼算：特徵分解與 SVD</h3>
  <p>令 $X$ 是 $n\times p$ 的資料矩陣，每一列是一筆觀測，而且<strong>每一欄已經置中</strong>。
  樣本共變異數矩陣是</p>
  $$S=\frac{X^TX}{n}=\frac1n\sum_{i=1}^n(x_i-\bar x)(x_i-\bar x)^T\qquad(\text{置中後 }\bar x=0).$$
  <p>把資料投影到單位方向 $v_1$（$v_1^Tv_1=1$）上，投影的變異數是</p>
  $$\frac1n\sum_{i=1}^n\big(x_i^Tv_1-\bar x^Tv_1\big)^2=v_1^TSv_1.$$
  <p>要在限制 $v_1^Tv_1=1$ 下讓它最大，引入 Lagrange 乘數 $\lambda_1$，看
  $v_1^TSv_1+\lambda_1(1-v_1^Tv_1)$ 對 $v_1$ 的導數。令導數為 0，駐點必須滿足</p>
  $$Sv_1=\lambda_1v_1.$$
  <p>所以 $v_1$ 是 $S$ 的<strong>特徵向量</strong>。兩邊左乘 $v_1^T$ 得到 $v_1^TSv_1=\lambda_1$：投影的變異數就是特徵值，
  要它最大就取<strong>最大特徵值</strong>對應的特徵向量，這就是第一主成分的負荷向量。
  之後每一個方向都在與先前方向垂直的條件下讓投影變異最大，依序得到第 2、第 3 大特徵值的特徵向量；
  投影到 $M$ 維空間時，最佳的方向就是前 $M$ 大特徵值對應的特徵向量 $v_1,\dots,v_M$。</p>

  <p>把特徵向量與特徵值排成矩陣，就是共變異數矩陣的<strong>特徵分解</strong>（EVD）：</p>
  $$SV=V\Lambda,\qquad S=V\Lambda V^T.$$
  <p>實務上通常直接對資料矩陣做<strong>奇異值分解</strong>（SVD）$X=UDV^T$。取精簡 SVD 且 $n\ge p$ 時，
  $U$ 是 $n\times p$、$D$ 是 $p\times p$ 的對角矩陣（一般情形把下式的 $D^2$ 寫成 $D^TD$）。代進去：</p>
  $$S=\frac{X^TX}{n}=\frac{VDU^TUDV^T}{n}=V\,\frac{D^2}{n}\,V^T=V\Lambda V^T,$$
  <p>所以 $V$ 的欄就是負荷向量，特徵值是 $\lambda_m=d_m^2/n$，<strong>得分矩陣是 $XV=UD$</strong>。
  只需要前幾個主成分、資料又很大時，可以用 randomized SVD 只近似算出前幾個奇異向量。</p>
'''

    uses = r'''
  <h3>四、主成分的其他用途</h3>
  <p>第 6 章已經看過用主成分得分當特徵做迴歸。迴歸、分類、分群等許多方法，都可以改用
  前 $M\ll p$ 個得分組成的 $n\times M$ 矩陣，而不是完整的 $n\times p$ 資料矩陣。
  這常能得到雜訊較少的結果，因為資料的訊號（相對於雜訊）往往集中在前幾個主成分。
  下一節的''' + SEC("completion", "矩陣補全") + r'''則反過來，用前幾個主成分去填補缺失值。</p>
'''

    svd_lab = detail("w07-detail-svd-lab", "方法示範與原 Lab：用 <code>np.linalg.svd</code> 算主成分", r'''
''' + lab("對標準化的 USArrests 做 SVD", 48, 48,
          note="<code>full_matrices=False</code> 給出精簡的 SVD：$U$ 是 50×4、$D$ 只回傳 4 個奇異值。"
               "numpy 的第三個回傳值其實是 $V^T$，Lab 把它命名為 <code>V</code>，所以它的每一<strong>列</strong>才是一個負荷向量。") + "\n"
              + lab("numpy 的第三個回傳值與 <code>components_</code>", 50, 50) + "\n"
              + lab("同一組負荷向量，sklearn 的版本", 51, 51,
                    note="兩者逐列比較，四個方向都差一個 $-1$（下面得分的四欄也一樣）。第 1、3、4 個方向是兩個函數回傳的符號不同；第 2 個方向是因為 Lab 前面畫 biplot 時，已經手動把 <code>components_</code> 的第二列乘了 $-1$。") + "\n"
              + lab("$U$ 的每一欄乘上對應的奇異值，就是得分", 53, 53) + "\n"
              + lab("與 <code>PCA()</code> 的得分比較", 54, 54,
                    note="$UD$ 與 <code>scores</code> 只差符號，對應正文的 $XV=UD$。"))

    rayleigh = detail("w07-detail-rayleigh", "深入：Lagrange 乘數、Rayleigh quotient 與第二主成分", r'''
<h3>Lagrange 乘數在做什麼</h3>
<p>對 $\mathcal L(v,\lambda)=v^TSv+\lambda(1-v^Tv)$，Lagrange 方法找的是它的<strong>駐點</strong>。對 $v$ 微分（$\partial\,v^TSv/\partial v=2Sv$，因為 $S$ 對稱）：</p>
$$2Sv-2\lambda v=0\iff Sv=\lambda v.$$
<p>駐點是所有特徵向量，其中目標值最大的是最大特徵值那一個。</p>
<h3>Rayleigh quotient 與限制式的關係</h3>
<p>對非零向量定義 Rayleigh quotient $R(v)=\dfrac{v^TSv}{v^Tv}$。它對縮放不變：$R(cv)=R(v)$，所以任何非零 $v$ 都可以先除以長度變成單位向量 $u=v/\|v\|$，而 $R(v)=u^TSu$。因此「在所有非零 $v$ 上最大化 $R(v)$」與「在 $u^Tu=1$ 上最大化 $u^TSu$」是同一個問題，最大值是 $\lambda_1$，在第一特徵向量達到。它的梯度 $\nabla R(v)=\frac{2}{v^Tv}\big(Sv-R(v)v\big)$ 為 0 的條件也正是特徵方程。</p>
<h3>第二主成分 $v_2$</h3>
<p>多加一條限制 $v_1^Tv_2=0$，用第二個乘數 $\gamma$：$\mathcal L=v_2^TSv_2-\lambda_2(v_2^Tv_2-1)-\gamma v_1^Tv_2$。微分得 $2Sv_2-2\lambda_2v_2-\gamma v_1=0$。左乘 $v_1^T$，利用 $S$ 對稱、$Sv_1=\lambda_1v_1$ 與 $v_1^Tv_2=0$：</p>
$$2v_1^TSv_2-2\lambda_2v_1^Tv_2-\gamma=2\lambda_1v_1^Tv_2-0-\gamma=-\gamma=0.$$
<p>所以 $\gamma=0$，$v_2$ 仍滿足 $Sv_2=\lambda_2v_2$，是特徵向量；在與 $v_1$ 垂直的方向裡讓目標最大，就取第二大的特徵值。依此歸納到第 $m$ 個。</p>
''' + links([(URL["cookbook"], "Matrix Cookbook（二次型的導數）"),
              (URL["wilkinson"], "PCA 的正式推導與證明"),
              (URL["se134282"], "SVD 與 PCA 的關係")]))

    rsvd = detail("w07-detail-randomized-svd", "深入：randomized SVD 在做什麼", r'''
<p>完整的 SVD 對很大的矩陣很貴，但 PCA 常常只要前 $M$ 個方向。randomized SVD 的想法是先用隨機投影抓住 $X$ 的主要欄空間，再在一個小得多的矩陣上做精確的 SVD：</p>
<ol>
<li>取一個 $p\times(M+s)$ 的隨機高斯矩陣 $\Omega$，$s$ 是多取的幾欄（oversampling，常取 10 左右）。</li>
<li>算 $Y=X\Omega$，再用 QR 分解得到正交基底 $Q$（$n\times(M+s)$），它近似 $X$ 前幾個左奇異向量張出的空間。奇異值衰減很慢時，可先做幾次 power iteration（反覆乘 $XX^T$）讓前幾個方向更突出。</li>
<li>把 $X$ 投影到這個小空間：$B=Q^TX$，大小只有 $(M+s)\times p$，對它做精確 SVD：$B=\tilde U\Sigma V^T$。</li>
<li>令 $U=Q\tilde U$，取前 $M$ 個，得到 $X\approx U\Sigma V^T$。</li>
</ol>
<p>結果是近似值，品質取決於 oversampling 與 power iteration 的次數。講義連結的 fastai 教材是拿沒有置中的詞頻矩陣示範截斷 SVD；用在 PCA 時要記得先置中。scikit-learn 的 <code>PCA(svd_solver="randomized")</code> 就是這個做法。</p>
''' + links([(URL["fastai"], "fastai：計算線性代數（randomized SVD）")]))

    adv = detail("w07-detail-scaling-advanced", "深入：分母用 $n$ 還是 $n-1$、白化與 ZCA", r'''
<h3>分母用 $n$ 還是 $n-1$</h3>
<p>講義與 ISLP 用 $S=X^TX/n$，scikit-learn 的 <code>explained_variance_</code> 用 $n-1$（不偏樣本變異數）。兩者的特徵向量完全相同，特徵值相差 $n/(n-1)$ 倍，PVE 是比例，不受影響。例如 Lab 的 USArrests 用 <code>StandardScaler</code>（分母 $n$）標準化後，<code>explained_variance_</code> 四個值的總和是 $4\times50/49\approx4.08$，而不是 4。比較兩份資料的數字前，先對齊分母。</p>
<h3>白化與 ZCA</h3>
<p>講義附錄提到兩種比標準化更進一步的前處理。<strong>PCA 白化</strong>把資料旋轉到主成分座標，再把每個方向除以它的標準差：</p>
$$Z_{\rm white}=XV\Lambda^{-1/2},\qquad \frac1nZ_{\rm white}^TZ_{\rm white}=I.$$
<p>白化後各方向互不相關、變異都是 1。<strong>ZCA 白化</strong>再旋轉回原來的座標系：$XV\Lambda^{-1/2}V^T$。保留全部 $p$ 個方向（$S$ 滿秩）時，結果的共變異數仍是單位矩陣，而且和原資料長得最像；秩不足時，回到原座標得到的共變異數是投影矩陣 $V_rV_r^T$（見下面的證明）。</p>
<p>三者要分清楚：標準化只讓每個原變數的變異為 1，不消除變數之間的相關；PCA 白化同時去相關、等變異；ZCA 是把白化結果轉回原座標。白化會把小特徵值的方向放大，連同其中的雜訊一起放大；特徵值為 0 時不能取 $\lambda^{-1/2}$，只能在正特徵值的子空間裡白化，或加一個小的正則化常數。</p>
''' + proof("w07proof-whitening", "白化後的共變異數是單位矩陣", r'''
<p>只保留 $r$ 個正特徵值，$Z=XV_r\Lambda_r^{-1/2}$。由 $X^TX/n=V\Lambda V^T$ 與 $V_r^TV=[I_r\ 0]$：</p>
$$\frac1nZ^TZ=\Lambda_r^{-1/2}V_r^T\Big(\frac{X^TX}{n}\Big)V_r\Lambda_r^{-1/2}=\Lambda_r^{-1/2}\Lambda_r\Lambda_r^{-1/2}=I_r.$$
<p>ZCA 的結果 $ZV_r^T$ 的共變異數是 $V_rV_r^T$；只有 $r=p$ 時它才等於 $I_p$，否則是投影到正特徵值子空間的投影矩陣。</p>
'''))

    qa = qa_wrap("觀念釐清", [r'''<details class="qa-item"><summary>Q：同一份資料，numpy 與 sklearn 算出的主成分符號相反，結果還能信嗎？</summary>
    <div class="qa-a"><p>能。最佳化問題只約束了方向與長度，沒有約束「朝哪一邊」，所以 $\phi$ 與 $-\phi$ 都是最佳解，不同軟體回傳哪一個都合法。Lab 用 <code>np.linalg.svd</code> 與 <code>PCA()</code> 算同一份 USArrests，第 1、3、4 個方向的負荷向量就整組反號（得分也一樣）；第 2 個方向看起來也相反，是因為 Lab 前面畫 biplot 時手動乘過 $-1$。</p><p>這<strong>不影響任何實質結論</strong>，只影響你「怎麼說」：負荷量全正時說「第一主成分高 = 逮捕率高」，翻號後同一個主成分要說成「第一主成分高 = 逮捕率低」。得分也一起翻，所以哪些州靠在一起、哪些州離得遠完全一樣。比較兩次分析的結果時，先對齊符號再比，不然會誤以為結果不穩定。</p></div>
  </details>'''])

    return (scale + sign + compute + svd_lab + "\n" + rayleigh + "\n" + rsvd + "\n" + uses
            + adv + "\n" + qa + "\n" + q_scale)


def build(old):
    return {
        "prologue": _prologue(old),
        "pca": _pca(old),
        "biplot": _biplot(old),
        "lowrank": _lowrank(old),
        "pve": _pve(old),
        "scaling": _scaling(old),
    }
