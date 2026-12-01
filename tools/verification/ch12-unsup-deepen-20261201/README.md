# 第 12 章（非監督式學習）全章稽核與加深：驗證紀錄（2026-12-01）

決策與實作摘要見 `HANDOFF.md` §33。基準 HEAD：`99d3d7a`。

## 講義更新

- 課程網站 `phonchi/nsysu-math524` commit `2dd4523`：12_Unsupervised_learning（2026-12-01 版，106 頁）由 PowerPoint 匯出成 PDF 並上線。
- 新舊兩版用 PyMuPDF 逐頁比對文字：有 12 頁不同，幾乎都是空白或排版差異。
  - 唯一的實質改動在 p.47：t-SNE 更新式由 `+h` 改為 `−h`。
  - p.34、p.89 的文字層多了 PowerPoint 匯出的公式替代文字（「大寫 M 等於 1」「方程式」），畫面上看不到。
- 重跑 `tools/index_deck.py 12_Unsupervised_learning.pdf`，`deck_12.tsv` 沒有變化。

## 素材

| 路徑 | 內容 |
|---|---|
| `consult/deck12.txt` | 新版講義的 `pdftotext -layout` |
| `consult/deck12_links.tsv` | 講義的 55 個不重複內嵌連結（PyMuPDF） |
| `consult/chatgpt_msgs.txt`（不入 repo） | 使用者提供的 ChatGPT 分享對話（`chatgpt.com/share/6b0e7100-…`，標題「Cluster特徵學習方式」）。從分享頁的 `streamController.enqueue` 資料解出，依 create_time 排序並去重，共 34 個學生提問。只當作「學生會卡在哪裡」的清單 |
| `sources/*.md`、`sources/INDEX_{A,B,C}.md` | 講義連結的閱讀筆記，由三個 subagent 並行讀取（A：PCA 與補全 12 個；B：t-SNE 與流形 15 個，另加 vdM & Hinton 2008 原文；C：分群與附錄 26 個） |
| `consult/audit.md` | 主筆在三方意見回來前寫的稽核初稿 |
| `consult/ch12_before.txt`、`ch12_after_r1…r4.txt` | 各輪學生可見文字（`consult/sec_text.py` 產生） |
| `consult/old_bodies.json`（不入 repo） | 上游各層的 BODIES 快照（`tools/enrich/unsup_snapshot.py`） |

讀不到的連結，頁面一律不引用其內容：
- TDS 兩篇（p.9 的連結回 404，p.103 的連結被 Cloudflare 擋下）；
- Medium 兩篇（p.84 HDBSCAN、p.103 mean shift，皆 403）；
- twblogs（p.40，520／404）；
- CS229 `syllabus.html`（p.96，404）；
- dash-tsne（p.48，已下架，改讀 GitHub 原始碼）。

p.9 的 TDS 連結因為 `validate --net` 回 404 而從頁面移除。

**講義連結涵蓋**：最終 55 個中有 47 個出現在頁面上（改寫前是 20 個）。沒出現的 8 個都是刻意略去：

| 頁 | 連結 | 略去原因 |
|---|---|---|
| p.9 | TDS（PCA 與 t-SNE） | 404 |
| p.40 | twblogs | 520／404 |
| p.48 | dash-tsne | 已下架 |
| p.84 | Medium（HDBSCAN 中文介紹） | Cloudflare 403 |
| p.92 | prince 的 FAMD 錨點 | 錨點已失效，改連 prince 的 FAMD 文件頁 |
| p.96 | CS229 syllabus | 404，保留同學期的 notes7b |
| p.103 | Medium（mean shift） | Cloudflare 403 |
| p.103 | TDS（五種分群演算法） | Cloudflare 403 |

另有三個 http 連結（metric-learn、Arora、TensorLy）改成 https。被 Cloudflare 擋的頁面，在一般瀏覽器裡多半可以正常開啟；依第 9 章的先例，本頁沒讀到的內容不引用。

## 範圍規則（沿用第 9 章，使用者定案）

| 來源 | 可放的位置 |
|---|---|
| 講義文字、ISLP 第 12 章、課程中文 Lab | 正文 |
| 講義內嵌連結 | 範圍內，但只放收合 |
| 以上皆無 | 只放收合 |

全章既有正文都逐段稽核過，講義附錄的延伸方法一律放收合。

## 三方討論（Herdr pane；紀錄在 `~/.local/share/claude-codex-collab/herdr-runs/`）

| 審稿人 | job ID | 各輪原文 |
|---|---|---|
| Fable（Claude `claude-fable-5-2`） | `d54be52f-261a-4ce3-afe3-f7edf0a3fcf2`（pane `fable-arch-d54b`） | `consult/fable_arch.md` → `fable_review.md`（需修改）→ `fable_recheck.md`（需再修）→ `fable_recheck2.md`（**可定稿**） |
| Astra（Codex `gpt-6.2-astra`） | `bea315f1-0178-4be5-8fc3-0c1297a8310d`（pane `astra-arch-bea3`） | `consult/astra_arch.md` → `astra_review.md`（需修改）→ `astra_recheck.md`（需再修）→ `astra_recheck2.md`（需再修，剩 completion 正文 1 條）→ `astra_recheck3.md`（**可定稿**） |
| Gemini（agy `gemini-4-neon-high`） | `043aadbf-a831-405a-9804-c498ecec6960`（pane `gemini-arch-043a`） | `consult/gemini_arch.md` → `gemini_review.md`（需修改）→ `gemini_recheck.md`（**可定稿**） |

各輪的 brief：
- 架構諮詢 `consult/brief_arch.md`：只給素材，不附主筆的結論；
- 成稿審查 `consult/brief_review.md`；
- 複核 `consult/brief_recheck.md`，內含逐條處理與不採納的理由；
- 第四輪確認 `consult/brief_recheck2.md`。

三方意見綜合在 `consult/synthesis.md`：有共識或二比一多數就直接定案，這是使用者的指示。

## 撰寫方式

- **新層 `tools/enrich/unsup_deepen.py`**：掛在 `enrich_unsup.py` 最後，整節覆寫 12 節加 reference。內容分在三個模組，由三個 fork 並行撰寫：
  - `unsup_a.py`：prologue、pca、biplot、lowrank、pve、scaling；
  - `unsup_b.py`：completion、manifold，含元件 w07fx；
  - `unsup_c.py`：kmeans、hclust、density、practical、reference，含元件 w07db。
- **共用工具 `unsup_common.py`**：`grab_*`、`lab()`（第 12 章），以及 55 個講義連結的 `URL` 表。
- **組裝層的四份清單**：
  - `STALE`：不得殘留的舊句；
  - `FIXES`：上游 exercises 的更正；
  - `POST_FIXES`：沿用的上游收合，把過長的行內式改成行間式；
  - `JS_FIXES`：襪子元件的動態旁白改成依當前分群結果產生。
- **全章潤稿（speak-human-tw）**：使用者在 grill 選了「全章都潤稿」，同意直接修改，所以採「事後摘要」。範圍包括正文、收合、測驗回饋、元件旁白、詞彙卡與題庫。
  - 正文刪掉 5 處贅詞（「其實」4 處、「真正」1 處）。
  - 測驗回饋的 3 個破折號改用 `POST_FIXES`，元件旁白的 6 個破折號與 1 處「換句話說」改用 `JS_FIXES`。
  - 詞彙卡改掉 1 個破折號與 1 處「其實」。
  - 學生看得到的破折號，最後是 0 個。
- **其他**：`UNSUP_SKIP=1` 可略過新層；預覽用 `unsup_snapshot.py`＋`unsup_preview.py`，不寫 repo HTML。
- **新節 `density` 與題庫**：依 §30／§32 先手插 GEN 空殼。`manifold` 的 section 區塊手動搬到 `completion` 之後，因為 `build_page.py` 不會重排既有 section。

## 驗證

| 檔案 | 結果 |
|---|---|
| `verify/verify_unsup.py`、`verify_unsup.log` | 44 項全部 PASS，涵蓋以下各類（細目見 log） |
| ↳ PCA 與 SVD | 得分平均為 0、$\mathrm{Var}(Z_m)=\lambda_m$；式 12.11（M=1…4）；PVE 對 Lab；sklearn 的 $n-1$；$XV=UD$；Rayleigh quotient；$v_2$ 的乘數為 0；秩上限；最佳直線通過 $\bar x$；Eckart–Young；因子不唯一；randomized SVD |
| ↳ 矩陣補全 | 演算法 12.1 的目標單調不增 |
| ↳ t-SNE | SNE 的 1.11／−0.277；perplexity；梯度與中央差分相符（多乘一個 $q_{ij}$ 的寫法不符）；吸引／斥力分解需要全域 $Z$；每列正規化的 q 總和是 n；p.47 的 −h 讓 KL 下降、+h 讓 KL 上升；α 只放大吸引項 |
| ↳ 分群 | 式 12.18；K-means 單調；$S(n,K)$ 對 $K^n$；Ward 增量；襪子例 1／8 與 4／5 |
| `verify/test_w07fx.py`、`test_w07fx.log` | t-SNE 元件的 JS 與 numpy 照 p.47 的計算相符（80 步誤差 1.5e-14）；吸引加斥力等於位移；h≤5 時不觸發截斷；α 只把吸引放大 12 倍；共同比例尺下所有箭頭不超過基準 |
| `verify/verify_dbscan_widget.py`、`verify_dbscan_widget.log` | DBSCAN 元件的 JS 對 sklearn：261 組 (ε, minPts) × 2 種走訪順序，0 失敗（核心遮罩、正序時整個分割、反序時只有共享邊界點換群） |
| `verify/sim_tsne_params.py` | 選 t-SNE 元件資料參數用的模擬（見 synthesis §3） |
| `build_r8.log`、`validate_r8.log` | 建置成功；validate 0 失敗（離線）；`validate_r6.log`（`--net`）只剩其他章既有的外部連結失敗，加上兩個 Springer 的暫時性 502，重試已回 200 |
| `checks_r8.log` | reader_contract、reading_flow、teaching_scope、taiwan_wording、visual_claims、contrast 全過 |
| `check_lab_rendered.log` | 8 個失敗（model_selection 2、p2 1、resampling 5）與既有相同；第 12 章的 Lab 卡全部通過 |
| `browser_r8.log`、`browser_full_r2.log` | 第 12 章與全站 browser_check 皆 0 問題 |
| `shots.js`、`shots_r8.log`（截圖不入 repo） | 展開全部收合後，桌面 1440 與手機 390 的 mjx-merror 都是 0、沒有橫向捲動、沒有 pageerror。手機上的「超出寬度」是長公式在公式框內水平捲動（STYLE_CONTRACT §11 允許；第 9 章同為約 59 個） |

## 不採納（附理由）

- **exercises 的第三方解答連結**（Astra 架構諮詢；Fable、Gemini 成稿審查）：這段由 `tools/build_page.py` 的共用 GEN 模板為全站每一章產生，第 9 章在同一規則下也保留了。「題號都對得回課本」也出自同一個模板。是否全站一起改，交由使用者決定。
- **Q6–Q7 內在維度移到 manifold**（Astra）：學生的問題針對講義 p.7 的那排手寫「3」，所以收合留在 pca，manifold 另加連結指過去。
- **講義 p.83「DBSCAN 是 spectral clustering 的特例」放進正文**（Fable）：連結來源顯示這個說法只在 ε 圖找連通分量的特例下成立。收合已寫出準確的關係，正文不寫，也不指出講義有錯。
- **t-SNE 點色與色盲配色、箭頭在畫布邊緣超出外框**：沿用全站的色票，屬外觀問題，這次不處理。

## 講義勘誤清單（給使用者；頁面不註明）

三方與 subagent 獨立核對。新版 p.47 的更新式（−h、全域 $Z$）正確。

| 頁 | 講義寫法 | 正確寫法 |
|---|---|---|
| p.45 | $q_{ij}$ 的分母寫成 $\sum_{k\ne i}$ | 全域 $\sum_{k\ne l}(1+\|y_k-y_l\|^2)^{-1}$；每列正規化時 q 的總和是 n，不是 1 |
| p.45 | 「t 核也緩解 outlier problem」 | 2008 原論文處理離群點，靠的是 $P$ 的對稱化；t 核處理的是 crowding |
| p.46 | 「perplexity is proportional to σ」 | 隨 $\sigma_i$ 單調遞增，但不是成比例 |
| p.46 | 梯度第一行 $4\sum(p_{ij}-q_{ij})\,q_{ij}(y_i-y_j)(1+d^2)^{-1}$ | 多了一個 $q_{ij}$，應為 $4\sum(p_{ij}-q_{ij})(y_i-y_j)(1+d^2)^{-1}$（已用中央差分核對）；第二行的分解正確 |
| p.46 | $Z=\sum_{j\ne i}$ | $Z=\sum_{k\ne l}$（與 p.47 一致） |
| p.10 | first principal component「score」、loadings 組成「the principal component」 | 前者是主成分 $Z_1$，後者是負荷向量 $\phi_1$ |
| p.11 | 「eigenvalue decomposition of the covariance matrix $X$」 | 共變異數矩陣 $S=X^TX/n$ |
| p.25、p.28 | $S=X^TX/n=\sum(x_i-\bar x)(x_i-\bar x)^T/n$ | 前提是 $X$ 已逐欄置中；p.28 的 $D^2$ 需取精簡 SVD 且 $n\ge p$ |
| p.26 | Lagrangian 的「unconstrained maximization」 | Lagrange 法是找駐點；Rayleigh quotient 才是等價的無限制最大化 |
| p.32 | $x_{ij}=\sum\hat a\hat b$ | 左邊應為 $\hat x_{ij}$ |
| p.53 | 「flt-tsne」；Barnes–Hut「smaller than 3」 | FIt-SNE；Barnes–Hut 可嵌入 2 或 3 維 |
| p.60 | $C_k\cap C_{k'}=0$；集合 $\{1,\dots,n\}$ 缺大括號 | $=\emptyset$ |
| p.61–62 | $\min_{C_1,\dots,C_k}$ | 下標應為 $C_K$ |
| p.62 | 「There are $K^n$ ways…」 | ISLP 原文是 "almost $K^n$"。$K^n$ 是容許空群的有標號指派數；非空、不計編號的分割數是 Stirling 數 $S(n,K)$ |
| p.64 | 「guaranteed to decrease」 | 不會增加（指派不變時相等） |
| p.78 | Ward：「difference between the pre and post variance」 | 合併前後群內平方和的增加量 |
| p.82 | 「more than minPts」 | 至少 minPts 個（含自身），與 p.81 一致 |
| p.85 | 「Instead of taking ε and minPts」 | HDBSCAN 不需要 ε，但 `min_samples` 仍在 |
| p.92 | prince 的 FAMD 錨點 | README 已無該段落，可改連 `maxhalford.github.io/prince/famd` |
| p.96 | CS229 `syllabus.html` | 已 404，可改連 `syllabus-fall2021.html` |
| p.106 | 「ESL chapter 13」 | 選群數的討論在 ESL 第 14 章（p.94 也寫第 14 章） |
| p.14–15 | 「USAarrests」 | USArrests |
| p.34、p.89 | 文字層殘留「大寫 M 等於 1」「方程式」 | PowerPoint 匯出的公式替代文字，只影響文字搜尋與複製 |

## 已知、刻意未處理

- 本頁 490 KB，超過 300 KB 的 SIZE 建議上限；依契約 §11，不因這個警告刪除教材。
- `shared.js` 的 `HC.svg` 中，`toView`／`toData` 假設 SVG 是拉伸映射，但頁面用 `xMidYMid meet`，寬螢幕上可能有水平偏移（fork B 發現）。新的兩個元件改用 `getScreenCTM()` 避開這個問題。既有的拖曳元件（w07spin、w07dendro 等，全站共用）沒有修改，留待確認。
- 待核兩項：completion 的「課本第 11 題」（fork B 已對 ISLP 核過題號），以及 density 收合「HDBSCAN 結果比 DBSCAN 穩定」是對 Lab 圖的判讀。
