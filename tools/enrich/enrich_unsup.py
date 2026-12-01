#!/usr/bin/env python3
"""unsupervised_learning.html（站內序號 07 / ISLP 第 12 章）完整自學充實。冪等。

站內序號是 07（id 前綴 w07），ISLP 章號是 12（data/*/ch12.json、lab_ch12.md、deck_12.tsv）。
兩個編號不同是刻意的。

內容依據：講義 12_Unsupervised_learning.pdf（106 頁）、Ch12-unsup-lab-zh.ipynb、
ISLP 第 12 章（書上 p.504–556）。所有「預期輸出」逐字取自 lab 的實跑結果，
圖表資料由 tools/frames/gen_unsup.py 在固定種子下產生。
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import (proof, apply, card, chart, info, info_card, lab_code, lab_output, qa,  # noqa: E402
                 quiz, rows_card, svg, table, ver_note, viz)

CH = 12
LAB = "Ch12-unsup-lab-zh.ipynb"


def src(cell):
    return f"<code>{LAB}</code> · 儲存格 {cell}"


# ── 產生烘焙資料 ────────────────────────────────────────────────────────
def frames():
    gen = Path(__file__).resolve().parent.parent / "frames" / "gen_unsup.py"
    r = subprocess.run(["conda", "run", "-n", "m524", "python", str(gen)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("gen_unsup.py 失敗：\n" + r.stderr[-2000:])
    return "/* ===== 烘焙資料（tools/frames/gen_unsup.py，固定種子）===== */\n" + r.stdout.strip()


# ══════════════════════════════════════════════════════════════════════
BODIES = {}

# ── P00 prologue ──────────────────────────────────────────────────────
BODIES["prologue"] = f"""
  <p>前面十幾週，每一章都有一個 <span class="orange">y</span>。有了 y，就能用預測誤差評估模型：
  切出測試集、算 MSE 或錯誤率、用交叉驗證挑超參數——<strong>「哪個模型比較好」有客觀答案</strong>。</p>

  <p>這一章把 y 拿掉。手上只剩 X₁, X₂, …, X<sub>p</sub>，問題變成：
  <strong>這批資料本身有什麼結構？</strong>能不能用兩個座標軸就把 6830 個基因的樣本畫在紙上？
  這 64 個細胞株是不是可以分成幾個自然的群？</p>

  <p>麻煩的地方是：<strong>沒有現成的真實群標籤，就不能直接用分類錯誤率判斷分群好壞。</strong>
  你得先說清楚想找什麼結構、用什麼證據評估。所以非監督式學習比監督式主觀得多，
  它的定位通常是<strong>探索式資料分析</strong>（exploratory data analysis）——
  產出的假設仍需進一步檢驗。</p>

  <p>這不表示不能留出資料做驗證。例如矩陣補全可以暫時遮住部分已觀測的格子，
  再用補值與真值的差距評估預測能力。<strong>能評估某個目標，不等於證明群具有實質意義。</strong></p>

{info("本章的三條主線", '''<strong>1. 主成分分析（PCA）：</strong>找幾個「變異最大」的方向，
  把 p 維壓成 2 維畫出來。它同時也是「最佳低維近似」。<br>
  <strong>2. 矩陣補全（matrix completion）：</strong>把 PCA 的想法套到有缺失值的矩陣上，
  可用於推薦系統。<br>
  <strong>3. 分群（clustering）：</strong>K-means 與階層式分群，兩種找子群的方式。''')}

  <p>PCA 與分群都在「化簡資料」，但化簡的方式不同，這個分工先記住：</p>

{table(["", "產出什麼", "問的問題", "要先決定什麼", "本頁的節"],
       [["PCA", "連續的低維座標（每筆資料一組新座標）", "哪幾個方向的變異最大？",
         "留幾個主成分 M", "P01–P06"],
        ["分群", "離散的群標籤（每筆資料一個編號）", "哪些觀測值彼此相似？",
         "K，或樹要切在哪", "P07–P09"]])}

{info("探索結果需要哪些證據", '''解讀非監督式學習的結果時，要留意<strong>過度解讀</strong>。
  任何時候把資料丟去分群，它<em>一定</em>會給你群——問題是那些群是真的子群，
  還是只是把雜訊切開而已。ISLP §12.4.3 的建議是：換不同設定多跑幾次，
  看哪些結構每次都出現；報告時交代探索方法與尚待驗證的假設。''', "warm")}

{quiz("qWhy", "QUIZ · 為什麼非監督式比較難",
      "把資料分成幾個很緊密的群，為什麼還不能說找到了真實子群？",
      [(True, "群內緊密只符合某個幾何目標，仍要檢查穩定性與領域證據",
        "對。即使資料沒有明確子群，分群演算法仍會給出分組。幾何指標與實質意義是不同的評估目標。"),
       (False, "因為只要沒有 y，就完全不能用留出資料或交叉驗證",
        "不對。只要先定義可評估的目標，就能設計驗證；例如遮住已觀測格子，檢查矩陣補全的補值誤差。這仍不能直接證明群的實質意義。"),
       (False, "因為非監督式方法沒有參數可以調",
        "不對。M、K、linkage、距離與標準化都是要做的選擇；這些選擇都需要先釐清評估目標。")])}
"""

# ── P01 主成分是什麼 ───────────────────────────────────────────────────
_pca_code = (lab_code(CH, 19) + "\n\n" + lab_code(CH, 21) + "\n\n"
             + lab_code(CH, 23) + "\n\n" + lab_code(CH, 27) + "\n\n"
             + lab_code(CH, 29))

BODIES["pca"] = f"""
  <p>先想一個很現實的問題：p = 10 個變數，兩兩畫散佈圖有 45 張，你看不完；
  而且每一張都只含一小部分資訊。有沒有辦法用<strong>兩張圖就把大部分結構看完</strong>？</p>

  <p>PCA 重新選擇座標軸，尋找<strong>資料變異最大的那個方向</strong>。
  第一主成分是所有標準化線性組合裡樣本變異數最大的那一個：</p>

  $$Z_1 = \\phi_{{11}} X_1 + \\phi_{{21}} X_2 + \\cdots + \\phi_{{p1}} X_p,
    \\qquad \\text{{s.t.}} \\sum_{{j=1}}^{{p}} \\phi_{{j1}}^2 = 1$$

  <p>那些係數 $\\phi_{{j1}}$ 叫做<strong>負荷量</strong>（loading），合起來是負荷向量 $\\phi_1$。
  為什麼要限制平方和等於 1？因為不限制的話，把係數全部乘 100 變異數就變 10000 倍，
  「最大」就沒有意義了。把資料先置中（每欄減掉平均）之後，要解的是</p>

  $$\\max_{{\\phi_{{11}},\\dots,\\phi_{{p1}}}}
    \\left\\{{ \\frac{{1}}{{n}}\\sum_{{i=1}}^{{n}}
    \\Big(\\sum_{{j=1}}^{{p}} \\phi_{{j1}} x_{{ij}}\\Big)^2 \\right\\}}
    \\quad \\text{{s.t.}} \\quad \\sum_{{j=1}}^{{p}} \\phi_{{j1}}^2 = 1$$

  <p>括號裡的東西就是第 i 筆資料投影到 $\\phi_1$ 上的值，叫做<strong>得分</strong>（score）
  $z_{{i1}}$。因為資料置中過，得分的平均是 0，所以上式就是得分的樣本變異數。
  <strong>負荷向量是新座標軸的方向，得分是每筆資料在新座標軸上的位置</strong>。請區分負荷向量與得分。</p>

  <p>下面這個元件就是把上面那個最佳化問題「用手轉一遍」：拖動角度，看投影後的變異數怎麼變。</p>

{viz(svg("w07spinSvg", 360),
     [rows_card("目前這個方向",
                [("角度", "—", "w07spinAng"), ("投影後的變異數", "—", "w07spinVar"),
                 ("佔總變異的比例", "—", "w07spinPve"),
                 ("最大變異（第一主成分）", "—", "w07spinMax"),
                 ("PC1 的方向", "—", "w07spinDir")]),
      info_card("怎麼玩",
                '拖那顆<strong>橘色的把手</strong>（或用滑桿）轉動灰色的投影軸。'
                '每個點會沿虛線垂直落到軸上，變成一個一維的數字。'
                '<strong>那些落點的變異數就是右上角那個數。</strong>'
                '轉到變異數最大的地方，元件會自動吸附並告訴你。那就是第一主成分。'),
      info_card("投影變異與近似距離有什麼關係？",
                '兩個目標可以互相換算。把點投影到軸上，'
                '「投影後散得最開」與「原始點到軸的垂直距離平方和最小」'
                '加起來是定值（畢氏定理），所以最大化前者等於最小化後者。'
                '這就是 P03 那一節要講的另一種解釋。', "P03")],
     "w07spinStatus", "拖動橘色把手轉動投影方向，看投影後的變異數怎麼變。",
     '<label class="slider-label" style="margin-right:.3rem;">角度</label>'
     '<input type="range" id="w07spinSlider" min="0" max="180" step="1" value="8" '
     'oninput="w07spinFromSlider()" style="width:150px;accent-color:var(--accent3);">'
     '<span class="mono" id="w07spinSliderVal" style="min-width:44px;'
     'font-family:\'JetBrains Mono\',monospace;font-size:.82rem;color:var(--accent);">8°</span>'
     '<button class="btn btn-play" onclick="w07spinSnap()">▶ 跳到變異最大處</button>'
     '<button class="btn btn-reset" onclick="w07spinReset()">重置</button>',
     provenance=("simulation", "固定種子 7071 的二維橢圓常態模擬；投影變異由目前角度即時計算。"))}

  <p>找完第一主成分之後，第二主成分是<strong>所有跟 $Z_1$ 不相關的線性組合裡變異最大的那一個</strong>。
  在第一主成分變異為正時，「與 $Z_1$ 不相關」等價於「方向 $\\phi_2$ 與 $\\phi_1$ 垂直」，
  所以有非零變異的主成分方向互相垂直，總共最多有 $\\min(n-1,\\,p)$ 個。</p>

  <h3 id="dx-pca">講義完整實作：標準化 → <code>PCA()</code> → 取出負荷量</h3>
{card("講義 12 · USArrests 的 PCA", _pca_code, lab_output(CH, 29), src=src("19、21、23、27、29"),
      out_tag="預期輸出（儲存格 29）",
      note="<code>components_</code> 的<strong>每一列</strong>是一個負荷向量。第一列 "
           "<code>[0.536, 0.583, 0.278, 0.543]</code> 在 Murder／Assault／Rape 上幾乎一樣重、"
           "UrbanPop 明顯較輕，所以 PC1 大致就是「整體暴力犯罪率」。"
           "第二列幾乎全押在 UrbanPop（0.873），那是「都市化程度」。"
           "注意 <code>PCA()</code> 預設只置中、不縮放，所以先用 <code>StandardScaler</code> 標準化，再擬合 PCA。")}

{quiz("qPc", "QUIZ · 負荷量與得分",
      "USArrests 的 <code>pcaUS.components_</code> 是 4×4、<code>scores</code> 是 50×4。哪個描述正確？",
      [(True, "components_ 的每一列是一個負荷向量（長度 p = 4），scores 的每一行是一個州的四個得分",
        "對。負荷向量的長度是變數個數 p，得分向量的長度是樣本數 n。"
        "所以 <code>components_</code> 是 4×4（4 個主成分 × 4 個變數），<code>scores</code> 是 50×4。"),
       (False, "components_ 的每一列是一個州在四個主成分上的座標",
        "不對，那是 <code>scores</code> 的一行。<code>components_</code> 跟「州」完全無關。"
        "它只描述新座標軸的方向，換一批州、同樣四個變數，形狀還是 4×4。"),
       (False, "兩者都是 50×4，因為 PCA 對每一筆資料各算一組負荷量",
        "不對。負荷量是<strong>整批資料共用</strong>的一組係數（座標軸只有一組），"
        "每筆資料共用這組負荷量，並有各自的得分。")])}
"""

# ── P02 Biplot ────────────────────────────────────────────────────────
BODIES["biplot"] = f"""
  <p>算完 PCA 之後，最常畫的圖是 <strong>biplot</strong>（雙標圖）：
  同一張圖上<strong>同時</strong>放得分（點）與負荷量（箭頭）。
  ISLP 圖 12.1 就是 USArrests 的 biplot——50 個州當點，4 個變數當箭頭。</p>

  <p>可以先從三個角度讀圖：</p>

  <ul>
    <li><strong>箭頭的座標 → 變數在兩個主成分中的負荷量。</strong>
    Murder、Assault、Rape 在 PC1 上都有較大的正負荷；UrbanPop 在 PC2 上最突出。
    本圖畫的是原始負荷量，不能直接把箭頭夾角的 cosine 當成相關係數。</li>
    <li><strong>點在箭頭方向上的位置 → 那筆資料在該變數上的高低。</strong>
    加州在 Rape 與 UrbanPop 方向都很遠，所以兩者都高。北達科他在犯罪方向的另一端，犯罪率低。</li>
    <li><strong>點與點的距離 → 兩筆資料在前兩個主成分上的相似度。</strong>
    印第安納接近原點，代表犯罪與都市化都接近平均。</li>
  </ul>

  <p>下面這個 biplot 用的是課本的資料。切換標準化設定，觀察它的影響：
  <strong>按下「未標準化」，整張圖會變形。</strong></p>

{viz(svg("w07biSvg", 400),
     [rows_card("負荷量（箭頭的座標）",
                [("Murder", "—", "w07biL0"), ("Assault", "—", "w07biL1"),
                 ("UrbanPop", "—", "w07biL2"), ("Rape", "—", "w07biL3"),
                 ("PC1 的 PVE", "—", "w07biPve")]),
      info_card("四個變數的變異數",
                '<div class="ic-row"><span class="ic-label">Murder</span>'
                '<span class="ic-value">18.97</span></div>'
                '<div class="ic-row"><span class="ic-label">Assault</span>'
                '<span class="ic-value highlight">6945.17</span></div>'
                '<div class="ic-row"><span class="ic-label">UrbanPop</span>'
                '<span class="ic-value">209.52</span></div>'
                '<div class="ic-row"><span class="ic-label">Rape</span>'
                '<span class="ic-value">87.73</span></div>'
                '<p style="font-size:.78rem;margin-top:.4rem;">Assault 是「每十萬人的件數」，'
                '數字本來就大得多。<strong>不標準化的話 PC1 幾乎等於 Assault 自己。</strong></p>',
                "儲存格 17"),
      info_card("為什麼有些州沒有標字",
                '50 個州全部標字會擠成一團。這裡只標課本正文點名的八個：'
                'CA／NV／FL（犯罪率高）、ND（犯罪率低）、MS（都市化低，Murder／Assault 偏高）、HI（都市化高但犯罪低）、'
                'IN（兩者都接近平均）、AK。其餘州以點呈現。'
                '<strong>這張 biplot 用來呈現整體結構。</strong>', "圖 12.1")],
     "w07biStatus", "這是標準化後的 biplot，對應 ISLP 圖 12.1 與圖 12.4 左。",
     '<button class="btn btn-toggle" onclick="w07biToggle()">切換 標準化 / 未標準化</button>'
     '<button class="btn btn-reset" onclick="w07biSetScaled(true)">回到標準化</button>',
     provenance=("course-data", "USArrests PCA；負荷量與 Ch12 lab 儲存格 29 對照，對應 ISLP 圖 12.1／12.4。"))}

  <h3 id="dx-bi">講義完整實作：手工畫 biplot</h3>
{card("講義 12 · biplot（scatter + arrow + text）", lab_code(CH, 33), None, src=src("31、33"),
      note="<code>scikit-learn</code> 沒有內建 biplot，所以 lab 用 "
           "<code>ax.scatter</code> 畫得分、<code>ax.arrow</code> 畫負荷量，"
           "再用 <code>s_ = 2</code> 把箭頭放長一點（否則負荷量都在 ±1 以內，跟得分的尺度差太多，"
           "會擠在原點附近）。<strong>整組箭頭同乘一個正的顯示倍率，方向不變。</strong><br>"
           "第 2 行與第 3 行把第二個主成分的得分與負荷量同時乘上 −1。"
           "同時翻兩邊，圖只是上下鏡射，任何結論都不變。這正是 P05 要講的符號不唯一。"
           "本頁的 biplot 直接用儲存格 29 那組負荷量，跟課本表 12.1 的數字逐位相同。")}

{quiz("qBi", "QUIZ · 讀 biplot",
      "USArrests 的 PC1 對三個犯罪變數的負荷約為 0.54、0.58、0.54，PC2 對 UrbanPop 的負荷約為 0.87。哪個解讀合理？",
      [(True, "PC1 主要綜合犯罪程度，PC2 的組成以都市化程度最突出",
        "對。箭頭座標呈現各變數在主成分中的係數；這是解讀主成分組成的依據。"),
       (False, "UrbanPop 的原始變異數一定比其他變數大",
        "不對。這張圖使用標準化後的資料，負荷量表示主成分線性組合的係數。原始變異數需回原資料計算。"),
       (False, "只要兩支負荷量箭頭垂直，就能證明兩個原始變數獨立",
        "不對。本圖的箭頭夾角不能直接換成相關係數；即使相關係數為 0，也不代表獨立。")])}
"""

# ── P03 另一種解釋 ─────────────────────────────────────────────────────
BODIES["lowrank"] = f"""
  <p>到目前為止主成分的定義是「變異最大的方向」。現在換一個完全不同的角度看它，
  兩種定義會得到相同的主成分。</p>

  <p>第一主成分的負荷向量所定義的那條直線，是 p 維空間中<strong>離所有資料點平均平方距離最近</strong>
  的那條線。前兩個主成分張出的平面，是離所有資料點最近的那個平面（ISLP 圖 12.2 左）。
  前 M 個主成分張出的是最近的 M 維超平面。</p>

  <p>把「最近」寫成最佳化問題就清楚了。置中後的資料矩陣 $\\mathbf{{X}}$，
  在所有 $x_{{ij}} \\approx \\sum_{{m=1}}^{{M}} a_{{im}} b_{{jm}}$ 這種形式的近似裡，
  找殘差平方和最小的那一組：</p>

  $$\\min_{{A \\in \\mathbb{{R}}^{{n\\times M}},\\, B \\in \\mathbb{{R}}^{{p\\times M}}}}
    \\left\\{{ \\sum_{{j=1}}^{{p}} \\sum_{{i=1}}^{{n}}
    \\Big( x_{{ij}} - \\sum_{{m=1}}^{{M}} a_{{im}} b_{{jm}} \\Big)^2 \\right\\}}$$

  <p>可選一組最優解，令 $\\hat a_{{im}}$ 為得分 $z_{{im}}$、$\\hat b_{{jm}}$ 為負荷量 $\\phi_{{jm}}$；一般因子表示並不唯一。
  也就是說：<strong>「變異最大」與「近似誤差最小」是同一個問題的兩種寫法。</strong>
  ISLP 式 12.11 給出這個分解：</p>

  $$\\underbrace{{\\sum_{{j=1}}^{{p}} \\frac{{1}}{{n}} \\sum_{{i=1}}^{{n}} x_{{ij}}^2}}_{{\\text{{資料的總變異}}}}
    = \\underbrace{{\\sum_{{m=1}}^{{M}} \\frac{{1}}{{n}} \\sum_{{i=1}}^{{n}} z_{{im}}^2}}_{{\\text{{前 }} M \\text{{ 個主成分的變異}}}}
    + \\underbrace{{\\frac{{1}}{{n}} \\sum_{{j=1}}^{{p}} \\sum_{{i=1}}^{{n}}
      \\Big( x_{{ij}} - \\sum_{{m=1}}^{{M}} z_{{im}}\\phi_{{jm}} \\Big)^2}}_{{M \\text{{ 維近似的 MSE}}}}$$

  <p>左邊是固定的，所以中間變大就等於右邊變小。這也是為什麼下一節的 PVE
  可以直接讀成「近似的 $R^2$」。</p>

{info("實務上怎麼算：SVD", '''求主成分不必真的做特徵分解。把置中後的資料矩陣做
  <strong>奇異值分解</strong>（singular value decomposition, SVD）
  $\\mathbf{X} = \\mathbf{U}\\mathbf{D}\\mathbf{V}^{\\mathsf T}$，
  $\\mathbf{V}$ 的每一欄就是負荷向量、$\\mathbf{U}\\mathbf{D}$ 就是得分矩陣。
  <code>numpy.linalg.svd</code> 比自己算 $\\mathbf{X}^{\\mathsf T}\\mathbf{X}$ 的特徵向量穩定得多，
  而且下一節的矩陣補全就是靠它一步步逼近的。''')}

  <h3 id="dx-svd">講義完整實作：SVD 與 <code>components_</code> 的關係</h3>
{card("講義 12 · np.linalg.svd 取出負荷矩陣",
      lab_code(CH, 48) + "\n\n" + lab_code(CH, 50), lab_output(CH, 50), src=src("48、50、51"),
      out_tag="預期輸出（儲存格 50）",
      note="lab 的變數 <code>V</code> 儲存的是數學上的 Vᵀ（NumPy 的第三個回傳值），"
           "因此它的每一列才是負荷向量，只差符號。跟上一節儲存格 29 的 "
           "<code>components_</code> 比：第 1、3、4 列整列變號，第 2 列一模一樣。<br>"
           "lab 儲存格 51 又印了一次 <code>components_</code>，但<strong>前面的 biplot 程式已經把 "
           "PC2 翻號了</strong>，所以第 2 列跟儲存格 29 不同，差異來自同一個物件已被就地修改。"
           "儲存格 53 與 54 也是同一件事：<code>U * D</code> 跟 <code>scores</code> 差整組符號。")}

{qa("觀念釐清", [
    ("Q：既然「變異最大」與「近似最好」是同一件事，為什麼課本要講兩次？",
     "<p>因為它們通往不同的用途。</p>"
     "<p>「變異最大」的說法讓你<strong>解讀</strong>主成分：負荷量告訴你這個方向由哪些變數組成，"
     "PC1 是「整體犯罪率」、PC2 是「都市化」這種話就是從這裡讀出來的。</p>"
     "<p>「近似最好」的說法讓你<strong>把 PCA 當工具用</strong>。既然前 M 個主成分是最佳的秩 M 近似，"
     "那它就可以拿來壓縮（將 p 個原值壓成 M 個得分）、去雜訊"
     "（NCI60 那種資料常先取前幾個主成分再分群）、以及最直接的——"
     "<strong>填補缺失值</strong>。下一節 P06 的矩陣補全整個建立在這個解釋上，"
     "從「變異最大」那邊完全看不出來要怎麼做。</p>"),
])}

{quiz("qLow", "QUIZ · 最佳低維近似",
      "式 12.11 說「總變異 = 前 M 個主成分的變異 + M 維近似的 MSE」。由此可以推出什麼？",
      [(True, "把前 M 個主成分的變異最大化，等於把 M 維近似的誤差最小化",
        "對。左邊那項只跟資料有關、是固定的，所以右邊兩項是零和的。"
        "這就是「變異最大」與「近似最近」兩種說法等價的代數證明。"),
       (False, "M 愈大，前 M 個主成分的變異愈大，所以近似誤差也愈大",
        "方向剛好反了。M 愈大，第二項愈大 ⇒ 第三項（誤差）愈<strong>小</strong>。"
        "M = min(n−1, p) 時誤差為 0，近似變成完全相等。"),
       (False, "只有在資料標準化過的情況下這個等式才成立",
        "不對。這個等式只需要每一欄<strong>置中</strong>（平均為 0），不需要縮放。"
        "標準化影響的是主成分本身長什麼樣（P05 會講），不影響這個分解是否成立。")])}
"""

# ── P04 PVE ───────────────────────────────────────────────────────────
_pve_code = lab_code(CH, 35) + "\n\n" + lab_code(CH, 37) + "\n\n" + lab_code(CH, 39)

BODIES["pve"] = f"""
  <p>壓到 2 維畫出來很方便，但<strong>丟掉了多少東西？</strong>這個問題的答案叫做
  <strong>解釋變異比例</strong>（proportion of variance explained, PVE）。</p>

  <p>置中後資料的總變異是 $\\sum_{{j=1}}^{{p}} \\frac{{1}}{{n}}\\sum_{{i=1}}^{{n}} x_{{ij}}^2$，
  第 m 個主成分的變異是 $\\frac{{1}}{{n}}\\sum_{{i=1}}^{{n}} z_{{im}}^2$，所以</p>

  $$\\mathrm{{PVE}}_m
    = \\frac{{\\sum_{{i=1}}^{{n}} z_{{im}}^2}}{{\\sum_{{j=1}}^{{p}}\\sum_{{i=1}}^{{n}} x_{{ij}}^2}},
    \\qquad
    \\mathrm{{PVE}}_{{1:M}} = \\sum_{{m=1}}^{{M}} \\mathrm{{PVE}}_m
    = 1 - \\frac{{\\mathrm{{RSS}}_M}}{{\\mathrm{{TSS}}}}$$

  <p>所有 $\\min(n-1,p)$ 個 PVE 加起來剛好是 1。累積 PVE 就是「前 M 個主成分留住了幾成」，
  由上一節的式 12.11，它同時也是「用前 M 個主成分近似資料矩陣」的 $R^2$。</p>

{viz(chart("w07screeChart", "tall",
           "。此圖的重點：USArrests 的四個 PVE 是 62.0% / 24.7% / 8.9% / 4.3%，"
           "第二個之後就掉下來了，所以留兩個主成分（累積 86.8%）是合理的選擇。"),
     [rows_card("滑桿選的 M",
                [("M", "2", "w07screeM"), ("累積 PVE（留住的變異）", "—", "w07screeKeep"),
                 ("丟掉的變異", "—", "w07screeLost"),
                 ("M 維近似的 RSS / TSS", "—", "w07screeRss"),
                 ("要存幾個數字", "—", "w07screeCost")]),
      info_card("怎麼看這張圖",
                '<span style="color:var(--accent2);font-weight:700;">實線</span>是每個主成分自己的 '
                'PVE（這就是 <strong>scree plot</strong>），'
                '<span style="color:var(--accent3);font-weight:700;">虛線</span>是累積 PVE。'
                '虛線碰到 1.0 表示所有主成分都用上了、近似變成完全相等。', "圖 12.3"),
      info_card("肘點在哪裡？",
                '從 62% 掉到 24.7% 是一個大落差，從 24.7% 掉到 8.9% 又是一個。'
                '課本的說法是「第二個主成分之後有一個<strong>肘點</strong>（elbow）」——'
                '第三個只解釋不到 10%、第四個不到一半的一半。<br>'
                '<strong>肘點由目測判斷，選擇可能因人而異。</strong>'
                'NCI60 那種資料前七個主成分合起來也只有 40%，照樣只能目測。')],
     "w07screeStatus", "拖滑桿改變 M，看留住多少變異、丟掉多少。",
     '<label class="slider-label" style="margin-right:.3rem;">M =</label>'
     '<input type="range" id="w07screeSlider" min="1" max="4" step="1" value="2" '
     'oninput="w07screeSet()" style="width:130px;accent-color:var(--accent3);">'
     '<span id="w07screeVal" style="min-width:22px;font-family:\'JetBrains Mono\',monospace;'
     'font-size:.82rem;color:var(--accent);font-weight:600;">2</span>'
     '<button class="btn btn-toggle" onclick="w07screeToggleCum()">切換 只看 PVE / 加上累積</button>',
     provenance=("course-data", "USArrests 標準化 PCA；PVE 與 Ch12 lab 儲存格 39 對照，對應 ISLP 圖 12.3。"))}

  <h3 id="dx-pve">講義完整實作：<code>explained_variance_ratio_</code></h3>
{card("講義 12 · 得分的標準差、變異數與 PVE", _pve_code, lab_output(CH, 39),
      src=src("35、37、39"), out_tag="預期輸出（儲存格 39）",
      note="三格印的是同一件事的三種寫法："
           "<code>scores.std(0, ddof=1)</code> 是得分的標準差、"
           "<code>explained_variance_</code> 是它的平方、"
           "<code>explained_variance_ratio_</code> 是再除以總和。"
           "第一個 <strong>0.62006</strong> 就是課本說的「第一主成分解釋了 62.0% 的變異」。"
           "lab 儲存格 41／43 用 <code>cumsum()</code> 畫出累積版，就是課本圖 12.3 右。")}

{quiz("qPve", "QUIZ · PVE 與 scree plot",
      "USArrests 的四個 PVE 是 0.620、0.247、0.089、0.043。如果我只留前兩個主成分，"
      "那 50×4 的資料矩陣被近似得多好？",
      [(True, "近似的 R² 是 0.868，也就是殘差平方和只剩總平方和的 13.2%",
        "對。累積 PVE = 0.620 + 0.247 = 0.868，而由式 12.11，累積 PVE 就是 1 − RSS<sub>M</sub>/TSS。"
        "所以「解釋了 86.8% 的變異」與「近似的 R² 是 0.868」是同一句話。"),
       (False, "無法判斷，PVE 只說變異被解釋多少，跟近似的好壞沒有關係",
        "這是最常見的誤解。式 12.11 把總變異拆成「前 M 個主成分的變異」加「M 維近似的 MSE」，"
        "兩者是零和的——PVE 高就等於近似誤差小，兩件事綁在一起。"),
       (False, "近似誤差是 0.089 + 0.043 = 0.132 個單位的 MSE",
        "數字對、單位錯。0.132 是<strong>比例</strong>（佔總平方和的 13.2%）；MSE 的絕對值還取決於總平方和。"
        "要換成絕對值得再乘上 TSS。")])}
"""

# ── P05 尺度化與符號 ───────────────────────────────────────────────────
BODIES["scaling"] = f"""
  <p>這一節討論兩個實務問題：<strong>做 PCA 之前要不要標準化</strong>，
  以及<strong>算出來的符號可以信到什麼程度</strong>。</p>

  <h3>一、尺度：不標準化就等於在比單位</h3>

  <p>PCA 找的是「變異最大」的方向。問題是變異數<strong>跟單位有關</strong>：
  USArrests 的 Assault 是「每十萬人的件數」，變異數 6945；Murder 也是每十萬人，但只有 18.97。
  不標準化的話，第一主成分幾乎整支押在 Assault 上（負荷量 0.995），
  其他三個變數等於沒參與。回到 P02 那個
  <a href="#biplot">biplot 元件</a>把 toggle 切到「未標準化」就看得到。</p>

  <p>更糟的是這個結果<strong>是任意的</strong>。如果 Assault 改成「每一百人的件數」，
  數值全部除以 1000，變異數變成原來的百萬分之一，它就從主宰者變成陪襯。
  <strong>沒有人希望分析結論取決於別人當年怎麼選單位</strong>，所以慣例是先標準化。</p>

{info("什麼時候不該標準化", '''變數<strong>本來就同單位、而且尺度差異本身有意義</strong>的時候。
  最典型的是基因表現量：p 個基因都用同一種方法測、同一個單位，
  某些基因的變異大就是生物上的事實，縮成 1 會丟掉這部分訊息。
  lab 對 NCI60 還是做了 <code>StandardScaler()</code>，但也在旁邊註明
  「這裡其實可以合理主張不要縮放」。要依分析目的決定是否縮放。''', "warm")}

{table(["情況", "要不要標準化", "為什麼"],
       [["變數單位不同（USArrests、房價資料）", "<strong>要</strong>",
         "否則數值變異大的欄位可能主導主成分"],
        ["同單位但變異差很多", "看情況", "先判斷變異差異是要保留的訊號，還是需要調整的權重"],
        ["同單位、尺度差異有意義（基因表現、畫素）", "看情況", "縮放會把真實的變異差異抹掉"],
        ["已經是比例或分數（0–1 之間）", "看情況", "相同範圍不保證相同變異，依分析目的決定"],
        ["變數是 0/1 指示變數", "小心", "標準化會放大罕見類別，考慮別的方法"]])}

  <h3>二、符號：翻掉不影響任何結論</h3>

  <p>負荷向量描述的是一個<strong>方向</strong>。把 $\\phi_1$ 整支乘上 $-1$，
  它指的還是同一條直線，只是箭頭朝反邊；投影後的變異數 $\\mathrm{{Var}}(-Z) = \\mathrm{{Var}}(Z)$
  也沒變。所以最佳化問題有兩個一樣好的解，套件挑哪一個是實作細節。</p>

  <p>關鍵在於<strong>要一起翻</strong>：近似式用的是乘積 $z_{{im}}\\phi_{{jm}}$，
  兩個都乘 $-1$ 乘積不變，重建出來的資料一模一樣。lab 儲存格 33 就是這樣做的
  （<code>scores[:,1] *= -1</code> 與 <code>components_[1] *= -1</code> 成對出現）。</p>

  <h3 id="dx-var">講義完整實作：先看變異數，再決定要不要標準化</h3>
{card("講義 12 · USArrests 的平均與變異數",
      lab_code(CH, 11) + "\n\n" + lab_code(CH, 15) + "\n\n" + lab_code(CH, 17),
      lab_output(CH, 17), src=src("11、15、17"), out_tag="預期輸出（儲存格 17）",
      note="<strong>6945 對 18.97，差了 366 倍。</strong>看到這種數字就知道非標準化不行了。<br>"
           "注意載入方式是 <code>get_rdataset('USArrests').data</code>（statsmodels 去抓 R 的資料集），"
           "<code>load_data()</code> 所用的 <code>ISLP</code> 資料集中沒有 <code>USArrests</code>，因此改由前述來源讀取。"
           "資料的索引是州名，所以 <code>mean()</code>／<code>var()</code> 是逐欄算的。")}

{qa("觀念釐清", [
    ("Q：主成分的符號（正負）為什麼不唯一？這會影響結論嗎？",
     "<p>因為最佳化問題只約束了「方向」與「長度」，沒有約束「朝哪一邊」。"
     "$\\phi_1$ 與 $-\\phi_1$ 定義同一條直線；投影後 $Z_1$ 與 $-Z_1$ 的變異數相同，"
     "所以兩者都是最佳解，套件回傳哪一個取決於底層的 LAPACK 實作。"
     "同一份資料用 <code>numpy.linalg.svd</code> 與 <code>sklearn</code> 的 "
     "<code>PCA()</code> 跑，就可能拿到整組相反的符號（lab 儲存格 50 與 51 就差在這裡）。</p>"
     "<p><strong>不影響任何實質結論</strong>，但會影響你「怎麼說」。"
     "如果 PC1 的負荷量全是正的，你會說「PC1 高 = 犯罪率高」；符號翻掉之後，"
     "同一個主成分要說成「PC1 高 = 犯罪率低」。得分也一起翻，"
     "所以哪些州靠在一起、哪些州離得遠——完全一樣。</p>"
     "<p>實務上的兩個建議：（1）自己定一個約定並寫在報告裡，"
     "例如「讓負荷量總和為正」或「讓某個指標變數的負荷量為正」；"
     "（2）比較兩次分析的結果時，先對齊符號再比，不然會誤以為結果不穩定。</p>"),
    ("Q：為什麼 PCA 之前幾乎一定要標準化？什麼情況下不該標準化？",
     "<p>因為 PCA 的目標函數是變異數，而變異數的大小跟單位有關。"
     "USArrests 的 Assault 變異數 6945、Murder 只有 18.97，"
     "不標準化的話 PC1 的負荷量在 Assault 上是 0.995、在 Murder 上是 0.042——"
     "第一主成分退化成「Assault 換個名字」，PCA 什麼都沒做。</p>"
     "<p>更關鍵的是：這個結果會隨著單位改變。把 Assault 的單位從「每十萬人」改成「每百人」，"
     "它的變異數變成百萬分之一，立刻讓位給 UrbanPop。"
     "<strong>結論不該取決於資料當初是用什麼單位記錄的</strong>，"
     "所以這裡先標準化，讓各變數以相同尺度參與分析。</p>"
     "<p>不該標準化的情形：變數同單位、而且變異數的差異本身是你想保留的資訊。"
     "基因表現量、影像的畫素值、同一種感測器的多個通道都屬於這一類。"
     "即使每欄都在 0 到 1 之間，變異數也可能不同；是否標準化仍要看這些變異差異是否有分析上的意義，不能只看範圍。"
     "判斷的準則很簡單：<strong>問自己「如果某一欄乘上 1000，我希望結論改變嗎？」</strong>"
     "不希望就標準化。</p>"),
])}

{quiz("qScale", "QUIZ · 尺度與符號",
      "同一份 USArrests，A 同學算出 PC1 的負荷量是 <code>[0.54, 0.58, 0.28, 0.54]</code>，"
      "B 同學算出 <code>[-0.54, -0.58, -0.28, -0.54]</code>。發生了什麼事？",
      [(True, "兩人算的是同一個主成分，只差整組符號；只要得分也跟著反號，所有結論都一樣",
        "對。負荷向量描述的是方向，φ 與 −φ 是同一條直線。B 同學的得分會是 A 同學的相反數，"
        "兩人畫出來的 biplot 是彼此的鏡射，誰離誰近完全一樣。"),
       (False, "B 同學一定弄錯了，因為負荷量的平方和要等於 1，不能是負的",
        "平方和的約束沒被違反——(−0.54)² 跟 0.54² 一樣。負荷量本來就可以是負的"
        "（USArrests 的 PC2 就有負的），平方和受到約束，各項仍可有正有負。"),
       (False, "B 同學忘了標準化，所以符號才會反過來",
        "不對。忘了標準化會讓<strong>負荷量的數值</strong>完全變樣（Assault 會變成 0.995），"
        "這裡 B 與 A 的各項絕對值相同，差異來自符號約定。")])}
"""

# ── P06 矩陣補全 ───────────────────────────────────────────────────────
_mc_code = (lab_code(CH, 56) + "\n\n" + lab_code(CH, 58) + "\n\n"
            + lab_code(CH, 60) + "\n\n" + lab_code(CH, 62) + "\n\n" + lab_code(CH, 64))

BODIES["completion"] = f"""
  <p>手上的資料矩陣有缺失值，怎麼辦？兩個常見的做法都不太好：
  整列刪掉太浪費（也不現實——缺一格就丟掉一整個州），
  用該欄的平均填補則完全<strong>沒有用到變數之間的相關</strong>。</p>

  <p>P03 說過前 M 個主成分是資料矩陣的最佳秩 M 近似。
  那反過來想：如果 $x_{{ij}} \\approx \\sum_m z_{{im}}\\phi_{{jm}}$，
  那缺掉的那一格也可以用這個式子<strong>算出來</strong>。
  這就是<strong>矩陣補全</strong>（matrix completion）。</p>

  <p>問題是要算主成分得先有完整的矩陣，要有完整的矩陣得先補值——雞生蛋蛋生雞。
  ISLP 的解法是輪流做（演算法 12.1）：先用欄平均粗填，
  算主成分、用低秩近似覆蓋缺失格、再算主成分…直到目標函數不再下降。
  只在<strong>觀測到</strong>的格子上算誤差：</p>

  $$\\min_{{A,B}} \\sum_{{(i,j)\\in\\mathcal{{O}}}}
    \\Big( x_{{ij}} - \\sum_{{m=1}}^{{M}} a_{{im}} b_{{jm}} \\Big)^2$$

  <p>$\\mathcal{{O}}$ 是觀測到的位置集合。跟 P03 的式子唯一的差別就是求和範圍，
  這個目標需要用迭代求解。</p>

{viz(svg("w07mcSvg", 190) + "\n"
     + chart("w07mcChart", "",
             "。此圖的重點：演算法 12.1 的目標函數（觀測格上的均方誤差）每一輪都下降，"
             "USArrests 上大約八輪就收斂。"),
     [rows_card("這一輪",
                [("缺失格數", "20 / 200", "w07mcMiss"), ("迭代次數", "0", "w07mcIter"),
                 ("觀測格上的 MSS", "—", "w07mcMss"),
                 ("相對改善", "—", "w07mcRel"),
                 ("補值與真值的相關", "—", "w07mcCorr")]),
      info_card("上面那張圖在看什麼",
                '每一欄是一個州（依字母序），四列是四個變數。'
                '顏色是標準化後的數值（藍 = 低、紅 = 高）。'
                '<strong>白色虛線框</strong>是被挖掉的格子；按「單步」之後它們會被填上顏色，'
                '外框變成橘色。<strong>橘框裡的顏色跟旁邊的真值像不像，就是這個方法準不準。</strong>'),
      info_card("本頁模擬的數值來源",
                '缺失位置由前端的固定種子決定，跟 lab 的 <code>np.random.seed(15)</code> 不同，'
                '所以相關係數不會剛好是 0.7114。'
                'lab 的實際執行結果列在下方程式碼卡。<br>'
                '課本另外報告了 100 次重複的平均：相關 <strong>0.63 ± 0.11</strong>；'
                '如果作弊用完整資料算，是 0.79 ± 0.08。', "ISLP §12.3")],
     "w07mcStatus", "按「單步」跑演算法 12.1 的一輪：算秩一近似 → 覆蓋缺失格 → 算目標函數。",
     '<label class="slider-label" style="margin-right:.3rem;">缺失格數</label>'
     '<input type="range" id="w07mcSlider" min="10" max="50" step="10" value="20" '
     'oninput="w07mcSetMiss()" style="width:120px;accent-color:var(--accent3);">'
     '<span id="w07mcSliderVal" style="min-width:34px;font-family:\'JetBrains Mono\',monospace;'
     'font-size:.82rem;color:var(--accent);font-weight:600;">20</span>'
     '<button class="btn btn-step" onclick="w07mcStep()">→ 單步</button>'
     '<button class="btn btn-play" onclick="w07mcRun()">▶ 跑到收斂</button>'
     '<button class="btn btn-toggle" onclick="w07mcReseed()">🔀 換缺失位置</button>'
     '<button class="btn btn-reset" onclick="w07mcReset()">重置</button>',
     provenance=("simulation", "USArrests 上的固定種子缺失位置；前端依 ISLP 演算法 12.1 即時計算低秩補值。"))}

{info("使用矩陣補全前需檢查的條件", '''<strong>1. 缺失必須是隨機的</strong>（missing at random）。
  「電子秤剛好沒電」可以補；「病人太重上不了秤」不行——缺失本身帶著資訊，
  補出來的值會系統性偏低。<br>
  <strong>2. 變數之間要有相關。</strong>低秩近似能發揮作用是因為欄與欄之間可以互相預測；
  四個互相獨立的變數，補值不會比欄平均好。<br>
  <strong>3. M 要選。</strong>選太小補不出細節，選太大會把雜訊也擬合進去。
  課本第 11 題就是叫你把缺失比例從 5% 掃到 30%、M 從 1 掃到 8，看誤差怎麼變。''', "warm")}

  <h3 id="dx-mc">講義完整實作：演算法 12.1 的三十行</h3>
{card("講義 12 · 挖掉 20 格，然後用主成分反覆填補", _mc_code, lab_output(CH, 64),
      src=src("56、58、60、62、64"), out_tag="預期輸出（儲存格 64）",
      note="讀法：<code>low_rank(Xhat, M=1)</code> 是步驟 2(a)（用 SVD 取秩一近似）、"
           "<code>Xhat[ismiss] = Xapp[ismiss]</code> 是 2(b)（<strong>只覆蓋缺失格</strong>）、"
           "<code>mss</code> 是 2(c) 的目標函數。<br>"
           "MSS 從 0.395 掉到 0.381 就幾乎不動了，第 8 輪相對誤差低於 <code>1e-7</code> 時停止。"
           "相對改善的分母使用初始值 <code>mss0</code>；<code>mss</code> 是目前值。"
           "這樣收斂輪數就不會因為把整個 X 乘上一個常數而改變。<br>"
           "挖法也有講究：先隨機選 20 個州、每州再隨機挑一個變數，"
           "所以<strong>每一列至少留三個觀測值</strong>。整列都空的話，什麼方法都補不出來。")}

{card("講義 12 · 補得準不準", lab_code(CH, 66), lab_output(CH, 66), src=src("66、68、69"),
      note="20 個補值與真值的相關係數 <strong>0.711</strong>。"
           "lab 儲存格 68–69 換成 <code>fancyimpute</code> 的 "
           "<code>SoftImpute(max_rank=1)</code> 再跑一次，相關係數幾乎一樣——"
           "這個簡短迴圈也得到了相近的結果，"
           "而真的要上線時直接用套件（它有更好的收斂控制與正則化）就好。")}

{quiz("qMc", "QUIZ · 矩陣補全",
      "演算法 12.1 的步驟 2(b) 只把<strong>缺失</strong>的格子換成低秩近似值，"
      "觀測到的格子保持原值。為什麼不乾脆全部換掉？",
      [(True, "觀測值是真實資料，是唯一的資訊來源；換掉它們就沒有東西可以把近似「拉住」了",
        "對。目標函數（式 12.12）只在觀測格上算誤差，觀測格就是這個問題的「訓練資料」。"
        "全部換成低秩近似的話，迭代會收斂到一個跟原始資料無關的秩 M 矩陣。"),
       (False, "全部換掉在數學上也對，只是會多算幾輪比較慢",
        "這會改變迭代的目標。把觀測格也覆蓋掉，下一輪的 SVD 就是對"
        "「上一輪的秩 M 近似」做分解。它已經是秩 M 了，下一輪便會停在同一個近似，失去利用觀測格修正補值的作用。"),
       (False, "因為觀測格沒有誤差，低秩近似在那些位置一定完全等於原值",
        "剛好相反：低秩近似在觀測格上<strong>也有</strong>誤差（那正是式 12.14 在算的東西）。"
        "如果沒有誤差，就不需要迭代了。")])}
"""

# ── P07 K-means ───────────────────────────────────────────────────────
_km_code = lab_code(CH, 103) + "\n\n" + lab_code(CH, 105) + "\n\n" + lab_code(CH, 107)

BODIES["kmeans"] = f"""
  <p>換一種化簡方式：不找低維座標，直接把資料<strong>分成 K 群</strong>。
  好的分群是「群內盡量像」，寫成式子就是把群內變異的總和最小化：</p>

  $$\\min_{{C_1,\\dots,C_K}} \\left\\{{ \\sum_{{k=1}}^{{K}} W(C_k) \\right\\}},
    \\qquad W(C_k) = \\frac{{1}}{{|C_k|}} \\sum_{{i,i' \\in C_k}} \\sum_{{j=1}}^{{p}}
    (x_{{ij}} - x_{{i'j}})^2$$

  <p>$W(C_k)$ 是第 k 群內所有<strong>兩點之間</strong>的平方歐氏距離總和除以群的大小。
  看起來要算 $|C_k|^2$ 個距離，但 ISLP 式 12.18 給了一個很好用的恆等式：</p>

  $$\\frac{{1}}{{|C_k|}} \\sum_{{i,i' \\in C_k}} \\sum_{{j=1}}^{{p}} (x_{{ij}} - x_{{i'j}})^2
    = 2 \\sum_{{i \\in C_k}} \\sum_{{j=1}}^{{p}} (x_{{ij}} - \\bar x_{{kj}})^2$$

  <p>右邊只需要算每個點<strong>到群心的距離</strong>。這個恆等式能減少計算量，
  也說明了演算法為何反覆更新群心與各點的分組：</p>

{info("演算法 12.2（K-means）", '''<strong>步驟 1：</strong>隨機給每一筆資料一個 1 到 K 的編號。<br>
  <strong>步驟 2：</strong>重複下面兩件事，直到指派不再改變：<br>
  &nbsp;&nbsp;<strong>(a)</strong> 算出每一群的<strong>形心</strong>（群內每個特徵的平均）。<br>
  &nbsp;&nbsp;<strong>(b)</strong> 把每一筆資料指派給<strong>最近</strong>的形心。<br>
  兩步都保證讓目標函數下降：(a) 因為平均是讓平方偏差最小的常數；
  (b) 因為換到更近的形心只會讓自己那一項變小。所以目標函數<strong>單調不增</strong>；停止還需一致處理同距點並避免空群。''')}

{viz(svg("w07kmSvg", 330),
     [info_card("演算法 12.2", '<div class="pseudo-code" id="w07kmCode" style="font-size:.72rem;">'
                '<span class="line" data-l="1">隨機指派 1..K 給每一點</span>\n'
                '<span class="line" data-l="2"><span class="kw">while</span> 指派還在變：</span>\n'
                '<span class="line" data-l="3">    <span class="com"># 2(a)</span> 群心 = 群內平均</span>\n'
                '<span class="line" data-l="4">    <span class="com"># 2(b)</span> 每點 → 最近的群心</span>\n'
                '<span class="line" data-l="5">回報這組指派</span></div>', "CODE"),
      rows_card("目前狀態",
                [("K", "3", "w07kmK"), ("第幾步", "—", "w07kmStepN"),
                 ("這一步在做什麼", "—", "w07kmPhase"),
                 ("群內平方和", "—", "w07kmWss"),
                 ("有幾點換了群", "—", "w07kmMoved")]),
      rows_card("換過的初始值",
                [("試過幾組", "0", "w07kmTried"), ("最好的收斂值", "—", "w07kmBest"),
                 ("最差的收斂值", "—", "w07kmWorst")], "圖 12.9"),
      info_card("重點在右邊那條曲線",
                '右邊畫的是群內平方和隨步數的變化。它<strong>只會往下，不會往上</strong>。'
                '這就是式 12.18 保證的事。曲線壓平就是收斂了。<br>'
                '但收斂到的是<strong>局部</strong>極小。按「換初始值」幾次，'
                '你會看到同樣的 K 收斂到不同的值（課本圖 12.9 在同一份資料上跑六次，'
                '得到三個不同的局部極小）。')],
     "w07kmStatus", "選 K 之後按「單步」，交替執行「算群心」與「重新指派」。",
     '<label class="slider-label" style="margin-right:.3rem;">K =</label>'
     '<select id="w07kmSel" class="mono" onchange="w07kmSetK()">'
     '<option value="2">2</option><option value="3" selected>3</option>'
     '<option value="4">4</option></select>'
     '<button class="btn btn-step" onclick="w07kmStep()">→ 單步</button>'
     '<button class="btn btn-play" onclick="w07kmRun()">▶ 跑到收斂</button>'
     '<button class="btn btn-toggle" onclick="w07kmReseed()">🔀 換初始值</button>'
     '<button class="btn btn-reset" onclick="w07kmReset()">重置</button>',
     provenance=("simulation", "依 Ch12 lab 的三群模擬設定與 K-means 目標函數製作；初始值由固定種子控制。"))}

  <h3 id="dx-km">講義完整實作：<code>KMeans()</code></h3>
{card("講義 12 · K = 2 的模擬資料", _km_code, lab_output(CH, 107), src=src("103、105、107"),
      out_tag="預期輸出（儲存格 107）",
      note="資料是刻意造的：前 25 筆的平均被平移過，所以真的有兩群。"
           "<code>labels_</code> 幾乎完美地把前 25 與後 25 分開，"
           "<strong>群的編號是任意的</strong>，0 與 1 交換後仍是相同的分組。"
           "這也是為什麼比較兩種分群結果要用 <code>pd.crosstab</code>，不能直接比對標籤。")}

{card("講義 12 · n_init 為什麼要設大", lab_code(CH, 113), lab_output(CH, 113), src=src("113"),
      note="<code>inertia_</code> 就是群內平方和（式 12.17 要最小化的那個）。"
           "<code>n_init=1</code> 得到 <strong>76.85</strong>、<code>n_init=20</code> 得到 "
           "<strong>75.06</strong>——同一份資料、同一個 K、同一個 <code>random_state</code>，"
           "差別只在試了幾組初始值。<br>"
           "<strong>76.85 是演算法收斂到的一個局部極小</strong>，程式不會警告你。"
           "所以 lab 的建議是：<code>n_init</code> 設 20 或 50，"
           "並且一定要設 <code>random_state</code> 讓結果可重現。")}

{qa("觀念釐清", [
    ("Q：K-means 為什麼每次跑可能給不同答案？該怎麼辦？",
     "<p>因為演算法 12.2 的第 1 步是<strong>隨機</strong>指派。"
     "之後的每一步都只保證目標函數下降，不保證下降到全域最小。"
     "它會滑進離初始位置最近的那個「盆地」就停住。"
     "把 n 筆資料分成 K 群大約有 $K^n$ 種方式，要真的找到全域最小得全部列舉，這不可能，"
     "所以我們接受局部極小。</p>"
     "<p>ISLP 圖 12.9 把同一份資料跑六次，得到三個不同的局部極小：目標函數 235.8（四次）、"
     "320.9、310.9。其中 235.8 明顯把三群分得最開。"
     "重點是：<strong>如果你只跑一次，剛好抽到 320.9 那組初值，程式不會告訴你有問題。</strong></p>"
     "<p>標準做法就是<strong>多重初始化</strong>：跑很多組不同的初值，"
     "回報目標函數最小的那一次。<code>scikit-learn</code> 的 <code>n_init</code> 就是這件事"
     "（sklearn 1.6.1 預設為 auto，k-means++ 執行 1 次、random 執行 10 次；Lab 明設 20 或 50）。另外一定要設 <code>random_state</code>——"
     "固定種子可讓別人重現這組數字。"
     "上面那張元件的「換初始值」按鈕，按幾次就會看到這個現象。</p>"),
])}

{quiz("qKm", "QUIZ · K-means",
      "為什麼 K-means 的群內平方和一定會單調下降，最後一定會停？",
      [(True, "步驟 2(a) 用群內平均使平方偏差最小、步驟 2(b) 把點移到更近的形心，兩步都不會讓目標變大",
        "對。而且可能的指派方式只有有限多種，目標函數又單調不增，"
        "所以不可能無限循環——一定會在某一步之後指派不再改變。"),
       (False, "因為每一步都會減少群數，群數減到 K 就停了",
        "不對。K-means 的群數從第一步開始就固定是 K，全程不變。"
        "下一節的階層式分群會逐步合併群；K-means 則全程維持 K 群。"),
       (False, "因為 scikit-learn 設了 max_iter 上限，跑到上限就停",
        "<code>max_iter</code> 提供迭代次數上限；停止的數學理由是收斂。"
        "K-means 在數學上就保證會收斂（通常十幾輪內），碰到 <code>max_iter</code> 反而是異常。")])}
"""

# ── P08 階層式分群 ─────────────────────────────────────────────────────
_hc_code = lab_code(CH, 117) + "\n\n" + lab_code(CH, 123) + "\n\n" + lab_code(CH, 127)

BODIES["hclust"] = f"""
  <p>K-means 有個明顯的麻煩：<strong>你得先決定 K</strong>。
  階層式分群不必。它一次把 1 到 n 群的所有結果都算出來，畫成一棵樹，
  你要幾群就切在對應的高度。</p>

  <p>凝聚式（agglomerative，也叫 bottom-up）的做法如下：</p>

{info("演算法 12.3（階層式分群）", '''<strong>步驟 1：</strong>每一筆資料自己是一群，
  算出所有 $\\binom{n}{2}$ 對的相異度。<br>
  <strong>步驟 2：</strong>從 i = n 做到 2：<br>
  &nbsp;&nbsp;<strong>(a)</strong> 在目前 i 群裡找<strong>最相似</strong>的一對，把它們合併。
  這一對的相異度就是樹上合併的<strong>高度</strong>。<br>
  &nbsp;&nbsp;<strong>(b)</strong> 重算剩下 i − 1 群之間的相異度。''')}

  <p>讀樹狀圖（dendrogram）時，要區分合併高度與水平位置：</p>

{info("用合併高度讀樹狀圖", '''兩筆資料有多相似，看的是<strong>它們所在的分支第一次合併的高度</strong>，
  水平方向的距離由排版決定。<br>
  ISLP 圖 12.12 的例子：第 9 號與第 2 號在圖上左右相鄰，
  但第 9 號跟第 2、8、5、7 號都是在同一個高度（約 1.8）才合併的，
  所以它跟這四個的相似度完全一樣。<br>
  原因是每一次合併都可以把左右兩支<strong>對調</strong>而不改變樹的意義，
  n 個葉子有 $2^{n-1}$ 種等價的畫法。水平位置只是其中一種排法而已。''', "warm")}

  <p>剩下的問題是：兩<strong>群</strong>之間的相異度怎麼定？這叫做
  <strong>連結方式</strong>（linkage），四種常見的定義在下面那張表。
  換 linkage，樹的形狀會整個變。這是這一節最重要的實驗。</p>

{viz(svg("w07dendroSvg", 350),
     [rows_card("這一刀切出什麼",
                [("linkage", "complete", "w07dendroLk"), ("切在高度", "—", "w07dendroH"),
                 ("切出幾群", "—", "w07dendroK"),
                 ("最高的合併", "—", "w07dendroMax"),
                 ("「一次只黏一顆」的合併次數", "—", "w07dendroChain")]),
      info_card("怎麼玩",
                '拖動<strong>橘色虛線</strong>（或用滑桿）上下移動切線，左邊的散佈圖會同步上色。'
                '往上切群數變少、往下切變多。<br>'
                '用下拉選單比較：把 linkage 換成 <strong>single</strong>，'
                '觀察樹狀圖如何變成鏈狀。'),
      info_card("single linkage 的鏈狀效應",
                'single 取兩群之間<strong>最小</strong>的距離，'
                '所以只要有一個點靠近某個大群，整群就被拉過去。'
                '結果是一個很大的群不斷把單一觀測值一顆一顆黏上去（trailing cluster），'
                '切下去往往得到「一大群 + 幾個單點群」。'
                '<strong>右側那個「一次只黏一顆」的次數就是在量這件事。</strong>', "圖 12.14"),
      info_card("centroid 的反轉",
                '把 linkage 換成 <strong>centroid</strong>，注意有些合併會出現'
                '<strong>反轉</strong>（inversion）：兩群合併的高度比它們各自的高度還低，'
                '線段變成往上長。這種樹很難解讀，所以統計上偏好 complete 與 average。')],
     "w07dendroStatus", "拖動橘色切線改變群數，用下拉選單比較四種 linkage。",
     '<label class="slider-label" style="margin-right:.3rem;">linkage</label>'
     '<select id="w07dendroSel" class="mono" onchange="w07dendroSetLk()">'
     '<option value="complete" selected>complete</option>'
     '<option value="average">average</option>'
     '<option value="single">single</option>'
     '<option value="centroid">centroid</option></select>'
     '<label class="slider-label" style="margin:0 .3rem 0 .5rem;">切線高度</label>'
     '<input type="range" id="w07dendroSlider" min="2" max="98" step="1" value="55" '
     'oninput="w07dendroFromSlider()" style="width:120px;accent-color:var(--accent3);">'
     '<button class="btn btn-reset" onclick="w07dendroReset()">重置</button>',
     provenance=("simulation", "固定種子 12 的三群模擬；linkage matrix 由 scipy 計算，形狀比照 ISLP 圖 12.10。"))}

{table(["Linkage", "群間相異度的定義", "樹的形狀", "評語"],
       [["<strong>Complete</strong>", "兩群之間<strong>最大</strong>的那個距離",
         "平衡、群大小相近", "最常用；對離群值不算敏感"],
        ["<strong>Average</strong>", "所有跨群配對距離的<strong>平均</strong>",
         "平衡", "最常用；統計上性質較好"],
        ["<strong>Single</strong>", "兩群之間<strong>最小</strong>的那個距離",
         "鏈狀、拖尾", "容易產生一大群 + 多個單點群，少用"],
        ["<strong>Centroid</strong>", "兩群<strong>形心</strong>之間的距離",
         "可能出現反轉", "基因體學常用，但反轉讓樹難以解讀"]])}

  <h3>相異度也要選：歐氏距離還是相關係數？</h3>

  <p>前面一直用歐氏距離。若分析著重<strong>輪廓的形狀</strong>，可以改用相關係數：
  兩位顧客一個買很多、一個買很少，但買的品項比例一致——
  歐氏距離很大，<strong>相關係數距離</strong>（$1 - r_{{ii'}}$）很小。
  ISLP 圖 12.15 就是這個對比。哪個對，取決於你的科學問題，沒有預設答案。</p>

  <h3 id="dx-hc">講義完整實作：<code>AgglomerativeClustering</code> 與 <code>cut_tree</code></h3>
{card("講義 12 · 建樹、畫樹、切樹", _hc_code, lab_output(CH, 127),
      src=src("117、119、123、127"), out_tag="預期輸出（儲存格 127）",
      note="<code>distance_threshold=0</code> 加 <code>n_clusters=None</code> 是"
           "「把整棵樹算完、先不要切」的寫法。<br>"
           "<code>scikit-learn</code> 不直接給 <code>scipy</code> 畫圖要的 "
           "<strong>linkage matrix</strong>，所以要用 <code>ISLP.cluster.compute_linkage()</code> 轉一次。"
           "<code>color_threshold=-np.inf</code> 是關掉 <code>dendrogram()</code> "
           "預設的自動上色（預設會暗示一個切法，容易誤導）。<br>"
           "<code>cut_tree(..., n_clusters=4)</code> 回傳每一筆資料的群編號。"
           "也可以給 <code>height=5</code> 用高度切——本頁那條橘色虛線做的就是這件事。")}

{quiz("qHc", "QUIZ · 讀樹狀圖",
      "在一棵樹狀圖上，第 3 號與第 7 號葉子左右緊鄰，但它們所在的分支要到高度 8 才合併；"
      "第 3 號與第 20 號隔了很遠，卻在高度 2 就合併了。誰跟第 3 號比較相似？",
      [(True, "第 20 號，因為相似度看的是「第一次合併的高度」，2 比 8 低",
        "對。水平位置完全沒有意義。每個合併點的左右兩支都可以對調，"
        "n 個葉子有 2^(n−1) 種等價畫法。只有縱軸的高度帶資訊。"),
       (False, "第 7 號，因為在樹狀圖上相鄰代表被歸在同一個小群",
        "這是最常見的誤讀。相鄰只是某一種排法的結果；ISLP 圖 12.12 就是專門用來打破這個直覺的例子。"),
       (False, "看不出來，樹狀圖只能看群數，不能比較個別觀測值",
        "不對。樹狀圖<strong>可以</strong>比較個別觀測值，方法就是看它們第一次合併的高度。"
        "那個高度正是兩群合併時的相異度。")])}
"""

# ── P09 分群的實務問題 ─────────────────────────────────────────────────
_vs_code = lab_code(CH, 152) + "\n\n" + lab_code(CH, 176)

BODIES["practical"] = f"""
  <p>實際分群時，前處理與參數選擇都會影響結果。ISLP §12.4.3 把它們列成一張清單，
  每一項都會實質改變結果：</p>

  <ul>
    <li>要不要先<strong>標準化</strong>？</li>
    <li>階層式分群：用什麼<strong>相異度</strong>？什麼 <strong>linkage</strong>？樹要<strong>切在哪</strong>？</li>
    <li>K-means：<strong>K 取多少</strong>？</li>
    <li>資料裡的<strong>離群值</strong>怎麼辦？</li>
  </ul>

  <p>下面這個元件沿用課本圖 12.16 的「襪子與電腦」情境；課本提供概念，逐筆數值另作示意設定。
  八位顧客的購買次數、單價與離群值都是本站為呈現尺度效應而設定的示意值。
  <strong>它只用來說明：資料不變而尺度改變時，K = 2 的分群可能跟著改變，
  不能把畫面上的群或 WSS 當成課本實證結果。</strong></p>

{viz(svg("w07practSvg", 340),
     [rows_card("K = 2 的結果",
                [("目前的尺度", "原始次數", "w07practMode"),
                 ("第 1 群", "—", "w07practG1"), ("第 2 群", "—", "w07practG2"),
                 ("分群其實由誰決定", "—", "w07practDrv"),
                 ("群內平方和", "—", "w07practWss")]),
      info_card("三種尺度在做什麼",
                '<strong>原始次數：</strong>襪子 0–11 雙、電腦 0–1 台。'
                '襪子的變異大得多，距離幾乎只由襪子決定，電腦等於沒參與。<br>'
                '<strong>標準化：</strong>兩個變數都變成變異數 1，電腦終於有影響力——'
                '分群變成「有買電腦」與「沒買電腦」。<br>'
                '<strong>花費金額：</strong>電腦一台 1400 元、襪子一雙 2 元，'
                '換算成金額之後<strong>反過來由電腦主宰</strong>。', "圖 12.16"),
      info_card("加入離群值",
                '按下去會加入第 9 位顧客：買了 60 雙襪子、沒買電腦。'
                'K-means <strong>一定要把每一點分進某一群</strong>，'
                '所以這一個點會硬生生把一整群拉過去，'
                '剩下八位全部被擠進另一群。<br>'
                '課本的建議是改用混合模型（mixture model，K-means 的「軟」版本），'
                '或者先把明顯的離群值挑出來單獨處理。'),
      info_card("課本第 5 題就是這一題",
                'ISLP 第 12.6 節第 5 題：「用圖 12.16 的三種尺度各跑一次 K = 2，'
                '描述你預期看到什麼。」用上方選單切換三種尺度，就能比較結果。', "第 5 題")],
     "w07practStatus", "換一種尺度，同樣八位顧客的 K = 2 分群結果就變了。",
     '<label class="slider-label" style="margin-right:.3rem;">尺度</label>'
     '<select id="w07practSel" class="mono" onchange="w07practSetMode()">'
     '<option value="raw" selected>原始次數</option>'
     '<option value="scaled">標準化</option>'
     '<option value="dollar">花費金額</option></select>'
     '<button class="btn btn-toggle" onclick="w07practToggleOut()">加入 / 移除離群值</button>'
     '<button class="btn btn-reset" onclick="w07practReset()">重置</button>',
     provenance=("illustrative", "概念取自 ISLP 圖 12.16；課本未提供數值，購買次數、單價與離群值皆為本站自訂示意。"))}

  <h3>「分群結果對不對」有客觀標準嗎？</h3>

  <p>沒有一個通用指標能直接證明群具有實質意義。
  <strong>任何時候把資料丟去分群，它都會給你群</strong>——即使資料是純雜訊。
  要檢查的是「這些群在獨立的新資料上也會出現嗎」，
  文獻提出過不同的分群 p 值方法，其適用方式仍有爭議（細節在 ESL）。</p>

  <p>能做的是幾件比較樸素的事：</p>

{table(["做法", "怎麼做", "在檢查什麼"],
       [["換設定重跑", "換 linkage、換距離、換 K、標準化與否",
         "哪些結構每次都出現（那些比較可信）"],
        ["抽子樣本重跑", "隨機丟掉 10–20% 的資料再分群一次", "分群對擾動穩不穩（通常不太穩）"],
        ["對照外部標籤", "有領域標籤時用 <code>crosstab</code> 或 ARI 比對",
         "分群有沒有抓到已知的結構（限於<em>事後</em>檢查，避免用同一標籤調參）"],
        ["看得出解釋嗎", "每一群的變數平均長什麼樣，能不能講成一句話",
         "群有沒有實質意義，還是只是切開了連續的雲"]])}

  <h3 id="dx-vs">講義完整實作：K-means 與階層式分群給的答案不一樣</h3>
{card("講義 12 · NCI60 上兩種分群的交叉表", _vs_code, lab_output(CH, 176),
      src=src("152、172、176"), out_tag="預期輸出（儲存格 176）",
      note="同一份 NCI60（64 個細胞株 × 6830 個基因）、同樣切 4 群，"
           "兩種方法的結果<strong>略有不同</strong>："
           "K-means 的第 3 群等於階層式的第 2 群，但 K-means 的第 0 群"
           "混了階層式第 0 群的一部分加上整個第 1 群。<br>"
           "先看群編號是任意的（可用 <code>crosstab</code> 對照群的成員；直接比較編號會受任意命名影響）。"
           "lab 儲存格 172 另外把階層式的 4 群對上真實癌症類型："
           "所有白血病落在同一群，但乳癌散在三群——"
           "<strong>分群抓到了部分結構，仍有癌症類型分散在不同群中。</strong>")}

{qa("觀念釐清", [
    ("Q：分群結果「對不對」要怎麼判斷？沒有 y 的時候有沒有客觀標準？",
     "<p>沒有一個通用數字能直接證明群是真的。沒有已知群標籤時，不能直接算分類錯誤率；"
     "但仍可先訂評估目標，再比較幾何結構、穩定性或留出資料上的表現。</p>"
     "<p>常見的內部指標（silhouette、Calinski–Harabasz、gap statistic）能算，"
     "這些指標量的是<strong>幾何上的緊密與分離</strong>；群的實質意義仍需外部證據。"
     "一份純雜訊的資料照樣可以有不錯的 silhouette；"
     "反過來，兩個真實但形狀狹長交錯的子群，silhouette 會很難看。"
     "所以這些指標可以用來在同一個方法內部比較 K，不能用來宣告「分群成功」。</p>"
     "<p>可以併用三種檢查："
     "<strong>（1）穩定性</strong>——換設定、抽子樣本重跑，看哪些群每次都在；"
     "<strong>（2）可解釋性</strong>。每一群能不能用領域語言講成一句話；"
     "<strong>（3）外部驗證</strong>——在獨立的新資料上重做一次，或對上事後才知道的標籤。"
     "ISLP 將分群結果定位為<strong>形成科學假設的起點</strong>，仍需後續證據檢驗。</p>"),
    ("Q：PCA 與分群都在「找結構」，差在哪？",
     "<p>差在產出的東西是<strong>連續</strong>還是<strong>離散</strong>。"
     "PCA 給每一筆資料一組新的連續座標（得分），資料在低維空間裡還是一片雲；"
     "分群給每一筆資料一個離散的群編號，雲被切成幾塊。</p>"
     "<p>對應的假設也不同。PCA 假設「大部分變異集中在少數幾個方向」，"
     "它不假設資料裡有子群。如果真的只有一片橢圓形的雲，PCA 照樣給你很有用的答案。"
     "分群則假設「資料由幾個同質的子群組成」，如果實際上是連續漸變的，"
     "切出來的界線就是人造的。</p>"
     "<p>實務上兩者常常串起來用，而且順序有講究："
     "<strong>先 PCA 再分群</strong>是很常見的做法（lab 儲存格 178 就對 NCI60 的前五個得分向量做階層式分群），"
     "理由是前幾個主成分可以看成資料的低雜訊版本。"
     "反過來也有用：分群完之後，用前兩個主成分的散佈圖把群畫出來，"
     "因為 p > 2 的時候你沒別的辦法看。</p>"),
])}

{quiz("qPrac", "QUIZ · 分群的實務決策",
      "資料裡有兩三個明顯的離群值（例如那位買 60 雙襪子的顧客）。"
      "對 K-means 與階層式分群，下面哪個處理方式最站得住腳？",
      [(True, "兩種方法都會被離群值扭曲，因為它們強迫每一點都進某一群；"
              "該先辨識並單獨處理，或改用允許「不屬於任何群」的方法",
        "對。ISLP §12.4.3 明確提到這一點，並建議混合模型（K-means 的軟版本）。"
        "DBSCAN／HDBSCAN 也是一條路。它們把密度不足的點標成雜訊，不強迫入群。"),
       (False, "階層式分群不受影響，因為離群值會自己形成一個單獨的分支",
        "只有一半對。離群值確實常自己掛在樹的高處，"
        "但這會<strong>吃掉一個群的額度</strong>：切 3 群時可能得到「兩個離群值 + 全部其他人」，"
        "原本要觀察的結構可能被壓在一起。single linkage 更糟，離群值會把整棵樹拉成鏈狀。"),
       (False, "只要把資料標準化，離群值的影響就會被消掉",
        "不對。標準化調整的是各<strong>變數</strong>之間的相對權重，"
        "對某一<strong>筆觀測值</strong>離大家很遠這件事沒有幫助——"
        "60 雙襪子標準化之後還是離群，只是換了刻度。")])}
"""

# ── P10 流形學習與 t-SNE（ESL 進階）─────────────────────────────────────
BODIES["manifold"] = f"""
  <p class="skip-note">這一節是課堂沒細講的延伸（講義 12 · p.39–53），第一輪可以直接跳過去看
  <a href="#exercises">EX 練習</a>。t-SNE 在論文裡到處都是，解讀前應先了解它的限制。</p>

  <p>PCA 是<strong>線性</strong>投影：它只能把資料壓到一個平面上。
  可是很多高維資料的結構是彎的——想像一張捲起來的紙，
  紙上相鄰的兩點在三維空間裡可能隔得很遠，而 PCA 只會把整捲紙壓扁，把不該相鄰的點壓在一起。
  <strong>流形學習</strong>（manifold learning）就是假設資料落在一個低維的彎曲流形上，
  想辦法把它攤平。</p>

  <p>最有名的是 <strong>t-SNE</strong>（t-distributed stochastic neighbor embedding）。
  它的目標是保留資料的鄰近關係：</p>

  <ol>
    <li>在高維空間把「j 是 i 的鄰居」轉成機率 $p_{{ij}}$（距離近的機率大，用高斯核，
    寬度由 <strong>perplexity</strong> 控制）。</li>
    <li>在低維空間對同一對點也定一個機率 $q_{{ij}}$，但用<strong>重尾的 t 分佈</strong>。</li>
    <li>調整低維座標，讓兩個分佈的 KL 散度最小。</li>
  </ol>

  <p>第 2 步為什麼要換成 t 分佈？因為高維空間「裝得下」的鄰居比低維多得多，
  硬要用高斯核會讓所有點擠在一起（crowding problem）；
  t 分佈的尾巴重，允許中距離的點被推得比較遠，圖才會散開。</p>

{viz(chart("w07tsneChart", "tall",
           "。此圖的重點：PCA 的線性投影把十個數字混在一起，"
           "t-SNE 的投影呈現清楚的團，解讀仍應限於局部鄰近關係；團的大小與團間距離會受投影影響。"),
     [rows_card("目前這張圖",
                [("方法", "PCA（線性投影）", "w07tsneName"), ("點數", "—", "w07tsneN"),
                 ("原始維度", "8 × 8 = 64", "w07tsneDim"),
                 ("類別數", "10", "w07tsneCls")]),
      info_card("怎麼比",
                '同一批 1797 張手寫數字（<code>load_digits</code>，8×8 灰階）用三種方法壓到 2 維，'
                '顏色是真實的數字標籤——<strong>標籤沒有參與計算，只用來上色。</strong><br>'
                '切到 <code>perplexity = 5</code> 再切到 30，看同一份資料可以長得多不一樣。'),
      info_card("t-SNE 的四個陷阱",
                '<strong>1. 座標沒有意義</strong>，軸也沒有單位，不要說「往右邊是什麼」。<br>'
                '<strong>2. 團的大小不可信</strong>——t-SNE 會把稀疏的團擴張、密的團壓縮。<br>'
                '<strong>3. 團之間的距離不可信</strong>，全域結構不保證被保留。<br>'
                '<strong>4. 換參數就換一張圖</strong>：perplexity、學習率、初始化、隨機種子都會變。'
                '所以要多跑幾組再下結論。', "講義 p.51–53")],
     "w07tsneStatus", "同一批 1797 張手寫數字，換方法看嵌入結果怎麼變。",
     '<label class="slider-label" style="margin-right:.3rem;">方法</label>'
     '<select id="w07tsneSel" class="mono" onchange="w07tsneSet()">'
     '<option value="pca" selected>PCA</option>'
     '<option value="tsne5">t-SNE · perplexity 5</option>'
     '<option value="tsne30" selected>t-SNE · perplexity 30</option></select>',
     provenance=("course-data", "sklearn digits 全部 1797 筆；perplexity 30 沿用課程 lab 的 TSNE 設定，PCA 與 perplexity 5 用於方法比較。"))}

{info("t-SNE 的使用範圍", '''<strong>t-SNE 幾乎只能用來「看」。</strong>
  它沒有 <code>transform()</code>（新資料無法投影到既有的嵌入上，
  <code>openTSNE</code> 之類的套件才另外提供近似做法），
  也不像 PCA 有負荷量可以解讀「這個方向由哪些變數組成」。<br>
  要當前處理放進 pipeline，UMAP 比較合適。它有 <code>transform()</code>，
  lab 儲存格 86–94 就示範了「先 UMAP 再分類」，
  而且 SVC 的正確率從 0.62 拉到 0.98。<strong>但那已經是監督式的評估了</strong>，
  能這樣調就是因為有 y 可以看。''', "warm")}

  <h3 id="dx-tsne">講義完整實作：<code>TSNE</code></h3>
{card("講義 12 · digits 的 t-SNE", lab_code(CH, 74) + "\n\n" + lab_code(CH, 75),
      lab_output(CH, 75), src=src("71、72、74、75"),
      note="<code>init=\"pca\"</code> 是重要的細節：用 PCA 的結果當初始位置，"
           "比隨機初始化穩定得多，也讓結果比較可重現（配上 <code>random_state=0</code>）。<br>"
           "輸出的兩個 KL 散度值得注意：早期誇張階段（early exaggeration）250 輪之後是 61.3，"
           "其後未誇張階段到 1000 輪時報 <strong>0.754</strong>；兩階段目標不同，不能直接用比值量化改善。"
           "<strong>KL 比較須固定資料、鄰居機率與目標階段</strong>，"
           "這個數值衡量投影目標，不能直接評定群的品質。<br>"
           "lab 後面還示範了 <code>openTSNE</code>（更快）、"
           "<code>UMAP</code>（有 <code>transform()</code>）與 <code>PHATE</code>（保留軌跡結構）。")}

{quiz("qTsne", "QUIZ · t-SNE 的讀法",
      "一張 t-SNE 圖上，A 團與 B 團距離很遠，A 團看起來比 B 團大三倍。可以下什麼結論？",
      [(True, "圖無法單獨支持這些推論：t-SNE 不保證保留團的大小與團間距離",
        "對。t-SNE 只在意「局部鄰居關係」，會把稀疏的團擴張、把密的團壓縮，"
        "全域結構也不保證。應回到原始特徵檢查團內鄰居是否相似。"),
       (False, "A 群的樣本數大約是 B 群的三倍",
        "不對。面積跟樣本數無關——t-SNE 會把密度低的團攤開、密度高的團擠緊，"
        "面積不能直接代表原始密度。要看樣本數就去數點。"),
       (False, "A 與 B 距離遠，代表它們在原始 64 維空間裡也離得很遠",
        "t-SNE 的目標含吸引與排斥作用，但不要求低維的群間距離等於原始距離。"
        "若需要全域距離資訊，應另外檢查原始距離或評估 MDS 的距離保真度。")])}
"""

# ── EX ────────────────────────────────────────────────────────────────
BODIES["exercises"] = f"""
{quiz("qEx1", "EXERCISE 1 · ISLP §12.6 第 1 題（b）",
      "課本第 1 題要你先證明恆等式 12.18，再<strong>用它說明</strong>演算法 12.2 每一輪都讓"
      "目標函數 12.17 下降。這個論證的關鍵是什麼？",
      [(True, "式 12.18 把「群內兩兩距離」換成「各點到群心的距離」，"
              "於是步驟 2(a) 取平均與步驟 2(b) 取最近，各自都在最小化那個和",
        "對。平均是讓平方偏差最小的常數（這給了 2(a)），"
        "把點換到更近的群心只會讓自己那一項變小（這給了 2(b)）。"
        "兩步都不增；沒有同距歧義、群非空且改變指派時嚴格改善，配合有限種指派便會停止。"),
       (False, "因為每一輪都會有點換群，換群一定讓目標下降，所以會一直下降到 0",
        "前半句反了：收斂時就<strong>沒有</strong>點換群，那才是停止條件。"
        "而且目標函數不會降到 0（除非每群只剩一點）。它降到一個局部極小就停。"),
       (False, "因為 K-means 的目標函數是凸的，梯度下降保證收斂到全域最小",
        "目標函數對「指派」這個離散變數並不凸，K-means 也不是梯度下降。"
        "它保證的只有<strong>局部</strong>極小。這正是要設 <code>n_init</code> 的理由。")])}

{quiz("qEx2", "EXERCISE 2 · ISLP §12.6 第 4 題（b）",
      "single linkage 與 complete linkage 各做一棵樹。在 single 的樹上"
      "$\\{{5\\}}$ 與 $\\{{6\\}}$ 這兩群在某個高度合併；complete 的樹上它們也會合併。"
      "哪一棵的合併位置比較高？",
      [(True, "一樣高，因為兩群都只有一個點，最大距離與最小距離都是 d(5,6)",
        "對。linkage 的差別只在「怎麼把多個跨群配對的距離收成一個數」。"
        "兩邊都是單點時只有一個配對，取最大、最小、平均都是同一個數。"),
       (False, "complete 比較高，因為 complete linkage 的高度總是大於或等於 single",
        "這個直覺在<strong>一般情況</strong>下對（第 4 題的 (a) 小題就是這個答案），"
        "但這一題是<strong>單點對單點</strong>的特例，等號成立。"
        "這個特例需要依連結方式的定義判斷。"),
       (False, "資訊不足，要看資料才知道",
        "不對，這一題不需要任何資料。只要兩群都是單點，"
        "四種 linkage 給的高度必然都等於那兩點之間的距離。")])}

{quiz("qEx3", "EXERCISE 3 · ISLP §12.6 第 5 題",
      "課本第 5 題：用圖 12.16 的三種尺度各跑一次 K = 2（襪子與電腦），"
      "分別預期看到什麼？",
      [(True, "原始次數 → 由襪子決定；標準化 → 變成「有買電腦 / 沒買電腦」；"
              "花費金額 → 由電腦決定",
        "對。三個答案剛好對應「變異數最大的那個變數主宰歐氏距離」這一件事。"
        "本頁 P09 的元件把三種尺度都跑給你看了。"),
       (False, "三種尺度會給同樣的分群，因為 K-means 對線性變換是不變的",
        "不對。K-means 對<strong>整體</strong>的旋轉平移不變，"
        "但對<strong>逐變數</strong>乘不同常數<em>不</em>不變。那會改變各變數在距離裡的權重。"
        "線性迴歸的擬合值具有這種尺度不變性；K-means 使用的距離會受尺度影響。"),
       (False, "標準化之後電腦的影響會消失，因為 0/1 變數標準化後變異數變成 1 太小",
        "方向剛好相反。標準化把兩個變數的變異數都設成 1，"
        "電腦是從「幾乎沒有影響」變成「影響力跟襪子相同」，仍然參與分群。")])}

{quiz("qEx4", "EXERCISE 4 · ISLP §12.6 第 8 題",
      "課本第 8 題要你在 USArrests 上用兩種方式算 PVE："
      "(a) 讀 <code>explained_variance_ratio_</code>；(b) 拿 <code>components_</code> "
      "直接套式 12.10。提示裡特別警告了什麼？",
      [(True, "兩邊必須用<strong>同一份</strong>資料：(a) 用標準化後的資料跑 PCA，"
              "(b) 就也得先標準化再套公式",
        "對。式 12.10 的分母是「資料的總平方和」，標準化與否會讓它完全不同。"
        "這一題的教學意義是：第 m 個 PVE 用該主成分得分的平方和除以 TSS；"
        "把前 M 個 PVE 加總後，累積 PVE 才等於 1 − RSS<sub>M</sub>/TSS。"),
       (False, "警告 components_ 的符號可能跟公式的推導相反，要先把符號翻回來",
        "不用。式 12.10 裡負荷量是<strong>平方</strong>後才加總的，符號翻掉結果一樣。"
        "符號在別的地方會咬人（解讀方向、比較兩次分析），但不在這裡。"),
       (False, "警告要用 ddof=1 算變異數，否則兩邊差一個 n/(n−1) 的因子",
        "PVE 是比例，分子分母的 ddof 會約掉，所以不影響。"
        "差異在於兩邊<strong>用了不同的資料</strong>（一邊標準化、一邊沒有）。")])}
"""

# ── REF ───────────────────────────────────────────────────────────────
BODIES["reference"] = f"""
  <p>考前把這一頁掃過去就好。</p>

  <h3>PCA 與分群：同樣在化簡，問的問題不同</h3>
{table(["", "PCA", "K-means", "階層式分群"],
       [["產出", "連續的低維座標（得分）", "K 個離散群標籤", "一棵樹（1 到 n 群都在裡面）"],
        ["要先決定", "M（留幾個主成分）", "K", "相異度、linkage、切在哪"],
        ["有隨機性嗎", "精確分解無隨機性；近似求解器可能有", "<strong>有</strong>（初始指派）", "沒有"],
        ["結果唯一嗎", "相異特徵值的方向僅差符號；重根可旋轉", "局部極小，換初值會變", "無距離 ties 且規則固定時確定；左右翻轉只改畫法"],
        ["要標準化嗎", "依單位與變異差異的意義決定", "依距離的各欄權重決定", "依相異度與各欄尺度決定"],
        ["對離群值", "會被拉走（變異最大化）", "強迫入群，會扭曲", "常自己掛高處，吃掉群額度"],
        ["常見用途", "視覺化、去雜訊、補值、當特徵", "市場區隔、量化子群", "探索階層結構、基因體學"]])}

  <h3>四種 linkage</h3>
{table(["Linkage", "群間相異度", "形狀", "反轉？", "建議"],
       [["Complete", "跨群距離的<strong>最大</strong>值", "平衡", "不會", "<strong>預設首選</strong>"],
        ["Average", "跨群距離的<strong>平均</strong>", "平衡", "不會", "<strong>預設首選</strong>"],
        ["Single", "跨群距離的<strong>最小</strong>值", "鏈狀拖尾", "不會", "少用，除非真的要找細長結構"],
        ["Centroid", "兩群<strong>形心</strong>的距離", "不定", "<strong>會</strong>", "基因體學常用，讀圖要小心"]])}

  <h3>公式速查</h3>
{table(["名稱", "式子", "備註"],
       [["第一主成分",
         "$\\max \\frac1n\\sum_i(\\sum_j \\phi_{j1}x_{ij})^2$ s.t. $\\sum_j\\phi_{j1}^2=1$", "式 12.3"],
        ["得分", "$z_{im} = \\sum_{j=1}^{p} \\phi_{jm} x_{ij}$", "式 12.2、12.4"],
        ["最佳低維近似", "$\\min_{A,B}\\sum_{j}\\sum_i (x_{ij}-\\sum_m a_{im}b_{jm})^2$",
         "式 12.6，解就是主成分"],
        ["第 m 個 PVE",
         "$\\mathrm{PVE}_m=\\dfrac{\\sum_i z_{im}^2}{\\sum_j\\sum_i x_{ij}^2}$",
         "式 12.10；所有主成分加總為 1"],
        ["前 M 個的累積 PVE",
         "$\\sum_{m=1}^{M}\\mathrm{PVE}_m=1-\\dfrac{\\mathrm{RSS}_M}{\\mathrm{TSS}}$",
         "式 12.11；M 維近似的 R²"],
        ["變異分解", "總變異 = 前 M 個 PC 的變異 + M 維近似的 MSE", "式 12.11"],
        ["矩陣補全", "$\\min_{A,B}\\sum_{(i,j)\\in\\mathcal O}(x_{ij}-\\sum_m a_{im}b_{jm})^2$",
         "式 12.12，只在觀測格上算"],
        ["K-means 目標",
         "$\\min\\sum_k \\frac{1}{|C_k|}\\sum_{i,i'\\in C_k}\\sum_j (x_{ij}-x_{i'j})^2$", "式 12.17"],
        ["關鍵恆等式",
         "$\\frac{1}{|C_k|}\\sum_{i,i'\\in C_k}\\sum_j (x_{ij}-x_{i'j})^2 = 2\\sum_{i\\in C_k}\\sum_j (x_{ij}-\\bar x_{kj})^2$",
         "式 12.18，演算法 12.2 的根據"]])}

  <h3>USArrests 的實測數字</h3>
{table(["主成分", "PC1", "PC2", "PC3", "PC4"],
       [["負荷量 Murder", "0.536", "−0.418", "−0.341", "−0.649"],
        ["負荷量 Assault", "0.583", "−0.188", "−0.268", "0.743"],
        ["負荷量 UrbanPop", "0.278", "0.873", "−0.378", "−0.134"],
        ["負荷量 Rape", "0.543", "0.167", "0.818", "−0.089"],
        ["得分的變異數", "2.5309", "1.0100", "0.3638", "0.1770"],
        ["PVE", "<strong>62.0%</strong>", "<strong>24.7%</strong>", "8.9%", "4.3%"],
        ["累積 PVE", "62.0%", "<strong>86.8%</strong>", "95.7%", "100%"]])}
  <p style="font-size:.82rem;color:var(--muted);">負荷量與 lab 儲存格 29 的
  <code>components_</code> 逐位相同、PVE 與儲存格 39 的
  <code>explained_variance_ratio_</code> 相同。四個變數的原始變異數是
  18.97 / 6945.17 / 209.52 / 87.73（儲存格 17），因此本例先標準化，讓各變數以相同尺度參與。</p>

{info("重點回顧", '''<strong>1. PCA 的兩種解釋是同一件事。</strong>
  「變異最大的方向」＝「離資料最近的低維平面」，式 12.11 就是它們的橋；
  前 M 個主成分的累積 PVE 因此也可以讀成 M 維近似的 R²。<br>
  <strong>2. 尺度會決定答案，符號不會。</strong>不標準化，PC1 就退化成變異數最大的那個變數；
  符號整組翻掉則什麼結論都不變（前提是得分與負荷量一起翻）。<br>
  <strong>3. 分群給出的群仍需檢查穩定性與實質意義。</strong>
  K-means 只保證局部極小（要設 <code>n_init</code>）、樹狀圖只能看高度不能看左右、
  結果對標準化與 linkage 都很敏感。換設定多跑幾次，看什麼結構每次都出現。''')}

{ver_note()}
"""

# ══════════════════════════════════════════════════════════════════════

# 最新講義主題補全；維持既有 section 與導覽。
BODIES['scaling'] += r"""
<h3>從共變異數到白化</h3>
<p>本站採每列一筆觀察的中心化矩陣 $X\in\mathbb R^{n\times p}$。若 $X=UDV^T$，則樣本共變異數 $S=X^TX/(n-1)=V\Lambda V^T$，其中 $\Lambda=D^2/(n-1)$。主成分方向是 $V$ 的欄，得分為 $XV=UD$；最大化 $v^TSv$ 且限制 $v^Tv=1$，便得到 $Sv=\lambda v$。講義也使用每欄一筆觀察的排列；對照公式時要連同矩陣一起轉置。</p>
<p>保留正特徵值方向後，白化得分 $Z=XV\Lambda^{-1/2}$ 的樣本共變異數為單位矩陣。ZCA 白化再乘上 $V^T$ 回到原特徵座標；保留全部正秩方向且滿秩時為 $XV\Lambda^{-1/2}V^T$。白化會把低變異方向放大，因此小特徵值可能放大雜訊；普通 PCR 不需要白化，也不能把白化當成保證改善預測的步驟。</p>
"""
BODIES['hclust'] += r"""
<h3>Ward 與階層假設</h3><p>Ward linkage 每次選擇使群內平方和增加最少的合併：$\Delta(A,B)=\frac{|A||B|}{|A|+|B|}\|\bar x_A-\bar x_B\|^2$。它需要適當的歐氏幾何，不能隨意把相關距離代入。樹狀圖隱含巢狀分群：較細的群必須包含於較粗的群；若最佳二群依性別、最佳三群依國籍，兩者未必能由同一棵樹取得。Centroid linkage 可能發生後次合併高度更低的 inversion，這時水平切線的解讀要特別小心。</p>
"""
BODIES['practical'] += r"""
<h3>密度分群：DBSCAN、OPTICS 與 HDBSCAN</h3><p>DBSCAN 以半徑 $\varepsilon$ 與最少點數 minPts 定義密度：含自身的鄰域至少有 minPts 筆就是核心點。從核心點沿核心鄰接關係擴張成群；非核心但落在核心鄰域內的是邊界點，其餘標為雜訊。邊界點不再向外擴張，否則稀疏的橋接點會把不同群錯接起來。它能找非球狀群，也不用先給群數，但同一密度門檻不適合差異很大的密度。</p><p>OPTICS 以可達距離的排序保留多種密度尺度。HDBSCAN 以核心距離修正點間距離，建立密度階層，再依群在不同尺度的穩定性選群；min_cluster_size 控制最小群大小，min_samples 也影響對雜訊的保守程度。這些方法能留下雜訊點，仍需檢查尺度、距離、參數與重抽樣的穩定性。</p>
<h3>Mean shift、混合模型與譜分群</h3><p>Mean shift 把候選中心移到鄰近點的加權平均，反覆向核密度的高處移動；收斂到相近模態的起點併為一群。頻寬決定平滑程度與可辨識的模態數，不必預先指定 K，卻仍需選頻寬。高斯混合模型以多個高斯成分的加權密度表示資料，EM 交替更新各點屬於各群的後驗機率（責任值）與參數，允許軟分群；一般高斯混合仍會為每個點計算各群的責任值，若要處理離群值需另外設計雜訊成分或穩健模型。變分貝氏混合在成分權重與參數上加入先驗，以近似後驗估計不確定性。</p><p>譜分群（spectral clustering）先建立相似度圖，利用圖 Laplacian 的特徵向量嵌入，再於嵌入座標分群。鄰接圖、核尺度與群數會改變答案；它與 DBSCAN 都能處理某些非球狀群，但一般並非同一演算法。</p>
<h3>混合型資料與分群後的用途</h3><p>名目類別不可任意編號後直接套歐氏距離。可只用連續特徵、對類別做適當編碼並控制權重、使用結合數值距離與類別不一致的成本的 k-prototypes，或先用混合資料因素分析得到連續座標。這些選擇代表不同的「相似」定義，需要連同結果報告。</p><p>分群標籤、到各群中心的距離及特徵聚合都能當作監督式模型的輸入；群標籤本身通常應視為類別。評估時分群也要只在訓練折擬合。少量標記時，可優先標註群中心附近的代表樣本，再在群內傳播標籤；這依賴群大致對應真實類別的假設，群跨越類別時會放大錯誤。</p>
"""
BODIES['manifold'] += r"""
<h3>t-SNE 的目標與調整參數</h3><p>高維條件鄰居機率可寫成 $p_{j\mid i}\propto\exp(-\|x_i-x_j\|^2/(2\sigma_i^2))$，其中排除 $i=j$ 並逐列正規化。以 $\mathrm{Perp}(P_i)=2^{H(P_i)}$、$H(P_i)=-\sum_jp_{j\mid i}\log_2p_{j\mid i}$ 指定有效鄰居數，再搜尋各點的 $\sigma_i$。對稱化 $p_{ij}=(p_{j\mid i}+p_{i\mid j})/(2n)$，低維則用 $q_{ij}\propto(1+\|z_i-z_j\|^2)^{-1}$，最小化 $\sum_{i\ne j}p_{ij}\log(p_{ij}/q_{ij})$。梯度同時含吸引與排斥作用，不能說只懲罰鄰居被拉遠。</p><p>Early exaggeration 在初期增強吸引作用，learning rate 決定更新幅度，迭代次數決定最佳化進度；Barnes–Hut 的 angle 取捨近似精度與速度。Perplexity、初始值及亂數種子改變圖形時，應比較局部鄰居是否穩定，不能挑一張最漂亮的圖作結論。PCA 保留全域線性變異；Isomap 以鄰接圖最短路近似流形距離，LLE 保留局部重建權重，UMAP 以鄰接關係建構嵌入並可轉換新點。</p>
<h3>講義延伸方向</h3><p>張量分解將樣本、空間、時間等多個軸一起表示，例如 CP 用秩一張量之和，Tucker 用各軸因子與核心張量；相比先攤平成矩陣，可保留軸的結構。自監督學習從資料本身設計預測任務，例如遮住部分輸入再重建，或讓同一資料的經過不同資料擴增的版本接近；訓練目標雖由資料產生，取得的表徵仍須在目標任務驗證。</p>
"""

# 完整講義覆蓋：結果與算例留在正文，推導預設收合。

BODIES['pca'] += r"""
<h3>主成分的完整條件與可重算例子</h3><p>以下 $X\in\mathbb R^{n\times p}$ 的每欄已置中，$n>1$，$S=X^TX/(n-1)$。第 $m$ 個方向需解 $\max_v v^TSv$，限制 $v^Tv=1$ 且與前面方向正交。依特徵值由大到小排列 $Sv_m=\lambda_mv_m$，得分 $z_m=Xv_m$ 的變異是 $\lambda_m$，不同得分不相關。</p><p>有非零變異的主成分數為 $r=\operatorname{rank}(X)\le\min(n-1,p)$。相異特徵值的方向僅差正負號；重複特徵值的特徵空間內，可以旋轉成不同的正交基底。若在第 $M$ 與第 $M+1$ 個特徵值之間有間隔，前 $M$ 維子空間唯一；若截斷點落在重根中，最佳子空間也可能不唯一。</p><p>例：$X=\begin{pmatrix}-1&-1\\0&0\\1&1\end{pmatrix}$，則 $S=\begin{pmatrix}1&1\\1&1\end{pmatrix}$。特徵值為 2、0，第一方向 $(1,1)^T/\sqrt2$，得分 $(-\sqrt2,0,\sqrt2)^T$；其樣本變異為 2。第二方向 $(1,-1)^T/\sqrt2$ 的得分全為 0，資料實際只佔一維。</p><p>來源：<a href="https://rich-d-wilkinson.github.io/MATH3030/4.2-pca-a-formal-description-with-proofs.html" target="_blank" rel="noopener">PCA 的形式化定義與證明</a>。</p>
"""+proof('w07proof-pca','最大變異、特徵向量、正交與秩上限',r"""<p>限制單位長度的 Lagrangian 是 $\mathcal L(v,\lambda)=v^TSv-\lambda(v^Tv-1)$。微分為 $2Sv-2\lambda v=0$，所以駐點滿足特徵方程。駐點不全是最大值；令 $S=V\Lambda V^T$、$v=Va$、$\sum_ja_j^2=1$，則 $v^TSv=\sum_j\lambda_ja_j^2\le\lambda_1$，取第一特徵向量達到上界。限制與前 $m-1$ 個方向正交後，同理得到第 $m$ 個特徵值。</p><p>得分共變異數為 $z_j^Tz_k/(n-1)=v_j^TSv_k=\lambda_kv_j^Tv_k$，在 $j\ne k$ 時為 0。反過來，和正特徵值方向的得分不相關才迫使方向正交；零變異得分不能用相關係數反推方向。置中使 $\mathbf1^TX=0$，所以列空間至多 $n-1$ 維，亦至多 $p$ 維，證得秩上限。</p>""")
BODIES['lowrank'] += r"""
<h3>最佳低秩近似的解與不唯一性</h3><p>若 $X=UDV^T$，奇異值 $d_1\ge\cdots\ge d_r>0$，最佳 rank 不超過 $M$ 的近似可取 $X_M=U_MD_MV_M^T=XV_MV_M^T$，平方誤差為 $\sum_{j>M}d_j^2$。這個近似的一種因子表示是得分 $A=U_MD_M$ 與負荷量 $B=V_M$；但任意可逆矩陣 $R$ 給出的 $AR$、$BR^{-T}$ 也有相同乘積，不能說不加限制的因子最佳化只會產生那一組 PCA 因子。</p><p>若奇異值為 $(3,1)$，rank-1 近似的平方誤差為 1，累積 PVE 為 $9/(9+1)=0.9$。若矩陣全為 0，總平方和為 0，PVE 是 $0/0$，不應硬報成 0 或 1。大型資料可用 randomized SVD：取隨機測試矩陣 $\Omega$，對 $X\Omega$ 正交化得 $Q$，再分解較小的 $Q^TX$，最後把左因子乘回 $Q$；這是近似法，需記錄種子、過取樣與誤差。</p>
"""+proof('w07proof-lowrank','投影誤差、截斷 SVD 與 PVE',r"""<p>對任意正交的 $V_M$，分解 $X=XV_MV_M^T+X(I-V_MV_M^T)$，兩部分 Frobenius 內積為 0。因此 $\|X-XV_MV_M^T\|_F^2=\|X\|_F^2-\|XV_M\|_F^2$；最大化投影變異即最小化重建誤差。任意 rank-$M$ 矩陣 $Y$ 的行空間位於某個至多 $M$ 維空間 $W$，對固定 $W$ 最小誤差的矩陣是 $X$ 到 $W$ 的正交投影。再在所有 $W$ 中最大化保留的平方長度，特徵值排序給出前 $M$ 個右奇異向量，誤差便是其餘奇異值平方和。最後除以 $\|X\|_F^2=\sum_jd_j^2$，得到累積 PVE 與 $1-\operatorname{RSS}_M/\operatorname{TSS}$ 的等價式。</p>""")
BODIES['scaling'] += r"""
<h3>白化算例與零特徵值</h3><p>只取 $r$ 個正特徵值方向，$Z=XV_r\Lambda_r^{-1/2}$ 滿足 $Z^TZ/(n-1)=I_r$。例如主成分共變異數是 $\operatorname{diag}(4,1)$，將第一得分除以 2、第二不變，就得到單位共變異數。ZCA 乘回 $V_r^T$ 後回到原座標；若 $r<p$，其共變異數是投影矩陣 $V_rV_r^T$，不是 $I_p$。零特徵值不能取倒平方根，小特徵值則可截斷或正則化，並明說這不再是所有方向的精確白化。</p>
"""+proof('w07proof-whitening','白化的共變異數',r"""<p>$\operatorname{Cov}(Z)=\Lambda_r^{-1/2}V_r^T\{X^TX/(n-1)\}V_r\Lambda_r^{-1/2}=I_r$。ZCA 結果 $ZV_r^T$ 的共變異數為 $V_rI_rV_r^T$；只有完整滿秩且 $V_r$ 為方形正交矩陣時才是 $I_p$。這區分了去相關、等變異與原座標表示。</p>""")
BODIES['completion'] += r"""
<h3>矩陣補全要驗證什麼</h3><p>把實際觀測集合分成擬合集合與保留格子，僅用擬合格子的資料做中心化、初始化和迭代，以保留格子 MSE 選 rank。若先用全部資料算完整 PCA 再遮值，就已用到要預測的資訊。每列每欄都需要足夠的觀測；整列缺失或觀測圖不連通時，低秩假設本身不足以識別答案。</p><p>rank-1 小例：$X=\begin{pmatrix}1&2\\3&?\end{pmatrix}$，若確定行列乘積模型成立，第二列為第一列的 3 倍，缺值為 6；若只知道對角線 $(1,6)$，則非對角的乘積雖須為 6，個別值仍有無限多解。推薦系統的使用者×物品評分矩陣也採這個思路，但通常還需使用者／物品偏差與正則化，並注意「沒有評分」未必是隨機缺失。</p>
"""+proof('w07proof-completion','固定觀測格的交替補值為何使目標不增',r"""<p>令 $L^{(t)}$ 為目前 rank-$M$ 估計，構造 $Y^{(t)}$：觀測格用真值 $X$，缺失格用 $L^{(t)}$。截斷 SVD 給出 $L^{(t+1)}=\arg\min_{\operatorname{rank}(L)\le M}\|Y^{(t)}-L\|_F^2$。舊估計的缺失格損失為 0，因此 $\|Y^{(t)}-L^{(t)}\|_F^2=\sum_{(i,j)\in\mathcal O}(X_{ij}-L^{(t)}_{ij})^2$。新估計的觀測格損失不超過其全矩陣損失，後者又不超過舊估計損失，證得觀測格目標不增。這不保證找出全域解，也不保證缺失格預測正確。</p>""")
BODIES['kmeans'] += r"""
<h3>一輪 K-means 與停止條件</h3><p>對一維資料 $(0,1,4,5)$，初始中心為 0 與 4。最近中心指派為 $(0,1)$ 和 $(4,5)$，以舊中心計算的平方和為 2；更新平均為 0.5、4.5 後平方和降成 1，再指派已不改變。這個算例刻意沒有同距點或空群。</p><p>完整演算法須維持每群非空，並固定同距時的處理規則，例如優先保留原指派。空群可重新初始化，這是額外步驟，需重新核對目標。沒有 ties 的非停止步驟嚴格改善目標，而指派組合有限，所以會停止；單純說「目標不增」尚不足以排除等值循環。停止的分割是交替更新的固定點，並非保證全域最小。</p><p>初始化也可用 K-means++：第一中心隨機選，其後依各點到已選中心的最近平方距離成比例抽下一中心，再跑同樣更新。它改善起點選擇，但仍需多次初始化與驗證群數。</p>
"""+proof('w07proof-kmeans','群內兩兩距離、群心與單調性',r"""<p>對非空群 $C$，設 $m=|C|$。展開兩兩平方距離，$\sum_{i,j\in C}\|x_i-x_j\|^2=2m\sum_i\|x_i\|^2-2\|\sum_ix_i\|^2=2m\sum_i\|x_i-\bar x_C\|^2$。除以 $m$ 即得正文恆等式。固定指派時，$\sum_{i\in C}\|x_i-c\|^2=\sum_i\|x_i-\bar x_C\|^2+m\|c-\bar x_C\|^2$，所以取平均最優。固定中心時，把每點指派給最近中心逐項最小化距離；兩步都不增。此結論假設更新中群仍非空，並以一致方式處理同距情況。</p>""")
BODIES['hclust'] += r"""
<h3>合併距離的一次手算</h3><p>一維兩群 $A=(0,2)$、$B=(5,7)$，跨群距離為 $(5,7,3,5)$。Single、complete、average 分別為 3、7、5；centroid 距離也是 $|1-6|=5$，但一般不等於 average。Ward 的平方和增加為 $\Delta=2\cdot2/(2+2)\cdot(1-6)^2=25$。某些套件的 Ward 樹狀圖高度是 $\sqrt{2\Delta}$，所以讀圖前要核對高度定義，不能把 25 與距離 5 當作同一單位。</p><p>凝聚式從單點群開始反覆合併；分裂式（divisive）從全體一群反覆拆分。Feature agglomeration 則把特徵當待分群的對象，再用平均等 pooling 函數合併相似欄位。無論合併觀察或特徵，距離 ties 都可能讓不同合法的樹產生；葉子左右換位只改圖的畫法，改合併對象則會改樹本身。</p>
"""+proof('w07proof-ward','Ward 的平方和增加量',r"""<p>令 $a=|A|,b=|B|$，合併中心 $\mu=(a\mu_A+b\mu_B)/(a+b)$。對各群使用平方和分解，合併後減去原群內平方和得到 $a\|\mu_A-\mu\|^2+b\|\mu_B-\mu\|^2$。代入 $\mu_A-\mu=b(\mu_A-\mu_B)/(a+b)$ 與 $\mu_B-\mu=-a(\mu_A-\mu_B)/(a+b)$，整理即得 $ab\|\mu_A-\mu_B\|^2/(a+b)$。這使用歐氏平方距離，不能任意把其他 dissimilarity 填入同一推導。</p>""")
BODIES['practical'] += r"""
<h3>從密度鄰域到 HDBSCAN 的階層</h3><p>DBSCAN 的直接密度可達要求出發點是核心點，且終點在其 $\varepsilon$ 鄰域。密度可達是一條由核心點向外延伸的鏈；邊界點可以在鏈的末端，不能繼續把群向外擴張。例如資料 $(0,0.1,0.2,1)$，$\varepsilon=0.11$、minPts＝3（含自身），只有 0.1 是核心，0 與 0.2 是邊界，1 是雜訊。若邊界點同時鄰近不同群，指派可依遍歷次序改變，不能保證所有標籤都對順序不變。</p><p>HDBSCAN 先計算每點到指定近鄰數的核心距離 $c_k(x)$，再用相互可達距離</p>
$$d_{\rm mr}(x_i,x_j)=\max\{c_k(x_i),c_k(x_j),d(x_i,x_j)\}.$$
<p>它提高稀疏地區的連結距離，再由最小生成樹建立 single-linkage 階層。以密度尺度 $\lambda=1/d_{\rm mr}$ 觀察群分裂，使用 <code>min_cluster_size</code> 壓縮太小分支，最後依群持續存在的穩定性選擇非重疊群，留下不屬於所選群的雜訊。<code>min_samples</code> 仍影響核心距離。例：兩點距離 0.2，但核心距離分別為 0.1、0.5，則 mutual reachability 為 0.5；低密度端限制了兩者的連結強度。</p><p>OPTICS 保留一個探索次序及各點的 reachability，而非固定單一 $\varepsilon$ 的分割；從可達距離圖的谷地或指定門檻值抽取群。不同套件計算近鄰數是否含自身可能不同，重現時需核對。來源：<a href="https://scikit-learn.org/stable/modules/clustering.html" target="_blank" rel="noopener">scikit-learn 密度分群文件</a>。</p>
<h3>Mean shift 的更新式</h3><p>使用平滑核密度時，令 $g(u)$ 是核輪廓導數所對應的非負權重，頻寬為 $h>0$。候選中心每輪更新</p>
$$x^{(t+1)}=\frac{\sum_i g(\|x^{(t)}-x_i\|^2/h^2)x_i}{\sum_i g(\|x^{(t)}-x_i\|^2/h^2)}.$$
<p>分母需大於 0，空鄰域須停止或重設。對平坦鄰域的示意例，資料 $(0,1,2,8)$、目前中心 1、半徑 2，只納入前三點，下一中心仍是 1；從中心 8 開始則留在另一模態。不同初值收斂到相近模態後合併標籤；頻寬決定模態是否被平滑成同一群。停止看中心位移或密度變化，不是要求每輪鄰域點數必須增加。</p>
<h3>高斯混合模型與 EM 的完整更新</h3><p>用 $K$ 個成分表示密度 $p(x)=\sum_{k=1}^K\pi_k\mathcal N(x;\mu_k,\Sigma_k)$，其中 $\pi_k\ge0,\sum_k\pi_k=1$、$\Sigma_k$ 正定。E 步算各點的責任值，M 步用它作權重更新：</p>
$$r_{ik}=\frac{\pi_k\mathcal N(x_i;\mu_k,\Sigma_k)}{\sum_{\ell=1}^K\pi_\ell\mathcal N(x_i;\mu_\ell,\Sigma_\ell)},\quad N_k=\sum_ir_{ik},\quad\pi_k^{\rm new}=N_k/n,$$
$$\mu_k^{\rm new}=\frac{\sum_ir_{ik}x_i}{N_k},\qquad\Sigma_k^{\rm new}=\frac{\sum_ir_{ik}(x_i-\mu_k^{\rm new})(x_i-\mu_k^{\rm new})^T}{N_k}.$$
<p>交替計算直到對數概似增量很小，需 $N_k>0$；空成分可重設或移除。無限制 Gaussian mixture 的概似可因成分縮到單點而無上界，實作需正則化共變異數或先驗，並比較不同初值。soft assignment 對每點都給責任值，不會自動把離群點拒絕為雜訊。</p><p>例：一維兩個等權、單位變異的成分中心為 0 與 2。在 $x=0$，第一責任值為 $1/(1+e^{-2})\approx0.8808$；在 $x=2$ 則反過來。只用這兩筆做一次 M 步，兩個新中心約為 0.2384、1.7616。這和 K-means 的硬指派中心 0、2 不同。等權球狀混合在共同變異趨近 0 的極限下，責任值才集中到最近中心。</p><p>來源：<a href="https://cs229.stanford.edu/notes2021fall/cs229-notes7b.pdf" target="_blank" rel="noopener">Stanford CS229：Gaussian mixture 與 EM</a>。</p>
"""+proof('w07proof-gmm','EM 的更新與概似不下降',r"""<p>引入隱藏成分標籤 $z_i$。固定目前參數計算 $r_{ik}=P(z_i=k\mid x_i)$ 後，條件期望完整對數概似為 $Q=\sum_{i,k}r_{ik}\{\log\pi_k-\frac12\log|\Sigma_k|-\frac12(x_i-\mu_k)^T\Sigma_k^{-1}(x_i-\mu_k)\}+C$。用 Lagrange multiplier 處理 $\sum_k\pi_k=1$ 得 $\pi_k=N_k/n$；對 $\mu_k$ 微分得到加權平均，再對精度矩陣微分得到加權共變異數。</p><p>對任何分布 $q(z)$，Jensen 不等式給 $\log p(x\mid\theta)\ge E_q[\log p(x,z\mid\theta)]+H(q)$。E 步令 $q$ 等於目前後驗，使下界與目前概似相接；M 步提高此下界，因此不降低觀測概似。這保證單調性，不能保證全域最優、參數唯一或避免奇異解。若改用正則化或先驗，應追蹤相應目標。</p>""")
BODIES['practical'] += r"""
<h3>變分貝氏混合</h3><p>給混合權重 Dirichlet 先驗，並對 Gaussian 均值／精度給共軛先驗，再用可分解近似 $q(Z)q(\pi,\mu,\Lambda)$ 逼近後驗。責任值使用 $r_{ik}\propto\exp\{E_q\log\pi_k+E_q\log\mathcal N(x_i;\mu_k,\Lambda_k^{-1})\}$，歸一化後累加有效樣本數與充分統計更新參數分布，循環直到 ELBO 穩定。這裡更新的是分布而非單一參數值。</p><p>小有效樣本數的成分可被先驗收縮，但結果受成分上限與先驗濃度影響，不等於自動發現唯一正確群數。來源：<a href="https://scikit-learn.org/stable/modules/mixture.html#variational-bayesian-gaussian-mixture" target="_blank" rel="noopener">變分 Gaussian mixture 文件</a>。</p>
<h3>譜分群：從圖走到可分群的座標</h3><p>先用 k 近鄰或 Gaussian 相似度建立非負、對稱的 $W$，令 $D_{ii}=\sum_jW_{ij}$。未正規化 Laplacian 為 $L=D-W$；對沒有孤立點的圖，常用 $L_{\rm sym}=I-D^{-1/2}WD^{-1/2}$。取最小的 $K$ 個特徵值所對應的向量成矩陣 $U$，對 $L_{\rm sym}$ 的常用流程，再把非零列正規化到單位長度，最後以這些列向量跑 K-means。必須先檢查連通分量：若分量數多於 K，任取 K 個零特徵向量可能讓部分列全為 0，不能直接除以列長度；應先分開處理各連通分量，或重新指定群數與圖的建構，並說明合併不相連分量的額外依據。</p><p>如果圖恰有兩個互不連通的群，$L$ 的零特徵空間由兩群的指示向量張成，同群在嵌入中取得相同座標。若相似度圖設錯，把兩群連成很強的橋，結果便會改變。孤立點的 $D_{ii}=0$ 須先分開處理；不同 Laplacian 與正規化流程不可混用。來源：<a href="https://jlmelville.github.io/smallvis/spectral.html" target="_blank" rel="noopener">smallvis：譜方法</a>。</p>
"""+proof('w07proof-laplacian','Laplacian 為何找平滑的群指示方向',r"""<p>對稱 $W$ 給 $v^TLv=\sum_iD_{ii}v_i^2-\sum_{i,j}W_{ij}v_iv_j=\frac12\sum_{i,j}W_{ij}(v_i-v_j)^2\ge0$。相似度大的點若座標差很大就受懲罰，故小特徵值方向在強連結內變化小。連通分量內為常數、不同分量可不同的向量使此二次型為 0，解釋零特徵空間與連通分量的關係。</p>""")
BODIES['practical'] += r"""
<h3>混合型資料的距離與可驗證的群</h3><p>k-prototypes 把連續與類別成本相加：</p>
$$\sum_i\left[\sum_{j\in\mathcal N}(x_{ij}-\mu_{c_i,j})^2+\gamma\sum_{j\in\mathcal C}I(x_{ij}\ne m_{c_i,j})\right].$$
<p>固定分群後，連續中心更新為平均，類別中心更新為眾數；固定中心後，每點指派到混合成本最小的群。$\gamma$ 控制類別不一致與數值距離的相對重要性，數值欄先採適當尺度。例：數值差為 2 且一個類別不同，$\gamma=3$ 的成本為 $2^2+3=7$；若把數值單位放大十倍卻不調尺度，結果就會由數值欄主導。</p><p>FAMD 把連續欄標準化、類別欄展開成指示碼並按類別頻率加權，再求共同低維表示；如此避免直接把「紅、藍、綠」編成等距的 0、1、2。群結果須附距離、尺度與參數，並比較重抽樣穩定性。來源：<a href="https://github.com/nicodv/kmodes" target="_blank" rel="noopener">k-modes／k-prototypes 作者實作</a>、<a href="https://maxhalford.github.io/prince/famd/" target="_blank" rel="noopener">Prince FAMD 文件</a>。</p><p>輪廓係數以 $a_i$ 表示本群平均距離、$b_i$ 表示最近其他群的平均距離，$s_i=(b_i-a_i)/\max(a_i,b_i)$。例如 $a_i=1,b_i=3$，$s_i=2/3$。單點群與全零距離需要約定；高分也只表示這種距離下群分得開，不能證明有真實亞型。另一條路是把資料重抽後重做整套前處理與分群，對共同樣本比較 co-assignment；若要群的顯著性，還須指定可反駁的虛無模型，不能把任何分群都當作發現。</p>
"""
BODIES['manifold'] += r"""
<h3>SNE、crowding 與 t-SNE 的完整機率</h3><p>SNE 讓每個點有一個「誰是我的鄰居」分布。高維使用個別尺度 $\sigma_i>0$，低維原始 SNE 使用 Gaussian 核：</p>
$$p_{j\mid i}=\frac{e^{-\|x_i-x_j\|^2/(2\sigma_i^2)}}{\sum_{k\ne i}e^{-\|x_i-x_k\|^2/(2\sigma_i^2)}},\qquad q^{\rm SNE}_{j\mid i}=\frac{e^{-\|z_i-z_j\|^2}}{\sum_{k\ne i}e^{-\|z_i-z_k\|^2}},\quad p_{i\mid i}=q^{\rm SNE}_{i\mid i}=0.$$
<p>原始目標是 $\sum_i\operatorname{KL}(P_i\|Q_i)=\sum_i\sum_{j\ne i}p_{j\mid i}\log(p_{j\mid i}/q^{\rm SNE}_{j\mid i})$。每個完整 KL 都非負，但單一 summand 可以是負值；不能以單項例子當作完整散度。</p><p>在高維空間中，許多點可以同時位於中心的中等距離處；降到平面後可用的空間較少，Gaussian 核容易把這些點擠在一起。t-SNE 以較重尾的 Student-$t$ 核提供更大的低維間隔，並對高維鄰居機率對稱化：</p>
$$p_{ij}=\frac{p_{j\mid i}+p_{i\mid j}}{2n},\qquad w_{ij}=(1+\|z_i-z_j\|^2)^{-1},\quad Z=\sum_{k\ne\ell}w_{k\ell},\quad q_{ij}=w_{ij}/Z.$$
<p>對角線機率定為 0，對所有有序非對角配對加總有 $\sum_{i\ne j}p_{ij}=\sum_{i\ne j}q_{ij}=1$。這裡的 $Z$ 是<strong>全域</strong>正規化，不是每個點各除一個列和。最小化 $C=\sum_{i\ne j}p_{ij}\log(p_{ij}/q_{ij})$，其梯度為</p>
$$\frac{\partial C}{\partial z_i}=4\sum_{j\ne i}(p_{ij}-q_{ij})\frac{z_i-z_j}{1+\|z_i-z_j\|^2}.$$
<p>例如三個低維點 $(0,1,3)$，三個無序配對的核值為 $1/2,1/10,1/5$，因此 $Z=2(1/2+1/10+1/5)=1.6$；有序機率 $q_{12}=0.3125,q_{13}=0.0625,q_{23}=0.125$，把反向三項也算入才等於 1。</p>
<h3>perplexity 與逐輪最佳化</h3><ol><li>選定 perplexity $k$，對每個點以二分搜尋調整 $\sigma_i$，使 $H(P_i)=-\sum_jp_{j\mid i}\log_2p_{j\mid i}\approx\log_2k$。它是有效鄰居數，並非硬性只保留 $k$ 個點。</li><li>建立固定 $P$，以小尺度隨機值或 PCA 初始化 $z$，記錄種子。不同初始化可能進入不同局部解。</li><li>每輪重算 $w,Z,Q$ 與上式梯度，以 $z_i^{(t+1)}=z_i^{(t)}-\eta\nabla_iC$ 更新；常見實作另加 momentum。</li><li>early exaggeration 階段把吸引項的 $p_{ij}$ 乘一個大於 1 的係數，再恢復原本目標。檢查進度、最後梯度和多次結果，不能只挑最分開的一張圖。</li></ol><p>若兩個鄰居各有機率 $1/2$，熵為 1 bit，perplexity 為 2；相同兩個鄰居的機率若為 $(0.9,0.1)$，perplexity 約為 1.384。鄰居距離完全相等時，不是任意 perplexity 都能靠改 $\sigma_i$ 達成。</p><p>精確的全配對計算需要平方級的配對數；Barnes–Hut 用空間樹近似遠處排斥，FIt-SNE 則用插值與 FFT 加速，改的是數值近似而非可任意改寫的目標。<code>angle</code> 控制 Barnes–Hut 的精度／速度取捨。KL 的跨次比較需固定資料、$P$、perplexity 與目標階段；early exaggeration 階段報值不能直接當成同一未誇張 KL 的可比數字。</p><p>來源：<a href="https://opentsne.readthedocs.io/en/latest/tsne_algorithm.html" target="_blank" rel="noopener">openTSNE：t-SNE 如何運作</a>與講義連結的原始演算法文獻。</p>
"""+proof('w07proof-tsne','t-SNE 梯度與吸引／排斥項',r"""<p>固定 $P$，利用 $q_{ij}=w_{ij}/Z$ 與 $\sum_{i\ne j}p_{ij}=1$，目標可寫成 $C=\mathrm{const}-\sum_{i\ne j}p_{ij}\log w_{ij}+\log Z$。因 $\nabla_{z_i}\log w_{ij}=-2w_{ij}(z_i-z_j)$，有序配對的 $(i,j)$ 和 $(j,i)$ 各貢獻一次，第一項導數為 $4\sum_jp_{ij}w_{ij}(z_i-z_j)$。同理 $\nabla_{z_i}Z=-4\sum_jw_{ij}^2(z_i-z_j)$，除以 $Z$ 得 $-4\sum_jq_{ij}w_{ij}(z_i-z_j)$，合併即得正文式子。梯度下降取負號：$p_{ij}>q_{ij}$ 的項拉近點，反之推開。</p><p>原始非對稱 SNE 同時有「$i$ 的鄰居分布」與「別人把 $i$ 當鄰居」兩類項，其梯度為 $2\sum_{j\ne i}(z_i-z_j)\{p_{j\mid i}-q_{j\mid i}+p_{i\mid j}-q_{i\mid j}\}$；不能只留下其中一個方向。</p>""")
BODIES['manifold'] += r"""
<h3>其他流形方法各自保留什麼</h3><p>Isomap 先建近鄰圖，以最短路估計測地距離，再對距離矩陣做 classical MDS；圖斷裂或跨流形捷徑會改變結果。LLE 先用鄰居重建每個高維點，權重滿足列和 1，再找低維座標最小化 $\sum_i\|z_i-\sum_jw_{ij}z_j\|^2$，並用置中與尺度限制排除全零解。UMAP 先構造局部尺度的模糊鄰接關係，再最佳化低維交叉熵；近鄰數與 <code>min_dist</code> 改變保留結構的尺度。它們都需適當前處理，鄰居圖本身不是現實資料流形存在的證明。</p><p>PHATE 以擴散機率及其轉換建構距離，常用於連續軌跡的探索；其連續形狀仍須以原始特徵或獨立資料檢驗。若把降維放進監督式 pipeline，應在每個訓練折擬合轉換；標籤只用於最後評估或上色時，要與有監督的 UMAP 分清楚。</p>
<h3>張量與自監督延伸的最小數學框架</h3><p>三階張量的 CP 分解寫為 $\mathcal X_{ijk}\approx\sum_{r=1}^Ra_{ir}b_{jr}c_{kr}$；Tucker 分解寫為 $\mathcal X_{ijk}\approx\sum_{a,b,c}\mathcal G_{abc}U_{ia}V_{jb}W_{kc}$。前者把 rank-one 張量相加，後者另外保留核心中的多軸交互作用；尺度／排列等不唯一性仍存在。自監督則把輸入的一部分當作預測目標，例如遮罩文字的 $-\sum_{i\in\mathcal M}\log p(x_i\mid x_{\notin\mathcal M})$。這些是講義列出的後續方向，完整的深度模型訓練另查相應教材，不能由低維圖直接推論表示的品質。</p>
"""


BODIES['practical'] += r"""<h3>比較圖中的其他分群方法</h3><p>MiniBatch K-means 每次只讀小批次，依指派更新中心的累計平均；可降低成本，但小批次更新不保證每輪完整資料的目標都下降。BIRCH 以 clustering feature $(N,\sum x_i,\sum\|x_i\|^2)$ 建立可合併的小群摘要，再對摘要進一步分群，適合可壓縮的大型歐氏資料。Affinity propagation 在點間傳遞「適合作代表點」的 responsibility 與 availability，挑 exemplar；preference 改變代表點／群的數目，damping 用來減少震盪。它們在講義比較圖中的表現是特定模擬資料的結果，沒有任何一欄普遍最好。</p><h3>模糊分群與距離學習</h3><p>Fuzzy c-means 以隸屬度 $u_{ik}\ge0,\sum_ku_{ik}=1$ 取代硬標籤，最小化 $\sum_{i,k}u_{ik}^m\|x_i-c_k\|^2$，其中 $m>1$。固定隸屬度時，中心為 $c_k=\sum_i u_{ik}^mx_i/\sum_i u_{ik}^m$；固定中心且距離皆非零時，$u_{ik}=\left[\sum_\ell(\|x_i-c_k\|/\|x_i-c_\ell\|)^{2/(m-1)}\right]^{-1}$。零距離需把隸屬集中到重合中心並約定 ties。它的隸屬度不是由 Gaussian density 算出的後驗責任值。</p><p>若領域提供相似／不相似配對，metric learning 可估計 $d_A(x,y)^2=(x-y)^TA(x-y)$，$A\succeq0$；寫 $A=L^TL$ 就是先做 $Lx$ 轉換再算歐氏距離。若 $A$ 不滿秩，可能把不同點投到同一位置，得到的是偽距離。配對標籤加入了監督資訊，評估時也須限制在訓練折，不能把結果稱為完全未使用標籤。</p>"""
BODIES['pve'] += r"""<h3>用什麼目的選 PCA 的維度</h3><p>描述資料可用累積 PVE 和 scree plot 提供讀圖依據；低變異方向仍可能含預測訊號，所以不能只靠 PVE 替監督式任務選維度。若目的是預測新觀測中的缺失欄位，可遮住格子做交叉驗證；若只是把完整新資料投影再重建，加入更多方向通常仍會降低重建誤差，這個目標不會自動懲罰過大的 rank。</p><p>高維 PCA 的資訊準則還需一個對訊號特徵值與噪聲的模型。講義連結的廣義資訊準則研究在高維條件下調整 rank 選擇懲罰；不能把普通回歸的 AIC 自由度原封不動套入。這是額外的建模選擇，沒有「PVE 過某固定百分比就一定正確」的規則。</p>"""
BODIES['manifold'] += r"""<h3>能否映射新資料，以及理論保證的範圍</h3><p>Parametric t-SNE 用可訓練函數 $z=f_\theta(x)$ 表示座標，以鄰居機率目標調整 $\theta$；訓練後可直接對新 $x$ 評估。這和把一批座標自由最佳化的標準 t-SNE 是不同模型。固定既有嵌入後插入新點，也是另一種近似做法；不能把某個估計器沒有 <code>transform()</code> 推成所有 t-SNE 方法都不能映射新點。</p><p>講義列出的 t-SNE 理論研究，對資料分離、鄰居機率、初始化或 early exaggeration 使用明確假設，再證明特定群可被分開；它們不是對任意資料的全域距離保真或正確分群保證。實務上應回到高維鄰居、參數擾動和獨立資料檢查結構。來源：<a href="https://lvdmaaten.github.io/publications/papers/AISTATS_2009.pdf" target="_blank" rel="noopener">Parametric t-SNE</a>、<a href="https://proceedings.mlr.press/v75/arora18a/arora18a.pdf" target="_blank" rel="noopener">t-SNE 的理論分析</a>。</p>"""

BODIES['prologue'] += r"""<h3>降維、分群以外的兩個目標</h3><p>密度估計以 $\hat p(x)$ 描述哪些觀測較常出現，例如本章的 Gaussian mixture；異常偵測可用 $-\log\hat p(x)$、到群中心的距離或低秩重建誤差作分數，再按實際容許的誤報率選門檻值。低密度不必然代表錯誤資料，高維的密度與典型區域也不能混為一談。標註成本高的資料可以先用這些方法探索，但最後仍需以領域資訊或獨立資料驗證用途。</p>"""


BODIES['hclust'] += r"""<h3>分裂式與最小生成樹的具體步驟</h3><p>一種分裂式方法先選目前直徑最大的群，找出對群內其他點平均相異度最大的點作為新群的種子；再把「到舊群平均距離減去到新群平均距離」最大的正值點移到新群，重複到沒有正值候選。持續拆分直到指定群數或單點群，空集合與 ties 需約定。另一種方法先建立最小生成樹（MST），按邊長由大到小移除邊來形成群；用同一距離與一致 ties 處理時，門檻值下的連通分量對應 single-linkage 的切割。它也會受細長鏈與離群邊影響。</p>"""
BODIES['practical'] += r"""<h3>混合資料的其他比較基準</h3><p>Gower 相異度先把各連續欄的差除以該欄範圍，把名目類別差記為 0 或 1，再對可比較欄位取加權平均；零範圍欄、缺值及不對稱二元欄須另定規則。PAM（Partitioning Around Medoids）選實際觀測作代表點，以交換代表點降低到最近代表點的相異度總和，適合已定義相異度矩陣的資料。模型式混合資料分群則可用連續密度與類別機率的混合，例如 $p(x)=\sum_k\pi_k f_k(x_{\mathcal N})\prod_{j\in\mathcal C}P_k(x_j)$，其中條件獨立與密度假設需要檢查。</p><p>Calinski–Harabasz 指標為 $\operatorname{CH}(K)=\{B/(K-1)\}/\{W/(n-K)\}$，其中 $W$ 是群內平方和、$B$ 是各群中心相對整體平均的加權平方和；須 $1<K<n$ 且 $W>0$。例如 $n=10,K=2,B=16,W=8$，CH＝16。較大值表示這種歐氏幾何下群間分離相對群內更強；它不是經過搜尋群數後仍有效的顯著性檢定。</p><p>講義連結的混合資料 benchmark 比較模型式與距離式方法，顯示表現會受連續／類別比例、無關特徵與群數改變。不能把某個模擬中的排序當成普遍排名；選方法仍應以自己的相似性定義與獨立驗證為準。來源：<a href="https://www.nature.com/articles/s41598-021-83340-8" target="_blank" rel="noopener">混合資料分群的模擬比較</a>。</p>"""

PAGEJS = r"""
/* ===== unsupervised_learning 本頁元件（id 與全域一律 w07 前綴）=====
   站內序號 07；ISLP 章號是 12（烘焙資料與 lab 引用都用 12）。 */

const w07CL = [HC.tok.a, HC.tok.b, HC.tok.c, HC.tok.held];   /* 群的顏色 */
const w07DEG = 180 / Math.PI;

/* stats.css 的 .axlab / .axtitle / .vlab 都寫死了 fill，class 規則會蓋掉
   presentation attribute，所以要換顏色一律走 inline style。
   同理，畫線與畫點時若要自訂顏色，class 一定要用沒有 CSS 規則的名字（w07ln / w07pt）。 */
function w07txt(s, px, py, str, o) {
  const a = o || {};
  const n = s.add('text', {
    x: px, y: py, 'text-anchor': a.anchor || 'start', class: a.cls || 'axlab',
    style: 'fill:' + (a.fill || 'var(--muted)') + (a.bold ? ';font-weight:700' : ''),
  }, a.g);
  n.textContent = str;
  return n;
}

/* ---------- P01 可旋轉的投影方向 ---------- */
const w07spinData = (() => {
  const rand = HC.stat.lcg(7071), xs = [], ys = [];
  const th = 0.55, ca = Math.cos(th), sa = Math.sin(th);
  for (let i = 0; i < 70; i++) {
    const a = HC.stat.normal(rand) * 2.05, b = HC.stat.normal(rand) * 0.78;
    xs.push(a * ca - b * sa); ys.push(a * sa + b * ca);
  }
  const mx = HC.stat.mean(xs), my = HC.stat.mean(ys);
  return { xs: xs.map(v => v - mx), ys: ys.map(v => v - my) };
})();
const w07spinMom = (() => {
  const { xs, ys } = w07spinData, n = xs.length;
  let sxx = 0, syy = 0, sxy = 0;
  for (let i = 0; i < n; i++) { sxx += xs[i] * xs[i]; syy += ys[i] * ys[i]; sxy += xs[i] * ys[i]; }
  const d = n - 1;
  sxx /= d; syy /= d; sxy /= d;
  /* 第一主成分的角度有封閉解，不必迭代 */
  let best = 0.5 * Math.atan2(2 * sxy, sxx - syy);
  if (best < 0) best += Math.PI;
  return { sxx, syy, sxy, total: sxx + syy, best };
})();
let w07spinAngle = 8 / w07DEG, w07spinSvc = null;

function w07spinVarAt(t) {
  const m = w07spinMom, c = Math.cos(t), s = Math.sin(t);
  return m.sxx * c * c + 2 * m.sxy * c * s + m.syy * s * s;
}
function w07spinSetup() {
  const { xs, ys } = w07spinData;
  const r = Math.max(...xs.map(Math.abs), ...ys.map(Math.abs)) * 1.18;
  w07spinSvc = HC.svg('w07spinSvg', { xd: [-r, r], yd: [-r, r], h: 360 });
  w07spinSvc.grid(6, 6, { xtitle: 'X₁（已置中）', ytitle: 'X₂（已置中）', xdec: 0, ydec: 0 });
}
function w07spinDraw() {
  const s = w07spinSvc, { xs, ys } = w07spinData;
  if (!s) return;
  const t = w07spinAngle, c = Math.cos(t), sn = Math.sin(t);
  const L = s.xd[1] * 1.4;
  const g = s.clearLayer('spin');
  /* 垂直方向（第二個方向）畫淡一點當參考 */
  s.poly([[-sn * L, c * L], [sn * L, -c * L]], { cls: 'gridl', sw: 1.4 }, g);
  s.poly([[-c * L, -sn * L], [c * L, sn * L]], { stroke: HC.tok.muted, sw: 2.4 }, g);
  for (let i = 0; i < xs.length; i++) {
    const p = xs[i] * c + ys[i] * sn;
    s.seg(xs[i], ys[i], p * c, p * sn, { cls: 'resid', sw: 1 }, g);
  }
  for (let i = 0; i < xs.length; i++) {
    const p = xs[i] * c + ys[i] * sn;
    s.dot(p * c, p * sn, { r: 3.4, fill: HC.tok.b, stroke: '#fff', sw: 0.8 }, g);
    s.dot(xs[i], ys[i], { r: 4, fill: HC.tok.a, stroke: '#fff', sw: 1 }, g);
  }
  /* 把手：拖它就轉方向 */
  const hx = c * s.xd[1] * 1.02, hy = sn * s.xd[1] * 1.02;
  const h = s.dot(hx, hy, { r: 9, fill: HC.tok.held, stroke: '#fff', sw: 2, cls: 'dot drag' }, g);
  HC.drag(h, s, ({ x, y }) => {
    let a = Math.atan2(y, x);
    if (a < 0) a += Math.PI;
    if (a >= Math.PI) a -= Math.PI;
    w07spinSet(a, true);
  });
  const v = w07spinVarAt(t), m = w07spinMom;
  const vmax = w07spinVarAt(m.best);
  const near = Math.abs(t - m.best) < 0.055;
  s.txtPx(52, 20, near ? '這就是第一主成分：投影後的變異數最大'
                       : '灰線是目前的投影方向，紅點是投影後的位置',
          { cls: 'axtitle', fill: near ? HC.tok.accent : HC.tok.accent2 }, g);
  $('w07spinAng').textContent = HC.fmt(t * w07DEG, 1) + '°';
  $('w07spinVar').textContent = HC.fmt(v, 3);
  $('w07spinPve').textContent = HC.pct(v / m.total, 1);
  $('w07spinMax').textContent = HC.fmt(vmax, 3);
  $('w07spinDir').textContent = HC.fmt(m.best * w07DEG, 1) + '°';
  setStatus('w07spinStatus', near
    ? '吸附到 ' + HC.fmt(m.best * w07DEG, 1) + '°：投影後的變異數 ' + HC.fmt(v, 3)
      + '，佔總變異 ' + HC.pct(v / m.total, 1)
      + '。<strong>這就是第一主成分</strong>——再轉一點點變異數就會變小。'
    : '角度 ' + HC.fmt(t * w07DEG, 1) + '°：投影後的變異數 ' + HC.fmt(v, 3)
      + '（最大是 ' + HC.fmt(vmax, 3) + '），佔總變異 ' + HC.pct(v / m.total, 1)
      + '。紫色虛線是每個點到投影軸的垂直距離。');
}
function w07spinSet(a, fromDrag) {
  const m = w07spinMom;
  if (Math.abs(a - m.best) < 0.035) a = m.best;      /* 吸附在最大變異處 */
  w07spinAngle = a;
  const deg = Math.round(a * w07DEG);
  if (!fromDrag || $('w07spinSlider').value !== String(deg)) $('w07spinSlider').value = String(deg);
  $('w07spinSliderVal').textContent = HC.fmt(a * w07DEG, 0) + '°';
  w07spinDraw();
}
function w07spinFromSlider() { w07spinSet(parseFloat($('w07spinSlider').value) / w07DEG); }
function w07spinSnap() { w07spinSet(w07spinMom.best); }
function w07spinReset() { w07spinSet(8 / w07DEG); }

/* ---------- P02 USArrests biplot（烘焙） ---------- */
let w07biOn = true, w07biSvc = null;
function w07biSetScaled(on) { w07biOn = on; w07biDraw(); }
function w07biToggle() { w07biSetScaled(!w07biOn); }
function w07biDraw() {
  const F = FRAMES_w07bi, D = w07biOn ? F.scaled : F.unscaled, lim = D.lim;
  const s = HC.svg('w07biSvg', { xd: [-lim, lim], yd: [-lim, lim], h: 400 });
  w07biSvc = s;
  const dec = lim > 20 ? 0 : 1;
  s.grid(6, 6, { xtitle: '第一主成分的得分', ytitle: '第二主成分的得分', xdec: dec, ydec: dec });
  const g = s.clearLayer('bi');
  s.poly([[-lim, 0], [lim, 0]], { cls: 'gridl', sw: 1.2 }, g);
  s.poly([[0, -lim], [0, lim]], { cls: 'gridl', sw: 1.2 }, g);
  const call = new Set(F.callout);
  D.scores.forEach((p, i) => {
    const hot = call.has(F.tags[i]);
    s.dot(p[0], p[1], { r: hot ? 4.6 : 3.2, fill: hot ? HC.tok.a : 'rgba(44,62,122,.42)',
                        stroke: '#fff', sw: hot ? 1.4 : 0.6 }, g);
    if (hot) s.txt(p[0], p[1], F.tags[i], { dy: -9, cls: 'vlab', fill: HC.tok.accent2 }, g);
  });
  D.load.forEach((l, j) => {
    const ax = l[0] * D.arrow, ay = l[1] * D.arrow;
    s.seg(0, 0, ax, ay, { stroke: HC.tok.accent, sw: 2.2, dash: null }, g);
    /* 箭頭：在 px 座標上算一個小三角形 */
    const x2 = s.X(ax), y2 = s.Y(ay), x1 = s.X(0), y1 = s.Y(0);
    const dx = x2 - x1, dy = y2 - y1, len = Math.hypot(dx, dy) || 1;
    const ux = dx / len, uy = dy / len, w = 4.2, h = 10;
    s.add('polygon', { points: [x2 + ',' + y2,
                                (x2 - h * ux + w * uy) + ',' + (y2 - h * uy - w * ux),
                                (x2 - h * ux - w * uy) + ',' + (y2 - h * uy + w * ux)].join(' '),
                       fill: HC.tok.accent }, g);
    s.txtPx(x2 + (ux > 0 ? 6 : -6), y2 + (uy > 0 ? 15 : -7), F.cols[j],
            { cls: 'vlab', fill: HC.tok.accent, anchor: ux > 0 ? 'start' : 'end' }, g);
  });
  for (let j = 0; j < 4; j++) {
    $('w07biL' + j).textContent = HC.fmt(D.load[j][0], 3) + ' / ' + HC.fmt(D.load[j][1], 3);
  }
  $('w07biPve').textContent = HC.pct(D.pve[0], 1);
  setStatus('w07biStatus', w07biOn
    ? '標準化後（＝ISLP 圖 12.1 與圖 12.4 左）：PC1 由 Murder／Assault／Rape 三個變數'
      + '差不多平均分擔，UrbanPop 幾乎只出現在 PC2。PC1 解釋 ' + HC.pct(D.pve[0], 1) + '。'
    : '未標準化（＝ISLP 圖 12.4 右）：Assault 的負荷量 ' + HC.fmt(D.load[1][0], 3)
      + '，PC1 幾乎就是 Assault 自己，解釋了 ' + HC.pct(D.pve[0], 1)
      + '——其他三個變數等於沒參與。注意座標軸的範圍也從 ±3 變成 ±' + HC.fmt(D.lim, 0) + '。');
}

/* ---------- P04 scree plot 與累積 PVE（烘焙） ---------- */
let w07screeCum = true;
function w07screeToggleCum() { w07screeCum = !w07screeCum; w07screeDraw(); }
function w07screeSet() {
  $('w07screeVal').textContent = $('w07screeSlider').value;
  w07screeDraw();
}
function w07screeDraw() {
  const F = FRAMES_w07pve, M = parseInt($('w07screeSlider').value, 10);
  const ticks = F.pve.map((_, i) => i + 1);
  const sets = [{ label: '每個主成分的 PVE', data: F.pve, borderColor: HC.tok.accent2,
                  backgroundColor: HC.tok.accent2, borderWidth: 2.8, pointRadius: 4, fill: false }];
  if (w07screeCum) {
    sets.push({ label: '累積 PVE', data: F.cum, borderColor: HC.tok.accent3,
                backgroundColor: HC.tok.accent3, borderWidth: 2.4, pointRadius: 4,
                borderDash: [6, 4], fill: false });
  }
  HC.line('w07screeChart', { labels: ticks, datasets: sets }, {
    scales: { x: { title: { display: true, text: '第幾個主成分' } },
              y: { min: 0, max: 1.02, title: { display: true, text: '解釋的變異比例' } } },
  });
  const c = HC.get('w07screeChart');
  HC.refs(c, [HC.vline(M - 1, '留 M = ' + M)]);
  const keep = F.cum[M - 1];
  $('w07screeM').textContent = String(M);
  $('w07screeKeep').textContent = HC.pct(keep, 1);
  $('w07screeLost').textContent = HC.pct(1 - keep, 1);
  $('w07screeRss').textContent = HC.fmt(1 - keep, 4);
  $('w07screeCost').textContent = (F.n * M + F.p * M) + ' 個（原本 ' + (F.n * F.p) + ' 個）';
  setStatus('w07screeStatus', '留 M = ' + M + ' 個主成分：留住總變異的 '
    + HC.pct(keep, 1) + '，丟掉 ' + HC.pct(1 - keep, 1)
    + '。換句話說，用 ' + M + ' 維去近似這個 ' + F.n + '×' + F.p + ' 的矩陣，R² = '
    + HC.fmt(keep, 3) + '。');
}

/* ---------- P06 矩陣補全：即時跑演算法 12.1 ---------- */
const w07mcN = 50, w07mcP = 4;
let w07mcSeed = 1215, w07mcMissN = 20;
let w07mcMask = null, w07mcHat = null, w07mcApp = null;
let w07mcIterN = 0, w07mcHist = [], w07mcMss0 = 1, w07mcMssOld = 1, w07mcRel = 1;
let w07mcSvc = null, w07mcTimer = null, w07mcGen = 0;

function w07mcMakeMask() {
  const rand = HC.stat.lcg(w07mcSeed);
  const rows = [...Array(w07mcN).keys()];
  for (let i = rows.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1)); [rows[i], rows[j]] = [rows[j], rows[i]];
  }
  const mask = Array.from({ length: w07mcN }, () => new Array(w07mcP).fill(false));
  for (let k = 0; k < w07mcMissN; k++) mask[rows[k]][Math.floor(rand() * w07mcP)] = true;
  return mask;
}
function w07mcRank1(A) {
  /* 最佳秩一近似：對 AᵀA 做冪迭代求最大右奇異向量，再算 (A v) vᵀ */
  let v = new Array(w07mcP).fill(1 / Math.sqrt(w07mcP));
  const G = Array.from({ length: w07mcP }, () => new Array(w07mcP).fill(0));
  for (let j = 0; j < w07mcP; j++) {
    for (let k = j; k < w07mcP; k++) {
      let s = 0;
      for (let i = 0; i < w07mcN; i++) s += A[i][j] * A[i][k];
      G[j][k] = s; G[k][j] = s;
    }
  }
  for (let it = 0; it < 90; it++) {
    const w = new Array(w07mcP).fill(0);
    for (let j = 0; j < w07mcP; j++) for (let k = 0; k < w07mcP; k++) w[j] += G[j][k] * v[k];
    const nrm = Math.hypot(...w) || 1;
    v = w.map(x => x / nrm);
  }
  const out = [];
  for (let i = 0; i < w07mcN; i++) {
    let u = 0;
    for (let j = 0; j < w07mcP; j++) u += A[i][j] * v[j];
    out.push(v.map(vj => u * vj));
  }
  return out;
}
function w07mcInit() {
  const X = FRAMES_w07mc.X;
  w07mcMask = w07mcMakeMask();
  w07mcHat = X.map(r => r.slice());
  for (let j = 0; j < w07mcP; j++) {
    let s = 0, c = 0;
    for (let i = 0; i < w07mcN; i++) if (!w07mcMask[i][j]) { s += X[i][j]; c++; }
    const bar = c ? s / c : 0;
    for (let i = 0; i < w07mcN; i++) if (w07mcMask[i][j]) w07mcHat[i][j] = bar;
  }
  let s0 = 0, c0 = 0;
  for (let i = 0; i < w07mcN; i++) {
    for (let j = 0; j < w07mcP; j++) if (!w07mcMask[i][j]) { s0 += X[i][j] * X[i][j]; c0++; }
  }
  w07mcMss0 = s0 / c0; w07mcMssOld = w07mcMss0; w07mcRel = 1;
  w07mcApp = null; w07mcIterN = 0; w07mcHist = [];
}
function w07mcStep() {
  if (w07mcIterN >= 40) return false;
  const X = FRAMES_w07mc.X;
  const app = w07mcRank1(w07mcHat);
  for (let i = 0; i < w07mcN; i++) {
    for (let j = 0; j < w07mcP; j++) if (w07mcMask[i][j]) w07mcHat[i][j] = app[i][j];
  }
  let s = 0, c = 0;
  for (let i = 0; i < w07mcN; i++) {
    for (let j = 0; j < w07mcP; j++) {
      if (!w07mcMask[i][j]) { const d = X[i][j] - app[i][j]; s += d * d; c++; }
    }
  }
  const mss = s / c;
  w07mcRel = (w07mcMssOld - mss) / w07mcMss0;
  w07mcMssOld = mss; w07mcApp = app; w07mcIterN += 1;
  w07mcHist.push(mss);
  w07mcRender(); w07mcChart();
  return w07mcRel > 1e-7;
}
function w07mcRun() {
  const gen = ++w07mcGen;
  if (w07mcTimer) clearTimeout(w07mcTimer);
  const tick = () => {
    if (gen !== w07mcGen) return;
    if (w07mcStep()) w07mcTimer = setTimeout(tick, 420);
    else w07mcTimer = null;
  };
  tick();
}
function w07mcCorr() {
  if (!w07mcApp) return NaN;
  const X = FRAMES_w07mc.X, a = [], b = [];
  for (let i = 0; i < w07mcN; i++) {
    for (let j = 0; j < w07mcP; j++) if (w07mcMask[i][j]) { a.push(w07mcApp[i][j]); b.push(X[i][j]); }
  }
  if (a.length < 3) return NaN;
  const ma = HC.stat.mean(a), mb = HC.stat.mean(b);
  let sab = 0, saa = 0, sbb = 0;
  for (let k = 0; k < a.length; k++) {
    sab += (a[k] - ma) * (b[k] - mb); saa += (a[k] - ma) ** 2; sbb += (b[k] - mb) ** 2;
  }
  return sab / Math.sqrt(saa * sbb);
}
function w07mcShade(v) {
  const t = Math.max(-1, Math.min(1, v / 2.4));
  return t >= 0 ? 'rgba(192,57,43,' + (0.14 + 0.72 * t).toFixed(3) + ')'
                : 'rgba(44,62,122,' + (0.14 + 0.72 * -t).toFixed(3) + ')';
}
function w07mcRender() {
  const F = FRAMES_w07mc, s = w07mcSvc;
  if (!s) return;
  const g = s.clearLayer('grid2');
  const x0 = 52, cw = (606 - x0) / w07mcN, rh = 17, y0 = 44;
  s.txtPx(x0, 20, '標準化後的 USArrests：每一欄一個州（字母序），四列是四個變數',
          { cls: 'axtitle' }, g);
  const short = ['Mur', 'Ass', 'Urb', 'Rap'];
  for (let j = 0; j < w07mcP; j++) {
    s.txtPx(x0 - 6, y0 + j * rh + 12, short[j], { cls: 'axlab', anchor: 'end' }, g);
    for (let i = 0; i < w07mcN; i++) {
      const miss = w07mcMask[i][j], filled = miss && w07mcApp;
      s.add('rect', { x: x0 + i * cw, y: y0 + j * rh, width: cw - 0.7, height: rh - 1.6, rx: 1.6,
                      fill: miss ? (filled ? w07mcShade(w07mcHat[i][j]) : '#fff')
                                 : w07mcShade(F.X[i][j]),
                      stroke: miss ? (filled ? HC.tok.held : HC.tok.muted) : 'none',
                      'stroke-width': miss ? 1.5 : 0,
                      'stroke-dasharray': miss && !filled ? '2 1.6' : '' }, g);
    }
  }
  const ly = y0 + w07mcP * rh + 22;
  const chip = (px, fill, stroke, dash, label) => {
    s.add('rect', { x: px, y: ly - 9, width: 13, height: 11, rx: 2, fill: fill,
                    stroke: stroke, 'stroke-width': stroke ? 1.5 : 0,
                    'stroke-dasharray': dash || '' }, g);
    s.txtPx(px + 18, ly, label, { cls: 'axlab' }, g);
  };
  chip(x0, w07mcShade(1.6), null, null, '觀測值（紅高藍低）');
  chip(x0 + 168, '#fff', HC.tok.muted, '2 1.6', '被挖掉');
  chip(x0 + 268, w07mcShade(1.1), HC.tok.held, null, '已補值');
  $('w07mcMiss').textContent = w07mcMissN + ' / ' + (w07mcN * w07mcP)
    + '（' + HC.pct(w07mcMissN / (w07mcN * w07mcP), 0) + '）';
  $('w07mcIter').textContent = String(w07mcIterN);
  $('w07mcMss').textContent = w07mcHist.length ? HC.fmt(w07mcHist[w07mcHist.length - 1], 4) : '—';
  $('w07mcRel').textContent = w07mcIterN ? w07mcRel.toExponential(2) : '—';
  const r = w07mcCorr();
  $('w07mcCorr').textContent = Number.isNaN(r) ? '—' : HC.fmt(r, 4);
  setStatus('w07mcStatus', w07mcIterN === 0
    ? '起點（步驟 1）：' + w07mcMissN + ' 個格子被挖掉，先用該欄觀測值的平均填進去。'
      + '按「單步」開始迭代。'
    : '第 ' + w07mcIterN + ' 輪：觀測格上的 MSS = '
      + HC.fmt(w07mcHist[w07mcHist.length - 1], 4) + '，相對改善 ' + w07mcRel.toExponential(2)
      + '。橘框裡是補出來的值，跟真值的相關係數 ' + HC.fmt(r, 3)
      + '（相對改善跌破 1e−7 就算收斂）。');
}
function w07mcChart() {
  HC.line('w07mcChart', {
    labels: w07mcHist.map((_, i) => i + 1),
    datasets: [{ label: '觀測格上的 MSS', data: w07mcHist, borderColor: HC.tok.accent,
                 backgroundColor: HC.tok.accent, borderWidth: 2.6, pointRadius: 3.5, fill: false }],
  }, {
    scales: { x: { title: { display: true, text: '第幾輪迭代' } },
              y: { title: { display: true, text: '觀測格上的均方誤差' } } },
  });
}
function w07mcReset() {
  w07mcGen += 1;
  if (w07mcTimer) { clearTimeout(w07mcTimer); w07mcTimer = null; }
  if (!w07mcSvc) w07mcSvc = HC.svg('w07mcSvg', { h: 190 });
  w07mcInit(); w07mcRender(); w07mcChart();
}
function w07mcReseed() { w07mcSeed = (w07mcSeed * 31 + 17) % 99991; w07mcReset(); }
function w07mcSetMiss() {
  w07mcMissN = parseInt($('w07mcSlider').value, 10);
  $('w07mcSliderVal').textContent = String(w07mcMissN);
  w07mcReset();
}

/* ---------- P07 K-means 逐步器 ---------- */
const w07kmPts = (() => {
  const rand = HC.stat.lcg(1204), cen = [[-2.4, 2.1], [2.3, 1.6], [-0.2, -2.3]];
  const xs = [], ys = [];
  for (let k = 0; k < 3; k++) {
    for (let i = 0; i < 24; i++) {
      xs.push(cen[k][0] + HC.stat.normal(rand) * 1.02);
      ys.push(cen[k][1] + HC.stat.normal(rand) * 1.02);
    }
  }
  return { xs, ys, n: xs.length };
})();
let w07kmK = 3, w07kmSeed = 5, w07kmLab = null, w07kmCen = null;
let w07kmPhase = 'init', w07kmSteps = 0, w07kmHist = [], w07kmMoved = 0, w07kmDone = false;
let w07kmSvc = null, w07kmTimer = null, w07kmGen = 0, w07kmFinals = [];

function w07kmWssNow() {
  if (!w07kmCen) return NaN;
  let s = 0;
  for (let i = 0; i < w07kmPts.n; i++) {
    const c = w07kmCen[w07kmLab[i]];
    s += (w07kmPts.xs[i] - c[0]) ** 2 + (w07kmPts.ys[i] - c[1]) ** 2;
  }
  return s;
}
function w07kmCenters() {
  const sum = Array.from({ length: w07kmK }, () => [0, 0, 0]);
  for (let i = 0; i < w07kmPts.n; i++) {
    const k = w07kmLab[i];
    sum[k][0] += w07kmPts.xs[i]; sum[k][1] += w07kmPts.ys[i]; sum[k][2] += 1;
  }
  return sum.map((s, k) => (s[2] ? [s[0] / s[2], s[1] / s[2]]
                                 : (w07kmCen ? w07kmCen[k] : [0, 0])));
}
function w07kmAssign() {
  let moved = 0;
  for (let i = 0; i < w07kmPts.n; i++) {
    let bk = 0, bd = Infinity;
    for (let k = 0; k < w07kmK; k++) {
      const d = (w07kmPts.xs[i] - w07kmCen[k][0]) ** 2 + (w07kmPts.ys[i] - w07kmCen[k][1]) ** 2;
      if (d < bd) { bd = d; bk = k; }
    }
    if (bk !== w07kmLab[i]) { w07kmLab[i] = bk; moved += 1; }
  }
  return moved;
}
function w07kmStep() {
  if (w07kmDone) return false;
  if (w07kmPhase === 'assign' || w07kmPhase === 'init') {
    w07kmCen = w07kmCenters(); w07kmPhase = 'update';
  } else {
    w07kmMoved = w07kmAssign(); w07kmPhase = 'assign';
    if (w07kmMoved === 0) {
      w07kmDone = true;
      const w = w07kmWssNow();
      w07kmFinals.push(w);
    }
  }
  w07kmSteps += 1;
  w07kmHist.push(w07kmWssNow());
  w07kmRender();
  return !w07kmDone;
}
function w07kmRun() {
  const gen = ++w07kmGen;
  if (w07kmTimer) clearTimeout(w07kmTimer);
  const tick = () => {
    if (gen !== w07kmGen) return;
    if (w07kmStep() && w07kmSteps < 40) w07kmTimer = setTimeout(tick, 420);
    else w07kmTimer = null;
  };
  tick();
}
function w07kmSetup() {
  const { xs, ys } = w07kmPts;
  const pad = 1.0;
  w07kmSvc = HC.svg('w07kmSvg', {
    xd: [Math.min(...xs) - pad, Math.max(...xs) + pad],
    yd: [Math.min(...ys) - pad, Math.max(...ys) + pad], h: 330,
    pad: { l: 34, r: 268, t: 26, b: 32 },
  });
  w07kmSvc.grid(4, 4, { xdec: 0, ydec: 0 });
}
function w07kmRender() {
  const s = w07kmSvc;
  if (!s) return;
  const g = s.clearLayer('km');
  s.txtPx(34, 18, 'K = ' + w07kmK + '，第 ' + w07kmSteps + ' 步'
    + (w07kmDone ? '（已收斂）' : ''), { cls: 'axtitle' }, g);
  for (let i = 0; i < w07kmPts.n; i++) {
    s.dot(w07kmPts.xs[i], w07kmPts.ys[i],
          { r: 4, fill: w07CL[w07kmLab[i] % 4], stroke: '#fff', sw: 1 }, g);
  }
  if (w07kmCen) {
    w07kmCen.forEach((c, k) => {
      s.dot(c[0], c[1], { r: 9.5, fill: w07CL[k % 4], stroke: '#1a1a2e', sw: 2.6 }, g);
      s.dot(c[0], c[1], { r: 3, fill: '#fff' }, g);
    });
  }
  /* 右邊：群內平方和隨步數的曲線（同一個 SVG，用 px 座標自己畫） */
  const bx0 = 396, bx1 = 604, by0 = 44, by1 = 276;
  s.add('rect', { x: bx0, y: by0, width: bx1 - bx0, height: by1 - by0, rx: 6,
                  fill: '#fff', stroke: HC.tok.cardBorder }, g);
  s.txtPx(bx0, by0 - 8, '群內平方和（只會往下）', { cls: 'axtitle' }, g);
  const hs = w07kmHist.filter(v => Number.isFinite(v));
  if (hs.length) {
    const hi = Math.max(...hs) * 1.06, lo = 0;
    const px = i => bx0 + 14 + (bx1 - bx0 - 26) * (hs.length < 2 ? 0 : i / (hs.length - 1));
    const py = v => by1 - 18 - (by1 - by0 - 30) * (v - lo) / (hi - lo || 1);
    s.add('polyline', { points: hs.map((v, i) => px(i) + ',' + py(v)).join(' '),
                        fill: 'none', stroke: HC.tok.accent, 'stroke-width': 2.4 }, g);
    hs.forEach((v, i) => s.add('circle', { cx: px(i), cy: py(v), r: 3.2,
                                           fill: HC.tok.accent, stroke: '#fff',
                                           'stroke-width': 1 }, g));
    s.txtPx(bx0 + 12, by1 - 4, '步數 1 … ' + hs.length, { cls: 'axlab' }, g);
    s.txtPx(bx1 - 12, by0 + 14, HC.fmt(hs[hs.length - 1], 1),
            { cls: 'axlab', anchor: 'end', fill: HC.tok.accent }, g);
  } else {
    s.txtPx(bx0 + 14, (by0 + by1) / 2, '按「單步」開始', { cls: 'axlab' }, g);
  }
  hlLine('w07kmCode', w07kmSteps === 0 ? 1 : (w07kmDone ? 5 : (w07kmPhase === 'update' ? 3 : 4)));
  const phase = w07kmSteps === 0 ? '隨機指派（步驟 1）'
    : (w07kmPhase === 'update' ? '2(a) 算群心' : '2(b) 重新指派');
  $('w07kmK').textContent = String(w07kmK);
  $('w07kmStepN').textContent = w07kmSteps === 0 ? '—' : String(w07kmSteps);
  $('w07kmPhase').textContent = w07kmDone ? '已收斂' : phase;
  $('w07kmWss').textContent = w07kmHist.length
    ? HC.fmt(w07kmHist[w07kmHist.length - 1], 2) : '—';
  $('w07kmMoved').textContent = w07kmSteps === 0 || w07kmPhase === 'update'
    ? '—' : String(w07kmMoved);
  $('w07kmTried').textContent = String(w07kmFinals.length);
  $('w07kmBest').textContent = w07kmFinals.length ? HC.fmt(Math.min(...w07kmFinals), 2) : '—';
  $('w07kmWorst').textContent = w07kmFinals.length ? HC.fmt(Math.max(...w07kmFinals), 2) : '—';
  setStatus('w07kmStatus', w07kmSteps === 0
    ? 'K = ' + w07kmK + '，' + w07kmPts.n + ' 個點剛剛被隨機指派（種子 ' + w07kmSeed
      + '）。按「單步」交替執行「算群心」與「重新指派」。'
    : (w07kmDone
      ? '第 ' + w07kmSteps + ' 步：沒有任何點換群，收斂。群內平方和 '
        + HC.fmt(w07kmHist[w07kmHist.length - 1], 2)
        + '。按「換初始值」再跑一次，看它會不會停在別的地方。'
      : '第 ' + w07kmSteps + ' 步 · ' + phase + '：群內平方和 '
        + HC.fmt(w07kmHist[w07kmHist.length - 1], 2)
        + (w07kmPhase === 'assign' ? '，這一步有 ' + w07kmMoved + ' 個點換了群。'
                                   : '，群心移到了各群的平均位置。')));
}
function w07kmReset() {
  w07kmGen += 1;
  if (w07kmTimer) { clearTimeout(w07kmTimer); w07kmTimer = null; }
  const rand = HC.stat.lcg(w07kmSeed);
  w07kmLab = [];
  for (let i = 0; i < w07kmPts.n; i++) w07kmLab.push(Math.floor(rand() * w07kmK));
  /* 保證每一群至少有一點，否則群心會是空的 */
  for (let k = 0; k < w07kmK; k++) if (!w07kmLab.includes(k)) w07kmLab[k] = k;
  w07kmCen = null; w07kmPhase = 'init'; w07kmSteps = 0; w07kmHist = [];
  w07kmMoved = 0; w07kmDone = false;
  w07kmRender();
}
function w07kmReseed() { w07kmSeed = (w07kmSeed * 41 + 7) % 9973; w07kmReset(); }
function w07kmSetK() {
  w07kmK = parseInt($('w07kmSel').value, 10);
  w07kmFinals = [];
  w07kmReset();
}

/* ---------- P08 Dendrogram + 可拖切線（烘焙） ---------- */
let w07dLk = 'complete', w07dCut = 0.55, w07dS1 = null, w07dS2 = null, w07dReady = false;
function w07dTree() { return FRAMES_w07dendro.trees[w07dLk]; }
function w07dLabels(h) {
  const T = w07dTree(), n = FRAMES_w07dendro.n, Z = T.Z;
  const par = [...Array(2 * n - 1).keys()];
  const find = x => { while (par[x] !== x) { par[x] = par[par[x]]; x = par[x]; } return x; };
  for (let i = 0; i < Z.length; i++) {
    if (Z[i][2] <= h) { par[find(Z[i][0])] = n + i; par[find(Z[i][1])] = n + i; }
  }
  const map = new Map(), lab = new Array(n);
  T.order.forEach(leaf => {                      /* 依葉子的左右順序給編號，顏色才穩定 */
    const r = find(leaf);
    if (!map.has(r)) map.set(r, map.size);
    lab[leaf] = map.get(r);
  });
  return { lab, k: map.size, find };
}
function w07dLayout() {
  const T = w07dTree(), n = FRAMES_w07dendro.n, Z = T.Z;
  const pos = new Array(2 * n - 1).fill(0), hgt = new Array(2 * n - 1).fill(0);
  T.order.forEach((leaf, i) => { pos[leaf] = i; });
  for (let i = 0; i < Z.length; i++) {
    pos[n + i] = (pos[Z[i][0]] + pos[Z[i][1]]) / 2;
    hgt[n + i] = Z[i][2];
  }
  return { pos, hgt };
}
function w07dSetup() {
  const P = FRAMES_w07dendro.pts;
  const xs = P.map(p => p[0]), ys = P.map(p => p[1]);
  const pad = 0.9;
  w07dS1 = HC.svg('w07dendroSvg', {
    xd: [Math.min(...xs) - pad, Math.max(...xs) + pad],
    yd: [Math.min(...ys) - pad, Math.max(...ys) + pad], h: 350,
    pad: { l: 30, r: 340, t: 30, b: 34 },
  });
  w07dS1.grid(4, 4, { xdec: 0, ydec: 0 });
  w07dReady = true;
}
function w07dRescale() {
  const T = w07dTree(), n = FRAMES_w07dendro.n;
  w07dS2 = HC.svg('w07dendroSvg', {
    xd: [-0.8, n - 0.2], yd: [0, T.hmax * 1.1], h: 350,
    pad: { l: 322, r: 16, t: 30, b: 34 },
  });
  return w07dS2;
}
function w07dDraw() {
  if (!w07dReady) return;
  const F = FRAMES_w07dendro, n = F.n, T = w07dTree();
  const s2 = w07dRescale();
  const h = w07dCut * T.hmax * 1.1;
  const { lab, k, find } = w07dLabels(h);
  const { pos, hgt } = w07dLayout();
  /* 左：散佈圖，顏色跟著切線 */
  const g1 = w07dS1.clearLayer('pts');
  w07dS1.txtPx(30, 20, '左：資料（顏色 = 這一刀切出的群）', { cls: 'axtitle' }, g1);
  F.pts.forEach((p, i) => w07dS1.dot(p[0], p[1],
    { r: 5, fill: w07CL[lab[i] % 4], stroke: '#fff', sw: 1.2 }, g1));
  /* 右：樹 */
  const g2 = s2.clearLayer('tree');
  s2.txtPx(322, 20, '右：' + w07dLk + ' linkage 的樹狀圖', { cls: 'axtitle' }, g2);
  for (let t = 0; t <= 4; t++) {
    const v = T.hmax * 1.1 * t / 4;
    s2.add('line', { cls: 'gridl', x1: s2.X(s2.xd[0]), y1: s2.Y(v),
                     x2: s2.X(s2.xd[1]), y2: s2.Y(v) }, g2);
    s2.txtPx(s2.pad.l - 5, s2.Y(v) + 3.5, HC.fmt(v, 1),
             { cls: 'axlab', anchor: 'end' }, g2);
  }
  s2.txtPx((s2.pad.l + s2.W - s2.pad.r) / 2, s2.H - 6, '合併高度（縱軸）· 30 個葉子',
           { cls: 'axtitle', anchor: 'middle' }, g2);
  const colOf = node => {
    if (node < n) return w07CL[lab[node] % 4];
    const i = node - n;
    return T.Z[i][2] <= h ? w07CL[lab[find(node) === find(T.Z[i][0]) ? T.Z[i][0] : T.Z[i][0]] % 4]
                          : '#333';
  };
  for (let i = 0; i < T.Z.length; i++) {
    const a = T.Z[i][0], b = T.Z[i][1], y = T.Z[i][2];
    const col = y <= h ? w07CL[lab[a < n ? a : T.Z[a - n][0] < n ? T.Z[a - n][0] : a - n] % 4]
                       : '#333';
    const cc = y <= h ? colOf(a) : '#333';
    const sw = y <= h ? 1.8 : 1.5;
    s2.poly([[pos[a], hgt[a]], [pos[a], y], [pos[b], y], [pos[b], hgt[b]]],
            { stroke: cc || col, sw: sw, cls: 'fit' }, g2);
  }
  /* 切線（可拖） */
  const gc = s2.clearLayer('cut');
  s2.poly([[s2.xd[0], h], [s2.xd[1], h]],
          { stroke: HC.tok.held, sw: 2.6, dash: '7 4' }, gc);
  s2.dot(s2.xd[1], h, { r: 7.5, fill: HC.tok.held, stroke: '#fff', sw: 2, cls: 'dot drag' }, gc);
  s2.txtPx(s2.pad.l + 6, s2.Y(h) - 6, '切在 ' + HC.fmt(h, 2) + ' → ' + k + ' 群',
           { cls: 'axlab', fill: HC.tok.accent }, gc);
  let chain = 0;
  for (let i = 0; i < T.Z.length; i++) {
    if ((T.Z[i][0] < n) !== (T.Z[i][1] < n)) chain += 1;
  }
  $('w07dendroLk').textContent = w07dLk;
  $('w07dendroH').textContent = HC.fmt(h, 2);
  $('w07dendroK').textContent = String(k);
  $('w07dendroMax').textContent = HC.fmt(T.hmax, 2);
  $('w07dendroChain').textContent = chain + ' / ' + (n - 1);
  const sizes = {};
  lab.forEach(v => { sizes[v] = (sizes[v] || 0) + 1; });
  const arr = Object.values(sizes).sort((x, y) => y - x);
  setStatus('w07dendroStatus', w07dLk + ' linkage：切在高度 ' + HC.fmt(h, 2)
    + ' 得到 ' + k + ' 群，各群大小 ' + arr.join(' / ')
    + '。整棵樹有 ' + chain + ' 次合併是「大群黏上一顆單點」'
    + (w07dLk === 'single' ? '——鏈狀效應就是這樣長出來的。'
                           : '（把 linkage 換成 single 看這個數字怎麼變）。'));
}
function w07dInstallDrag() {
  const s2 = w07dRescale();
  const g = s2.layer('hit');
  if (g.childElementCount) return;
  const rect = s2.add('rect', {
    x: s2.pad.l, y: s2.pad.t, width: s2.W - s2.pad.l - s2.pad.r, height: s2.ih,
    fill: 'transparent', style: 'cursor:ns-resize',
  }, g);
  HC.drag(rect, s2, ({ y }) => {
    const T = w07dTree();
    w07dCut = Math.max(0.02, Math.min(0.98, y / (T.hmax * 1.1)));
    $('w07dendroSlider').value = String(Math.round(w07dCut * 100));
    w07dDraw();
  });
}
function w07dendroFromSlider() {
  w07dCut = parseFloat($('w07dendroSlider').value) / 100;
  w07dDraw();
}
function w07dendroSetLk() {
  w07dLk = $('w07dendroSel').value;
  w07dDraw();
}
function w07dendroReset() {
  w07dLk = 'complete'; w07dCut = 0.55;
  $('w07dendroSel').value = 'complete';
  $('w07dendroSlider').value = '55';
  w07dDraw();
}

/* ---------- P09 分群的實務決策（襪子與電腦） ---------- */
const w07practModes = { raw: '原始次數', scaled: '標準化', dollar: '花費金額' };
let w07practMode = 'raw', w07practOut = false, w07practSvc = null;
function w07practMat() {
  const F = FRAMES_w07shop;
  let a = F.socks.slice(), b = F.comp.slice();
  if (w07practOut) { a = a.concat([60]); b = b.concat([0]); }
  if (w07practMode === 'dollar') {
    a = a.map(v => v * F.priceSock); b = b.map(v => v * F.priceComp);
  } else if (w07practMode === 'scaled') {
    const za = HC.stat.sd(a) || 1, zb = HC.stat.sd(b) || 1;
    const ma = HC.stat.mean(a), mb = HC.stat.mean(b);
    a = a.map(v => (v - ma) / za); b = b.map(v => (v - mb) / zb);
  }
  return { a, b, n: a.length };
}
function w07practKm(M) {
  let best = null;
  for (let t = 0; t < 24; t++) {
    const rand = HC.stat.lcg(9001 + t * 131);
    let lab = [];
    for (let i = 0; i < M.n; i++) lab.push(Math.floor(rand() * 2));
    if (!lab.includes(0)) lab[0] = 0;
    if (!lab.includes(1)) lab[1] = 1;
    let cen = null;
    for (let it = 0; it < 30; it++) {
      cen = [[0, 0, 0], [0, 0, 0]];
      for (let i = 0; i < M.n; i++) {
        cen[lab[i]][0] += M.a[i]; cen[lab[i]][1] += M.b[i]; cen[lab[i]][2] += 1;
      }
      cen = cen.map(c => (c[2] ? [c[0] / c[2], c[1] / c[2]] : [NaN, NaN]));
      let moved = 0;
      for (let i = 0; i < M.n; i++) {
        const d0 = (M.a[i] - cen[0][0]) ** 2 + (M.b[i] - cen[0][1]) ** 2;
        const d1 = (M.a[i] - cen[1][0]) ** 2 + (M.b[i] - cen[1][1]) ** 2;
        const k = d0 <= d1 ? 0 : 1;
        if (k !== lab[i]) { lab[i] = k; moved += 1; }
      }
      if (!moved) break;
    }
    let w = 0;
    for (let i = 0; i < M.n; i++) {
      w += (M.a[i] - cen[lab[i]][0]) ** 2 + (M.b[i] - cen[lab[i]][1]) ** 2;
    }
    if (!best || w < best.w) best = { lab: lab.slice(), cen: cen, w: w };
  }
  return best;
}
function w07practDraw() {
  const F = FRAMES_w07shop, M = w07practMat(), R = w07practKm(M);
  const lim = Math.max(...M.a.map(Math.abs), ...M.b.map(Math.abs), 0.1);
  const lo = Math.min(0, ...M.a, ...M.b);
  const s = HC.svg('w07practSvg', { xd: [lo - lim * 0.08, lim * 1.12],
                                    yd: [lo - lim * 0.08, lim * 1.12], h: 340,
                                    pad: { l: 44, r: 250, t: 28, b: 36 } });
  w07practSvc = s;
  const dec = lim > 20 ? 0 : 1;
  s.grid(4, 4, { xtitle: '襪子（' + w07practModes[w07practMode] + '）',
                 ytitle: '電腦', xdec: dec, ydec: dec });
  const g = s.clearLayer('pt');
  s.txtPx(44, 18, '左：八位顧客在這個尺度下的位置（顏色 = K = 2 的群）', { cls: 'axtitle' }, g);
  for (let i = 0; i < M.n; i++) {
    const isOut = w07practOut && i === M.n - 1;
    s.dot(M.a[i], M.b[i], { r: isOut ? 7.5 : 5.5, fill: w07CL[R.lab[i]],
                            stroke: isOut ? HC.tok.accent : '#fff', sw: isOut ? 2.6 : 1.2 }, g);
    s.txt(M.a[i], M.b[i], isOut ? '離群' : String(i + 1),
          { dy: -10, cls: 'vlab', fill: HC.tok.accent2 }, g);
  }
  R.cen.forEach((c, k) => {
    if (!Number.isFinite(c[0])) return;
    s.dot(c[0], c[1], { r: 9, fill: w07CL[k], stroke: '#1a1a2e', sw: 2.6 }, g);
    s.dot(c[0], c[1], { r: 2.6, fill: '#fff' }, g);
  });
  /* 右：兩個變數的長條，看誰的變異大 */
  const bx0 = 388, bx1 = 604, by0 = 46, by1 = 292;
  s.add('rect', { x: bx0, y: by0, width: bx1 - bx0, height: by1 - by0, rx: 6,
                  fill: '#fff', stroke: HC.tok.cardBorder }, g);
  s.txtPx(bx0, by0 - 8, '右：每位顧客的兩個變數', { cls: 'axtitle' }, g);
  const hi = Math.max(...M.a, ...M.b, 0.1), lo2 = Math.min(0, ...M.a, ...M.b);
  const bw = (bx1 - bx0 - 24) / (M.n * 2 + 1);
  const yv = v => by1 - 22 - (by1 - by0 - 40) * (v - lo2) / (hi - lo2 || 1);
  s.add('line', { cls: 'ax', x1: bx0 + 10, y1: yv(0), x2: bx1 - 10, y2: yv(0) }, g);
  for (let i = 0; i < M.n; i++) {
    const x = bx0 + 14 + i * bw * 2;
    [[M.a[i], HC.tok.a], [M.b[i], HC.tok.c]].forEach((d, j) => {
      const y1 = yv(0), y2 = yv(d[0]);
      s.add('rect', { x: x + j * bw * 0.9, y: Math.min(y1, y2), width: bw * 0.82,
                      height: Math.max(1, Math.abs(y2 - y1)), fill: d[1], rx: 1 }, g);
    });
  }
  s.txtPx(bx0 + 12, by1 - 6, '每組左＝襪子、右＝電腦', { cls: 'axlab' }, g);
  const vA = HC.stat.variance(M.a), vB = HC.stat.variance(M.b);
  const drv = vA > vB * 1.4 ? '襪子' : (vB > vA * 1.4 ? '電腦' : '兩者相當');
  const grp = k => M.a.map((_, i) => i).filter(i => R.lab[i] === k)
    .map(i => (w07practOut && i === M.n - 1) ? '離群' : String(i + 1)).join(' ');
  $('w07practMode').textContent = w07practModes[w07practMode]
    + (w07practOut ? '（含離群值）' : '');
  $('w07practG1').textContent = '顧客 ' + grp(0);
  $('w07practG2').textContent = '顧客 ' + grp(1);
  $('w07practDrv').textContent = drv + '（變異數 ' + HC.fmt(vA, 2) + ' vs ' + HC.fmt(vB, 2) + '）';
  $('w07practWss').textContent = HC.fmt(R.w, 2);
  const msg = {
    raw: '用原始次數：襪子的變異數比電腦大幾十倍，歐氏距離幾乎只由襪子決定，'
       + '兩群就是「買比較多襪子」與「買比較少襪子」——電腦有沒有買在這個分組中沒有發揮作用。',
    scaled: '標準化之後：兩個變數的變異數都是 1，電腦終於有同等的影響力，'
          + '分群變成「有買電腦」與「沒買電腦」。同一份資料、同一個 K，答案完全不同。',
    dollar: '換成花費金額：電腦一台 1400 元、襪子一雙 2 元，'
          + '現在換成電腦主宰距離——分群還是「有買電腦 / 沒買」，但理由跟標準化完全不同。',
  }[w07practMode];
  setStatus('w07practStatus', msg
    + (w07practOut ? ' <strong>離群值已加入：</strong>那位買 60 雙襪子的顧客自己吃掉一整群，'
                     + '剩下八位被擠進另一群——K-means 強迫每一點都要有群，這是代價。' : ''));
}
function w07practSetMode() { w07practMode = $('w07practSel').value; w07practDraw(); }
function w07practToggleOut() { w07practOut = !w07practOut; w07practDraw(); }
function w07practReset() {
  w07practMode = 'raw'; w07practOut = false;
  $('w07practSel').value = 'raw';
  w07practDraw();
}

/* ---------- P10 t-SNE 與 PCA 的嵌入（烘焙） ---------- */
const w07tsneCols = ['#2c3e7a', '#c0392b', '#1a6b4a', '#f39c12', '#8e44ad',
                     '#16a085', '#d35400', '#2980b9', '#7f8c8d', '#c2185b'];
function w07tsneSet() { w07tsneDraw(); }
function w07tsneDraw() {
  const F = FRAMES_w07tsne, key = $('w07tsneSel').value, V = F.views[key];
  const sets = [];
  for (let d = 0; d < 10; d++) {
    sets.push({
      label: String(d),
      data: V.xy.map((p, i) => (F.labels[i] === d ? { x: p[0], y: p[1] } : null))
              .filter(Boolean),
      backgroundColor: w07tsneCols[d], pointRadius: 2.6, borderWidth: 0,
    });
  }
  HC.scatter('w07tsneChart', { datasets: sets }, {
    interaction: { mode: 'nearest', intersect: true },
    plugins: { legend: { labels: { boxWidth: 8, boxHeight: 8 } } },
    scales: { x: { title: { display: true, text: '第一個座標（沒有單位）' } },
              y: { title: { display: true, text: '第二個座標（沒有單位）' } } },
  });
  $('w07tsneName').textContent = V.name;
  $('w07tsneN').textContent = String(F.n);
  setStatus('w07tsneStatus', key === 'pca'
    ? 'PCA：只是線性投影，前兩個主成分把 64 維壓成 2 維，十個數字大量重疊——'
      + '線性方法抓不到「彎曲」的結構。'
    : V.name + '：同一批 ' + F.n + ' 個點被拉成清楚的團（顏色是真實標籤，沒有參與計算）。'
      + '但團的大小、團之間的距離、還有座標本身，都不可以拿來下結論。');
}

/* ---------- 啟動 ----------
   規則：SVG 元件的初始化一律放在 HC.ready() 外面。
   Chart.js 從 CDN 載不到時 HC.ready() 不會執行，若把 SVG 初始化放進去，
   手寫的 SVG 元件會跟著一起死掉。HC.line / HC.scatter 在 Chart 未載入時安全地回傳 null。 */
w07spinSetup();
w07spinSet(8 / w07DEG);
w07biDraw();
w07mcReset();
w07kmSetup();
w07kmReset();
w07dSetup();
w07dInstallDrag();
w07dDraw();
w07practDraw();
HC.ready(() => {
  w07screeDraw();
  w07mcChart();
  w07tsneDraw();
});
/* 詞彙卡由 tools/inject_data.py 在 DATA 區段內呼叫 HC.initFlashcards()，
   資料一定要先於初始化，所以這裡不呼叫。 */
"""


# 核心閱讀保留；詳細計算、進階方法與 Lab 以主題收合。
from reading_flow_ch7_8_9_12 import apply_reading_flow
PAGEJS += apply_reading_flow('unsupervised_learning', BODIES)
from teaching_scope_ch7_8_9_12 import clean_pagejs
PAGEJS = clean_pagejs('unsupervised_learning', PAGEJS)

from lecture_alignment_ch12 import augment
augment(BODIES)

# 2026-12-01 全章稽核與加深（HANDOFF §33）：整節覆寫，必須是最後一層。UNSUP_SKIP=1 可略過（取上游快照用）。
import os  # noqa: E402
if not os.environ.get("UNSUP_SKIP"):
    from unsup_deepen import augment as _deepen
    PAGEJS = _deepen(BODIES, PAGEJS)

if __name__ == "__main__":
    apply("unsupervised_learning", BODIES, PAGEJS, frames())
