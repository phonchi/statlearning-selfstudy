"""Lecture and discussion material for the deep-learning chapter."""
from lib import detail, proof, quiz, table


PROLOGUE = r"""
<p>一個感知器（perceptron）先算 $z=b+w^\top x$，再用階躍函數判斷
$z\ge 0$ 時輸出 1，其餘輸出 0。權重決定各個輸入往哪個方向推動預測，
偏置 $b$ 平移門檻。它和邏輯斯迴歸的分類邊界都可以是 $b+w^\top x=0$，
但感知器直接給類別，邏輯斯迴歸先給機率。</p>
<p>單個感知器只能用一道線性邊界。講義的互斥或（XOR）有兩個正例和兩個負例，
同類各站在方形的對角，一條直線無法把兩類分開。可以讓隱藏單元先各判斷一個條件，
由輸出單元再組合它們。接下來把階躍換成能用梯度訓練的激發函數，就能從資料學出這些中間特徵。</p>
<p>先用手寫數字走完一次分類、訓練和驗證，再比較影像與序列所需要的架構。
ISLP 的 Hitters、MNIST、CIFAR-100、IMDB 和 NYSE 範例可以接著練習。</p>
<p class="source-note"><a href="https://dafriedman97.github.io/mlbook/content/c3/s1/perceptron.html">感知器的決策與更新規則</a></p>
"""


CLASSIFICATION_LOSS = r"""
<h3>概似是誰的機率？</h3>
<p>以二元分類為例，網路對固定的輸入 $x_i$ 給出
$p_i=P_\theta(Y_i=1\mid X_i=x_i)$。已觀察到的 $y_i$ 是 1 時，模型給它的機率是 $p_i$；
$y_i$ 是 0 時，機率是 $1-p_i$。把資料固定、把 $\theta$ 當變數，這就是觀察到這些標籤的條件概似。</p>
$$L(\theta)=\prod_{i=1}^n p_i^{y_i}(1-p_i)^{1-y_i},\qquad
-\log L(\theta)=-\sum_i[y_i\log p_i+(1-y_i)\log(1-p_i)].$$
<p>上式的乘積假設給定各筆輸入後的反應條件獨立。最小化負對數概似，會提高模型給真實標籤的機率。
連續反應若假設獨立、等變異的常態誤差，最大化概似等同最小化平方誤差。</p>
<p>MNIST 有十類，令 $y_{im}=1$ 表示第 $i$ 筆屬於第 $m$ 類，其他九格是 0。
softmax 把十個分數 $z_{im}$ 轉成機率 $p_{im}$。一筆資料的交叉熵只取真實類別那一項，
整批損失則將每筆相加或取平均。</p>
$$p_{im}=\frac{e^{z_{im}}}{\sum_{r=0}^9 e^{z_{ir}}},\qquad
\ell_i=-\sum_{m=0}^9y_{im}\log p_{im}=-\log p_{i,y_i}.$$
<p>最後一項用 $y_i$ 表示類別索引。對 one-hot 標籤，
$\partial\ell_i/\partial z_{im}=p_{im}-y_{im}$。這個簡化讓更新方向容易解讀。
採用交叉熵的統計理由來自分類概似，也能區分兩個同樣猜錯、信心卻不同的預測。
實作時可將 logits 直接交給 PyTorch 的 <code>CrossEntropyLoss</code>。</p>
""" + proof("w11proof-likelihood", "從對數勝算推導 softmax 和交叉熵", r"""
<p>選第 0 類作基準，令 $\log(p_m/p_0)=z_m-z_0$。取指數後得 $p_m=p_0e^{z_m-z_0}$。
再用 $\sum_m p_m=1$ 整理，就得到 $p_m=e^{z_m}/\sum_r e^{z_r}$。
因此 logits 一起加同一個常數時，機率保持相同。只有兩類時，
$p_1=1/(1+e^{-(z_1-z_0)})$，也就是差值的 sigmoid。</p>
<p>給定 $x_i$，類別標籤的機率可以寫成 $\prod_m p_{im}^{y_{im}}$。
在條件獨立假設下，將各筆相乘後取負對數，便得到 $-\sum_i\sum_m y_{im}\log p_{im}$。
這也是以 one-hot 分布為目標、模型機率為預測分布的交叉熵。</p>
<p>對分數微分的結果見<a href="#w11proof-softmax-gradient">softmax 交叉熵的輸出梯度</a>。
交叉熵在真實類別機率很低時代價大，但各參數的梯度還要經過網路的連鎖律。</p>
""") + """
<p class="source-note"><a href="https://dafriedman97.github.io/mlbook/content/c7/concept.html">神經網路的分類概似</a></p>
"""


OPTIMIZATION = r"""
<p>訓練時，先依輸入算預測和損失，再算每個參數微調時會讓損失改變多少。
以單筆平方誤差為例，$R_i(\theta)=\tfrac12(y_i-f_\theta(x_i))^2$，
整體平均損失 $R=\tfrac1n\sum_iR_i$ 的梯度就是各筆梯度的平均。</p>
$$\theta^{(t+1)}=\theta^{(t)}-\eta_t\nabla R(\theta^{(t)}).$$
<p>梯度的第 $j$ 個分量是 $\partial R/\partial\theta_j$。
各分量都在同一組舊參數上計算，算完才一併更新；若一邊算一邊改，後面的偏微分便會用到不同的參數位置。
反向傳播沿計算圖反向套連鎖律，重用中間量。最佳化器再把這些梯度變成更新量。
在可微處且梯度非零時，負梯度是局部下降方向，學習率過大仍可能讓下一步的損失變高。</p>
<h3>從等高線看特徵尺度</h3>
<p>講義先用一維圖示範步長太大，再並排畫兩張等高線。較左的那張等高線橫向寬、縱向窄，
表示縱軸 $\theta_2$ 方向的曲率較大。若 $R=\tfrac12\lVert y-X\theta\rVert^2$，
固定其他參數時，沿第 $j$ 軸的曲率是 $\sum_i x_{ij}^2$。
在線性模型且特徵已中心化的條件下，這才可回推第二個特徵的尺度較大。
標準化可以改善尺度落差，特徵高度相關時等高線仍可能狹長。</p>
<h3>整批、單筆與小批次</h3>
<p>整批梯度每次用完整資料，單筆隨機梯度每次用一筆，小批次梯度下降每次用幾筆。
如果從固定訓練集均勻抽出一批，並把當下 $\theta$ 視為固定，這批梯度的期望等於完整資料梯度；
這個抽樣結論不要求原始資料是獨立同分布（i.i.d.）。
每輪洗牌後依次取用且不放回，是另一種常見安排。走到一輪中段時，下一批會受到先前抽到哪些資料影響。</p>
<p>對時間序列，先按時間安排訓練、驗證和測試，建好保留先後順序的輸入視窗。
可否打亂訓練視窗，要看模型是否跨批次延續狀態；視窗內順序和時間切分仍須遵守。
MNIST 講義例子從 60,000 筆原訓練資料留 12,000 筆作驗證，48,000 筆作擬合，
每批 128 筆，因此每輪（epoch）更新 $48{,}000/128=375$ 次。</p>
<h3>學習率、Momentum、RMSProp 和 Adam</h3>
<p>學習率決定更新步長。固定步長的軌跡容易比較，學習率排程則讓 $\eta_t$ 隨訓練進度變化。
例如後段縮小步長，可減少在低損失區域來回跳動。Momentum（動量）
用 $v_t=\beta v_{t-1}-\eta_t g_t$、$\theta_{t+1}=\theta_t+v_t$ 保留前幾步方向。
$0\le\beta\lt1$ 是常用範圍，$\beta=0$ 退回 SGD，接近 1 時舊方向衰減較慢，但仍要和學習率一起調。</p>
""" + table(["方法", "每一步如何用梯度"], [
    ["SGD", "直接用當前梯度，所有座標共用同一個學習率。"],
    ["Momentum", "累積有方向的歷史更新。同向時步伐容易累積，正負交替時會部分抵消。"],
    ["RMSProp", "以各座標的梯度平方移動平均調整步長。歷來梯度量級大的座標會縮小更新尺度。"],
    ["Adam", "同時追蹤梯度及梯度平方的移動平均，對起始值為 0 所造成的偏差做校正。"],
]) + detail("w11detail-adaptive", "比較 RMSProp 和 Adam 的更新式", r"""
<p>令 $g_t$ 為當前小批次梯度。RMSProp 的基本形式維護
$s_t=\beta_2s_{t-1}+(1-\beta_2)g_t^2$，更新量為
$-\eta_tg_t/(\sqrt{s_t}+\epsilon)$，運算逐座標進行。
Adam 另維護 $m_t=\beta_1m_{t-1}+(1-\beta_1)g_t$，
將 $m_t,s_t$ 分別除以 $1-\beta_1^t,1-\beta_2^t$ 得到 $\hat m_t,\hat s_t$，
再用 $-\eta_t\hat m_t/(\sqrt{\hat s_t}+\epsilon)$ 更新。
選擇哪一種時，用相同資料切分比較驗證表現與訓練成本。</p>
""") + """
<p class="source-note"><a href="https://cs231n.github.io/optimization-2/#chain">Stanford CS231n 的反向傳播</a> <span aria-hidden="true">｜</span>
<a href="https://distill.pub/2017/momentum/">Distill 的動量互動圖</a> <span aria-hidden="true">｜</span>
<a href="https://speech.ee.ntu.edu.tw/~tlkagk/courses/ML2020/Optimization.pdf">臺大課程的最佳化講義</a> <span aria-hidden="true">｜</span>
<a href="https://www.deepspeed.ai/tutorials/one-cycle/">One-cycle 學習率排程</a> <span aria-hidden="true">｜</span>
<a href="https://www.deeplearning.ai/ai-notes/optimization/index.html">學習率與最佳化互動練習</a></p>
"""


REGULARIZATION = r"""
<p>最小化訓練損失讓網路貼合已看過的資料。當訓練分數很好、驗證表現開始變差，
可以檢查模型容量、資料切分和正則化，再用驗證資料決定改動是否有效。</p>
<h3>權重懲罰與 dropout</h3>
<p>$L_2$ 正則化將 $\lambda\sum_{j\in J}\theta_j^2$ 加到損失上，
受懲罰座標的梯度多出 $2\lambda\theta_j$。$L_1$ 改用絕對值和，可促進稀疏。
比較不同實作時，先確認損失是加總或平均，以及哪些參數屬於 $J$。</p>
<p>Dropout 每次訓練前向傳播重新抽遮罩。設丟棄率為 $\phi$，
保留時把該激發值除以 $1-\phi$，丟棄時設成 0。
這是 inverted dropout，推論時停用遮罩，並維持原尺度。</p>
$$\tilde a=\frac{Ma}{1-\phi},\qquad M\sim\mathrm{Bernoulli}(1-\phi),\qquad
E[\tilde a\mid a]=a,\quad 0\le\phi\lt1.$$
<p>講義的「靠輸出端一至三層」指輸出層之前的隱藏層，是可試的放置方式。
常用於隱藏表示，最終類別機率照常計算。遮罩讓各批看見共享權重的不同子網路，
降低它們總依賴同一組單元的傾向。推論的完整網路可近似這些子網路的集成效果；
一個激發值的期望相等，不代表整個非線性網路的預測恰等於所有子網路的平均。
若訓練和驗證都表現差，可以檢查丟棄率是否過高。</p>
""" + detail("w11detail-dropout", "兩種 dropout 縮放方式", r"""
<p>講義也列出原始做法：訓練時把被保留的值原樣傳下去，推論時將送往下一層的貢獻乘上
$1-\phi$。兩種做法把尺度補償放在不同階段。PyTorch 的 <code>nn.Dropout</code>
採用訓練時補償，呼叫 <code>model.eval()</code> 後便停止丟棄。兩種補償各自只套一次。</p>
<p>Monte Carlo dropout 是另一種推論安排。它保留遮罩、對同一筆資料重複預測，
用多次輸出近似預測分布。這項<a href="https://arxiv.org/abs/1506.02142">選讀方法</a>
需要額外的前向計算，所得不確定性也要依任務檢查。</p>
""") + r"""
<h3>早停要看哪一條曲線？</h3>
<p>講義的 MNIST 訓練圖出自 ISLP 圖 10.18。兩幅橫軸都是 epoch，
藍線是訓練集，橘線是驗證集。左幅量交叉熵，橘線後段回升。
右幅量誤分類率，橘線後段大致持平，帶有小幅波動。</p>
<p>對話的手算例子中，真實類別是 3，模型兩次都猜成 5。它給 3 的機率分別為 0.40 和 0.01，
所以兩次誤分類都記 1，交叉熵卻分別是 $-\log(0.40)\approx0.9163$ 和 $-\log(0.01)\approx4.6052$。
如果作業在意類別機率，依驗證交叉熵選模型；若目標明訂誤分類率，則依對應的驗證指標選擇。
訓練時可保留該指標最好的 checkpoint，再按預設的等待輪數決定停下。
官方 Hitters Lab 的 <code>ErrorTracker</code> 把測試集當作監看資料來記錄曲線，
程式會跑滿設定的 50 輪。若要做早停，應另外保留驗證集來決定停止輪數。</p>
<p class="source-note"><a href="https://www.jmlr.org/papers/v15/srivastava14a.html">Dropout 原論文</a> <span aria-hidden="true">｜</span>
<a href="https://www.statlearning.com/">ISLP 第 10 章，圖 10.18</a></p>
""" + quiz("qValLoss", "交叉熵與分類錯誤",
            "驗證集的預測類別幾乎沒變，交叉熵卻上升。哪個解釋合理？",
            [(True, "一些猜錯的樣本，真實類別拿到的機率比以前低。",
              "對。交叉熵量的是模型給真實類別的機率。猜成同一個錯誤類別，代價仍可能變大。"),
             (False, "交叉熵只看猜對幾筆，應和錯誤率一起變動。",
              "錯誤率看最高機率的類別，交叉熵看真實類別的機率。兩者提供不同資訊。"),
             (False, "應改用測試集每輪選出最好的模型。",
              "選輪數是模型選擇的一部分，使用驗證集。測試集留給最後選定的模型。")])


STABILITY = r"""
<h3>梯度為什麼會消失或爆炸？</h3>
<p>對 $u=f_4(f_3(f_2(f_1(x))))$ 用連鎖律反向微分時，會乘上一路經過的導數或 Jacobian。
如果有效方向反覆被縮小，前面幾層收到的更新訊號就很弱；持續被放大時則可能出現巨大更新。
講義把它比喻成訊息傳過很多站，數學上要檢查的是這串乘積的尺度。</p>
<p>Sigmoid 的導數是 $\sigma(z)(1-\sigma(z))$，絕對值很大的 $z$ 對應接近 0 或 1 的輸出，導數趨近 0。
若初始權重的變異數相對於輸入數太大，許多加權和容易落在這些飽和區。
ReLU 在正半軸的導數為 1。若某一單元對所有目前的輸入都得到 $z\lt0$，從該單元算回來的資料梯度就是 0。
上游表示改變時仍可能重新啟動；若輸入固定且沒有其他更新作用，它便會停在這個狀態。
Leaky ReLU 在負半軸保留斜率，指數線性單元（ELU）則平滑地往負值飽和。</p>
<h3>初始化控制的是整層的尺度</h3>
<p>初始化會從一個分布抽取很多權重。若平均值是 0，標準差 $\sigma$ 決定權重通常離 0 多遠。
輸入越多，越需要控制每個權重的變異數，讓加總後的量級合理。
Xavier 初始化取 $\operatorname{Var}(W)=2/(n_{\rm in}+n_{\rm out})$，
是在近似前提下平衡前向和反向尺度的選擇。ReLU 常搭配 He 初始化的 forward fan-in 版本，
取 $\operatorname{Var}(W)=2/n_{\rm in}$。初始值只是起點，後續依資料更新。</p>
""" + proof("w11proof-initialization", "從加權和的變異數推導 Xavier 與 He 的尺度", r"""
<p>若偏置初始為 0，初始權重彼此獨立、均值為 0，且近似獨立於輸入，一個前激發值的二階動差為
$E[z^2]=\sum_j E[w_j^2]E[x_j^2]$。若輸入的二階動差接近，前向保持尺度的條件約為
$n_{\rm in}\operatorname{Var}(W)\approx1$。在激發函數近線性、反向梯度可近似同樣處理時，
反向條件約為 $n_{\rm out}\operatorname{Var}(W)\approx1$。兩者 fan 不等時無法同時精確做到，
所以 Xavier 用兩者的平均作分母。</p>
<p>若 $z$ 關於 0 對稱，$E[\operatorname{ReLU}(z)^2]=E[z^2]/2$。
這裡在比較二階動差。將前激發尺度加倍便得到 He 的 $2/n_{\rm in}$。
若改從 $[-r,r]$ 均勻抽權重，變異數為 $r^2/3$，指定變異數 $v$ 時就取 $r=\sqrt{3v}$。</p>
""") + r"""
<h3>批次正規化（Batch Normalization，BN）</h3>
<p>訓練時，對每個特徵或通道用當前批次的平均 $\mu_B$ 和變異數 $v_B$ 中心化並縮放，
再用可學的 $\gamma,\beta$ 決定傳給下一層的尺度與位置。卷積層的 BN 通常對每一通道，
同時沿批次與空間位置計算統計量。</p>
$$\mu_B=\frac1m\sum_{i=1}^m x_i,\quad
v_B=\frac1m\sum_{i=1}^m(x_i-\mu_B)^2,\quad
\hat x_i=\frac{x_i-\mu_B}{\sqrt{v_B+\epsilon}},\quad
y_i=\gamma\hat x_i+\beta.$$
<p>標準化後的批內平均為 0，變異數為 $v_B/(v_B+\epsilon)$。
同一輸入換到另一批，$\mu_B,v_B$ 可能改變，訓練時的 $\hat x_i$ 也會跟著變。
$\gamma,\beta$ 則跨批次共用，由反向傳播更新。
一般推論採用訓練中累積的移動平均與變異數；這是另外兩組統計量。
因此每個特徵有四個量，其中兩個是用梯度學習的參數。</p>
<p>BN 在一些模型幫助訓練更穩定，也可能產生正則化效果。是否再用 dropout 或權重懲罰，
以驗證結果判斷。若梯度爆炸，可用梯度裁剪限制更新前的梯度範數，
再檢查學習率、初始化和模型深度。</p>
""" + detail("w11detail-bn-eval", "移動統計量、推論與 BN 融合", r"""
<p>以講義把「舊值的比重」記作 $\rho$ 的寫法，$\mu_{\rm run}\leftarrow\rho\mu_{\rm run}+(1-\rho)\mu_B$，
變異數也會累積。PyTorch 的 <code>momentum</code> 剛好記新值比重，
而且訓練的標準化採用 $1/m$ 版本，更新 running variance 的批次估計採用 $1/(m-1)$ 版本。</p>
<p>預設推論下這些量固定。對緊接在仿射層或卷積層 $u=Wx+b$ 後的 BN，
每個輸出通道令 $a=\gamma/\sqrt{v_{\rm run}+\epsilon}$，再用</p>
$$\begin{aligned}W'&=\operatorname{diag}(a)W,\\b'&=a\odot(b-\mu_{\rm run})+\beta.\end{aligned}$$
<p>把 $W',b'$ 代回會得到 $a\odot(Wx+b-\mu_{\rm run})+\beta$，與推論 BN 相同。
卷積會逐一縮放輸出通道的濾波器。兩層之間若先經過非線性，或統計量仍隨批次而變，此式就不適用。</p>
""") + """
<p class="source-note"><a href="https://proceedings.mlr.press/v9/glorot10a.html">Glorot 與 Bengio 的初始化</a> <span aria-hidden="true">｜</span>
<a href="https://arxiv.org/abs/1502.01852">He 初始化</a> <span aria-hidden="true">｜</span>
<a href="https://www.deeplearning.ai/ai-notes/initialization/index.html">初始化互動練習</a> <span aria-hidden="true">｜</span>
<a href="https://proceedings.mlr.press/v37/ioffe15.html">BN 原論文</a> <span aria-hidden="true">｜</span>
<a href="https://docs.pytorch.org/docs/stable/generated/torch.nn.BatchNorm1d.html">PyTorch 的 BN 統計量定義</a> <span aria-hidden="true">｜</span>
<a href="https://nenadmarkus.com/p/fusing-batchnorm-and-conv/">摺疊 BN 與卷積的推導</a></p>
""" + quiz("qBnStats", "推論時的批次正規化",
            "使用預設 BN 的已訓練模型進入推論模式。一般情況下，同一筆輸入的 BN 結果取決於什麼？",
            [(True, "該輸入、訓練時累積的平均與變異數，以及學到的 γ、β。",
              "對。使用固定統計量，因此旁邊同批放哪些樣本，通常不會改變這筆的 BN 結果。"),
             (False, "推論批次重新算的平均與變異數。",
              "預設訓練模式才用當前批次的統計量。推論改用訓練時累積的量。"),
             (False, "只用 γ、β，兩組統計量都省略。",
              "推論仍有中心化和縮放，只是使用固定統計量。")])


MODEL_CHOICE = r"""
<p>深度學習特別適合可以重複利用局部模式的輸入。例如影像有邊緣和紋理，文字有詞和上下文。
多層網路可把共用的簡單模式逐層組合。單一隱藏層在適當的激發函數及足夠寬度下，
可以在緊緻集合上逼近連續函數。對某些有組合結構的函數，多層表示用較少單元就能達到相近精度。
這些是表達能力的結果，實際表現仍取決於資料、訓練和驗證。</p>
<p>若是表格資料，先用線性模型或這門課已介紹的樹狀方法當基準。
ISLP 的 Hitters 印刷表格中，線性迴歸、lasso 和神經網路的測試平均絕對誤差接近。
可用同一個切分與指標衡量較複雜的模型帶來多少改善，再考量解釋與部署的需要。</p>
<p>講義的彈性與可解釋性圖將不同方法放在兩個軸上。
橫軸是模型能調整形狀的程度，縱軸是作者對解釋難易度的粗略安排。
圖上的位置是概念示意，實際比較仍需看設定、評估資料和要回答的問題。</p>
<p><strong>過度參數化</strong>描述的是容量和資料約束的關係。參數比樣本多是常用的線索，
但要看模型是否能內插、哪一個解會被選中，以及訓練資料提供多少有效資訊。
<strong>過度擬合</strong>是學到訓練資料的偶然細節，使未見資料的表現變差。
訓練與驗證的落差是判斷線索。
即使兩個模型都把訓練誤差壓到零，測試表現仍可能不同。ISLP 用樣條示範，
插值臨界點附近的測試誤差可以先上升，再隨模型容量增加而下降。</p>
""" + detail("w11detail-model-tuning", "怎麼挑網路的寬度、深度與訓練設定？", r"""
<p>先選一個能正常訓練的基準網路，再用驗證曲線判斷瓶頸。
若訓練損失始終很高，可先檢查輸出與損失是否配對、學習率是否合適，再比較改變寬度或深度。
若訓練表現好、驗證表現停滯或變差，可以比較早停、正則化或較小的模型。
每次用同一資料切分和評估指標，記下變動了哪些設定，測試集留到最後評估。</p>
""")


CNN_CORE = r"""
<h3>從影像陣列算到特徵圖</h3>
<p>一張影像可以表示成 $H\times W\times C_{\rm in}$ 的陣列，灰階的一個通道記一個亮度值，
RGB 的三個通道分別記紅、綠、藍。影像分類預測整張圖的類別，物件偵測還要找出位置，
語意分割則對每個畫素分配類別。同一種局部紋理可能出現在不同位置，所以 CNN 用相同的濾波器逐窗掃描。</p>
<p>一個 $k_h\times k_w\times C_{\rm in}$ 濾波器在每個位置和視窗做內積，
對所有輸入通道加總，再加一個偏置。一個濾波器產生一張特徵圖，
$C_{\rm out}$ 個濾波器就產生 $C_{\rm out}$ 個輸出通道。
一般深度學習套件的「卷積」是互相關，直接用權重與視窗相乘，不翻轉濾波器。</p>
$$H_{\rm out}=\left\lfloor\frac{H+2P_h-k_h}{S_h}\right\rfloor+1,\qquad
W_{\rm out}=\left\lfloor\frac{W+2P_w-k_w}{S_w}\right\rfloor+1.$$
<p>上式假設兩側對稱補零、膨脹率為 1。$S$ 是每次移動的步長，$P$ 是單側補零數。
步長為 1、奇數濾波器且 $P=(k-1)/2$ 時，該方向的尺寸不變。
有偏置的參數量為 $(k_h k_w C_{\rm in}+1)C_{\rm out}$，與輸入影像的長寬無關。</p>
<p>參數量小仍可能需要大量記憶體。每張影像的輸出包含
$H_{\rm out}W_{\rm out}C_{\rm out}$ 個數值，訓練還要保留批次的中間結果供反向傳播使用。</p>
<p>下方 8×8 互動用 3×3 濾波器，步長為 1、無補零，輸出為 6×6。
濾波器先找出局部模式，池化再彙整附近的反應。最大池化偏重強反應，平均池化保留局部平均。
步長大於 1 時可縮小特徵圖，代價是降低位置精度。小幅平移有時不改變最大值，但跨過池化視窗邊界就可能改變輸出。</p>
<p class="source-note"><a href="https://cs231n.github.io/convolutional-networks/#conv">Stanford CS231n 卷積尺寸</a> <span aria-hidden="true">｜</span>
<a href="https://setosa.io/ev/image-kernels/">互動操作影像卷積核</a> <span aria-hidden="true">｜</span>
<a href="https://github.com/vdumoulin/conv_arithmetic">卷積步長與補零動畫</a></p>
"""


CNN_APPLICATIONS = r"""
<h3>從局部模式組成高階特徵</h3>
<p>連續堆疊卷積層會擴大有效連接範圍。若大小為 $k_\ell$ 的操作接在累積步長 $j_{\ell-1}$ 的特徵圖上，
在該軸上，理論感受野的總長度增加 $(k_\ell-1)j_{\ell-1}$ 個原圖位置。
池化加大後續位置之間在原圖的間距。ISLP 的 CIFAR-100 範例用卷積、非線性和池化逐步改變通道數及空間尺寸。</p>
""" + detail("w11detail-cnn-regularizers", "影像資料增強、Mixup 與標籤平滑", r"""
<p>保留標籤語意的翻轉、平移或裁切可增加訓練時看到的變化。Mixup 會用同一比例混合兩張影像及其標籤，
$\tilde x=\lambda x_i+(1-\lambda)x_j$、$\tilde y=\lambda y_i+(1-\lambda)y_j$。
模型學到的是混合後的軟標籤。標籤平滑只改目標機率，講義的十類例子給真實類別 0.91，
其餘各 0.01，總和為 1。交叉熵仍可對這些分布計算。驗證與測試可用固定前處理，據實報告評估方式。</p>
""") + """
<p class="source-note"><a href="https://distill.pub/2019/computing-receptive-fields/">逐層追蹤感受野</a> <span aria-hidden="true">｜</span>
<a href="https://poloclub.github.io/cnn-explainer/">CNN Explainer</a></p>
"""


RNN_REPRESENTATION = """
<h3>詞袋、詞嵌入與順序</h3>
<p>詞袋把文件變成詞的出現指標或計數。ISLP 的 IMDB 詞袋以有無出現編碼。
「狗追貓」和「貓追狗」若使用相同斷詞會有相同詞袋，但事件的主角不同。
可用相鄰的片段（n-gram）保留部分局部順序，或用詞嵌入為每個詞取出一個向量，再按順序餵進模型。</p>
<p>嵌入可以在自己的任務中一起學，也可以從預訓練的 Word2Vec、GloVe 等表示開始。
它把詞的整數索引映射到一排可學的數字，而序列模型決定怎麼使用出現順序。
ISLP 的 IMDB LSTM 例中，<code>nn.Embedding</code> 的輸出是一串 32 維向量。</p>
<p class="source-note"><a href="https://developers.google.com/machine-learning/guides/text-classification/step-3">文字向量化與 n-gram</a> <span aria-hidden="true">｜</span>
<a href="https://aclanthology.org/D14-1162/">GloVe 原論文</a></p>
"""


RNN_ARCHITECTURE = r"""
<h3>輸出的位置要配合任務</h3>
<p>序列分類可只讀最後的狀態，例如給整篇影評一個分數。逐時標記需要每一個位置都有輸出。
序列到序列（seq2seq）可由編碼器讀入來源，再由解碼器生成另一段序列，輸入與輸出長度可以不同。
雙向 RNN 同時讀正向和反向上下文，適合整段輸入都已知的任務。預測未來或逐字生成時，只能讀當下可取得的資訊。</p>
<p>展開時間後，循環權重會在反向傳播的多個步驟重複出現。
長依賴因此更容易遇到梯度消失或爆炸。長短期記憶網路（LSTM）用門控選擇要保留、寫入和讀出的狀態；
門控循環單元（GRU）也利用門控調節歷史資訊留下的比例。
兩者以較直接的更新路徑幫助長距離資訊傳遞，能否學會仍需由任務驗證。</p>
""" + detail("w11detail-rnn-stability", "序列模型的正規化、裁剪與狀態", r"""
<p>梯度裁剪可控制爆炸時的更新幅度。層正規化（Layer Normalization）通常在單一樣本的單一步驟上，
沿隱藏特徵調整尺度，因此不靠同批其他序列的長度或取值來估計統計量。
若在循環連接用 dropout，一種做法是在同一序列的各時間點共用遮罩，減少狀態每一步都受到不同擾動的機會。
一維卷積也可先從局部片段擷取序列特徵，依預測任務決定濾波器可以讀到哪些位置。</p>
<p class="source-note"><a href="https://proceedings.neurips.cc/paper_files/paper/2016/file/076a0c97d09cf1a0ec3e19c7f2529f2b-Paper.pdf">循環網路 dropout 的一種做法</a></p>
""") + """
<p class="source-note"><a href="https://distill.pub/2019/memorization-in-rnns/">用梯度圖觀察 RNN 的長短依賴</a></p>
"""


ATTENTION = r"""
<p>RNN 把歷史資訊逐步傳進狀態。注意力讓一個位置直接向可用的位置取資訊。
查詢（query）描述現在想找的內容，鍵（key）用來算匹配分數，值（value）是匹配後要加權取出的內容。
在自注意力裡，查詢、鍵和值來自同一段輸入的不同線性投影。以欄向量表示第 $i$ 個位置 $x_i$，
$q_i=W_Qx_i$、$k_i=W_Kx_i$、$v_i=W_Vx_i$。</p>
$$s_{ij}=\frac{q_i^\top k_j}{\sqrt{d_k}},\qquad
\alpha_{ij}=\frac{e^{s_{ij}}}{\sum_{r\in A_i}e^{s_{ir}}},\qquad
o_i=\sum_{j\in A_i}\alpha_{ij}v_j.$$
<p>$d_k$ 是查詢與鍵的維度，$A_i$ 是第 $i$ 個查詢可讀的位置。
先算點積，縮放後沿可讀的鍵做 softmax，再用這些和為 1 的權重混合值。
自回歸模型通常只允許讀自己和更早的位置。交叉注意力則可以讓解碼端提供查詢，
用編碼端產生的鍵和值來選取相關片段。</p>
<h3>多頭注意力到 Transformer</h3>
<p>多頭注意力用多組投影分別取資訊，再把各頭輸出串接後投影，讓模型學到不同的匹配方式。
同一輸入若換個順序，沒有位置資訊及遮罩的自注意力只會跟著重排輸出；
因此 Transformer 加入位置編碼或在注意力中利用相對位置。
完整區塊還包含逐位置的前饋網路、殘差連接與層正規化。
原始 Transformer 的解碼器使用遮罩自注意力，也對編碼器的輸出做交叉注意力。</p>
""" + proof("w11proof-attention-scale", "點積在高維時為何要縮放？", r"""
<p>若 $q_i$、$k_j$ 的分量近似獨立、均值為 0、變異數為 1，
點積是 $d_k$ 個變異數近似為 1 的乘積之和，變異數約為 $d_k$。
除以 $\sqrt{d_k}$ 可使分數的量級較穩定，避免維度一增加，softmax 就容易因分數落差過大而飽和。
實際學到的投影未必符合獨立假設，這是設計縮放項的尺度理由。</p>
""") + """
<p class="source-note"><a href="https://speech.ee.ntu.edu.tw/~hylee/ml/ml2021-course-data/self_v7.pptx">李宏毅的自注意力講義（PPTX）</a> <span aria-hidden="true">｜</span>
<a href="https://d2l.ai/chapter_attention/positional-information.html">位置資訊圖解</a> <span aria-hidden="true">｜</span>
<a href="https://arxiv.org/abs/1706.03762">Transformer 原論文</a></p>
""" + quiz("qAttention", "查詢會和哪個量比較？",
            "現在要更新位置 i 的表示。對每個允許讀取的位置 j，應該怎麼計算？",
            [(True, "用 i 的查詢和 j 的鍵算分數，把分數換成權重，再加權 j 的值。",
              "對。鍵參與匹配，值提供要帶回位置 i 的內容。"),
             (False, "直接平均允許讀取的值。",
              "均勻平均是分數全相同的特例。一般的權重依查詢和鍵的匹配而變。"),
             (False, "用 i 的值和 j 的值算分數，再加權每個 j 的鍵。",
              "標準點積注意力用查詢和鍵比對，輸出是值的加權和。")])
