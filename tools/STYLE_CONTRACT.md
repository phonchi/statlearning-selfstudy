# 撰寫契約

由 pilot 頁 `resampling_methods.html` 凍結。寫任何一章之前先讀完這份，
寫完必須 `tools/validate.py --page <stem>` 與 `node tools/browser_check.js <stem>` 都全綠。

**唯一的參考範例：`tools/enrich/enrich_resampling.py`。** 有疑問就照它做。

---

## 0. 工作流程（一定照這個順序）

```bash
# 1) 讀來源（都在 data/source_index/，不要憑印象寫）
cat data/source_index/deck_NN.tsv        # 講義大綱 → 決定 PART 清單與順序
less data/source_index/lab_chN.md        # lab 的程式碼與實跑輸出（逐字抄用）
grep -P "^N\t" data/source_index/islp_chapters.tsv   # 該章的 PDF 頁範圍
pdftotext -f <pdf_from> -l <pdf_to> -layout ~/statslearning/ISLP_website.pdf -

# 2) 需要圖表資料就寫產生器，用 pinned 環境跑
conda run -n m524 python tools/frames/gen_<page>.py

# 3) 寫 tools/enrich/enrich_<page>.py，然後
python3 tools/enrich/enrich_<page>.py
python3 tools/inject_data.py <stem>
python3 tools/validate.py --page <stem>
node tools/browser_check.js <stem>
```

**不要手改 `.html`。** 內容寫在 `tools/enrich/enrich_<page>.py`，骨架由 `tools/build_page.py` 管。
`<!-- GEN:BEGIN … -->` 區段動了 validator 會失敗。

---

## 1. 出處紀律（grounded）

| 規則 | 為什麼 |
|---|---|
| 每個 `<h2>` 至少一個 `.sec-badge`；書籍標記顯示中文來源角色／主題與章節，可跳到同頁完整書目 | `pages.py` 保存節號，`sources.py` 統一呈現；不要在內文手加不明縮寫 |
| 每張 `.deck-extra` 一定要 `.dx-src`；顯示 notebook 連結，精確位置存 `data-lab-ch`／`data-lab-cells` | 可機器檢查，學生頁面不顯示定位編號 |
| `.expected-out` 一律 `lab_output(CH, cell)` 逐字取，**不要自己打字、不要重跑** | 本機環境與課程環境不同；notebook 裡已經是老師本人跑的結果 |
| 程式碼一律 `lab_code(CH, cell)` 取，或至少能對回某一格 | 同上 |
| 自己產生的圖表資料一定放 `FRAMES_w<NN>*`，`meta` 要有 `src` / `seed` / `versions` / `gen` | 任何數字都要能重生與 diff |
| 引用課本圖要指名（`ISLP 圖 5.2 右`），**絕不嵌原圖**（repo 不放任何圖檔） | 版權；也逼我們從資料重畫 |
| REF 區放一次 `ver_note()` | 記錄環境版本 |

`lab_output()` 找不到輸出會直接報錯——這是刻意的。該格沒存輸出就別引用它，改寫產生器自己算並在 `meta.note` 說明。

---

## 2. 命名（validator 強制）

- **`w<NN>` 前綴**：`NN` 是站內序號（`pages.py` 的 `n`，零補兩位）。頁面裡**每一個** `id`、
  每一個頂層 JS 宣告都要含這個前綴。69 個元件共用同一個全域命名空間，前綴是唯一的防撞機制。
  - 例外（不需前綴）：quiz id `q[A-Z]…`、deck-extra 錨點 `dx-…`、骨架 id
    （`fcGrid` `fcShuffle` `fcFlipAll` `fcUnflip` `bqBox` `floatNav` `top`）、section id。
  - 函式內的區域變數不必加前綴（只查第 0 欄的宣告）。
- **quiz id**：`q` + 大寫開頭的短名（`qVal` `qLoo` `qEx1`）。`lib.quiz()` 會自動產生
  `<id>Options` / `<id>Feedback` 與 `onclick`，不要自己拼。
- **deck-extra 錨點**：`<h3 id="dx-短名">`，2–5 個字元。

---

## 3. MathJax 四條鐵律

1. **LaTeX 只放靜態 HTML。任何 JS 字串裡不得出現 `$`**（validator 會抓）。
2. 寫入含數學的 `innerHTML` 之後立刻 `HC.retype(el)`。
3. `.status-banner` 的旁白**不放數學**，用 Unicode：`β̂ σ² R² ε Σ x̄ α̂ λ ρ ≈ ≤ ×`。
   這是最熱的 innerHTML 路徑，免得每次都要 retype。
4. Chart.js 的軸標籤是 canvas 繪製的，**不可能**放 LaTeX，同樣用 Unicode。

在 Python f-string 裡寫 LaTeX：`\\` 要寫成 `\\\\`，`{` `}` 要寫成 `{{` `}}`。
`\\text{{第 }} i \\text{{ 筆}}` ← 注意每個大括號都要成對加倍。

`.qa-item`（`<details>`）裡的數學靠 shared.js 的 `toggle` 委派事件在首次展開時重排，
不需要自己處理。

---

## 4. 每一節的建議順序

```
PART 內部：
  1. 1–2 段導入散文（第二人稱、直接、口語一點）
  2. info(...)          一句話重點；警告用 info(..., "warm")
  3. $$…$$              行間公式（靜態 HTML）
  4. viz(...)           只有真的需要操作或空間關係時才放；沒有教學增益就省略
  5. qa(...)            觀念釐清 Q&A（0–2 則）
  6. card(...)          .deck-extra 講義完整實作 + 預期輸出
  7. quiz(...)          三選一自測（每節至少一個）
  8. table(...)         需要時的比較表
```

**EX 區**：4 個 `quiz()`，`.quiz-label` 用 `EXERCISE n · ISLP N.4 第 m 題`，題號要真
（去 `pdftotext` 讀該章習題確認）。解答 pill 排由 `build_page.py` 產生，不要自己寫。

**重點速查與來源區**（原 REF）：只留有查閱用途的比較表、必要提醒與 `ver_note()`；不再完整重講正文。
完整書目由共用產生器放入，不必在內文重複列一次。各頁首次導讀介紹完整書名，章節標記可直接跳到書目。

**CARDS 區**：整段由 `build_page.py` 產生。你只要寫 `data/flashcards_zh/chN.json`。

---

## 5. 元件（widget）規則

- **沒有最低數量，也不以精簡為目的。**判準只有一個：操作後是否能看見文字、表格或程式輸出
  無法同樣清楚表達的機制、幾何、隨機變動或資料狀態。真正有價值的保留；純播放、固定詞條切換、
  與鄰近表格重複或只有裝飾作用的移除。
- **`.viz-panel` 的結構**：stage → `.status-banner` → `.controls-bar` → `.viz-source`。
  每個 `viz()` 必須標示 provenance：`course-data`、`book-redraw`、`simulation` 或 `illustrative`。
  `illustrative` 必須明說不是課本或實證數值；`simulation` 必須有固定種子。
- 按鈕一律用變體：`.btn .btn-play`（▶ 開始）、`.btn .btn-step`（→ 單步）、
  `.btn .btn-reset`（重置）、`.btn .btn-toggle`。
- **SVG 元件的初始化一律放在 `HC.ready()` 外面。** Chart.js 從 CDN 載不到時 `HC.ready()`
  不會執行；SVG 元件放進去會跟著死掉，就白費了單檔自足的設計。
  `HC.line/bar/scatter` 在 Chart 未載入時本來就安全地回傳 null。
- **SVG 的 `viewBox` 寬度統一用 620**（`HC.svg` 的預設）。自己 `setAttribute('viewBox', …)`
  時也要用 620——viewBox 窄而元素被拉寬，字會跟著等比放大。
- **Player 的 reset frame 要防守**。`i = -1` 之類的哨兵值不要拿去索引陣列，
  否則會畫出 `x1="NaN"`（pilot 犯過這個錯）。
- `.chart-fallback` 的文字要寫**該圖的一句話結論**，不要只寫「圖表載入失敗」——
  CDN 掛掉時教學主張還要活著。

### Chart.js 的三條硬規則（都是踩過才知道的）

1. **參考線一律用 `HC.refs(chartId, [HC.vline(...), HC.hline(...)])`。**
   Chart.js 4 的 `Config.prototype.plugins` 只有 getter 沒有 setter，所以
   `chart.config.plugins = [...]` **靜默失效**——不報錯，線也不見。
   全站八章 19 個呼叫點曾經全部無效。validator 的 FORBIDDEN 會攔下這個賦值。
   `HC.vline/hline` 的第 4 個參數 `row` 可以把靠得近的標籤往下錯開一列。
2. **顏色不要寫 `var(--x)`，要用 `HC.tok.*`。**
   canvas 不認得 CSS 變數，傳進去會靜默變成黑色（第 6 章五條準則線曾經全黑）。
   `HC.base` 現在會在建構前把顏色欄位解析掉，但仍然要寫 `HC.tok.accent2`——
   validator 會擋 `borderColor: 'var(--…)'` 這種寫法。
3. **markers 不要放進 `options.plugins.*`。** Chart.js 會對 plugin options 走一輪
   key 解析，裡面有陣列時會對數字鍵呼叫 `.startsWith` 而爆掉。`HC.refs` 把它們掛在
   `chart.$hcRef` 上，全域註冊的 plugin 不需要 options 就會啟用。

### live 還是 baked

> **數字必須跟權威來源對上 → baked；重點是機制本身 → live。**

Baked（任一成立）：(a) 要重現 ISLP／ESL／講義／lab 的圖或數字且要對到小數位；
(b) 忠實擬合需要無法用 50 行 JS 重寫的套件（glmnet 路徑、`SVC` 軟邊界、`scipy` linkage、
GAM、平滑樣條 GCV、RF、大規模 GBDT）；(c) 每 frame 超過 2000 次運算或 n > 500。

其餘一律 live。「拖動它、看它反應」這種連續互動只要有閉式解就**必須** live。
Hybrid 最好：烘焙老師的資料，即時重算上層（`w04thr` 就是這樣）。

`HC.stat` 已經有 `ols` `rss` `mean` `variance` `sd` `lcg` `normal` `pnorm` `dnorm`
`quantile` `seq`——不要重寫。隨機一律用 `HC.stat.lcg(固定種子)`，
**不要用 `Math.random()`**（頁面重載結果會變，學生對不上你的說明）。

---

## 6. 文字

- 使用自然、直接的繁體中文。先說明定義、操作、觀察或成立條件，讓學生看得出每段的用途。
- 修辭性的「不是 A，而是 B」「把它當成 A，不把它當成 B」「不只是……更是……」改為直述；也檢查拆成兩句的同類寫法。
- 移除沒有教學資訊的宣示、誇張比喻與編修歷史。數字、公式、程式與必要的邏輯否定要保留，語氣調整不能改變結論與限制。
- **講義與課本的英文敘述一律用中文轉述，不保留英文原句**（見下方「英文的去留」）。轉述要保住原句的限定詞——`typically`→「通常」、`can be`→「可以」、`need no longer be`→「不再算是」——不可以翻成絕對句。
- 全形標點 `，。：；「」（）`；`｜` 只用在 `.big-formula`；`·` 當標籤分隔。
- 術語第一次出現寫**中文（English）**，識別字放 `<code>`。
- **禁止中國用語**：軟件→軟體、函數（可）／函式（可）但同頁一致、缺省→預設、
  信息→資訊、數據（可）但偏好資料、算法→演算法、優化→最佳化／優化（統計脈絡可）、
  歸一化→正規化、標籤（可）、隊列→佇列、內存→記憶體、字符→字元、
  默認→預設、複雜度（可）、fitting 統一用「擬合」，包括「過度擬合」「欠擬合」「擬合值」；不混用其他譯名。
- Emoji 只當標籤前綴：📌 📑 📓 📖 📗 🏠 🔗 ▶ 🔀。
- 每個 quiz 的錯選項都要解釋原因，直接指出需要修正的推論或使用條件。保留題目的真偽與答案位置。

### 英文的去留

站是寫給中文讀者的。**達到一個句子或子句長度的英文敘述一律翻成中文**，
包括講義原句、課本原句、習題題幹片段，以及夾在中文句子裡的英文子句
（「講義那句 the expectation averages over …」這種寫法）。
引言框的標籤跟著改，不要留「原句」兩個字卻放中文。

**維持英文原文**：

| 類別 | 例子 |
|---|---|
| 括號裡的術語對照（首次出現寫「中文（English）」） | 迴歸函數（regression function） |
| 書名、作者、正式名稱 | `sources.py` 的 `BOOKS`、`pages.py` 的 `title_en` |
| 程式碼、lab 儲存格、`.expected-out` 的逐字輸出、直譯器錯誤訊息 | `ValueError: The truth value of a Series is ambiguous` |
| 套件／函式／參數／識別字 | `scikit-learn`、`ddof`、`FRAMES_w02bv` |
| 數學符號與 LaTeX | `\arg\max`、`E[Y \mid X = x]` |
| 詞彙卡的英文**術語**欄 | 維度詛咒（Curse of Dimensionality） |

`tools/check_english_prose.py` 會掃出讀者可見文字裡連續五個以上的英文單字。
它只報告不擋，allowlist 直接讀 `BOOKS` 與 `title_en`，不要另外手抄一份。

### 30 詞術語表（同一頁內用詞要一致）

迴歸 · 分類 · 變異數 · 標準差 · 標準誤 · 常態分佈 · 期望值 · 偏差 · 變異 ·
過度擬合 · 擬合 · 殘差 · 槓桿值 · 共線性 · 交叉驗證 · 折 · 重抽樣 · 自助法 ·
正則化 · 收縮 · 稀疏 · 調整參數 · 超參數 · 決策邊界 · 混淆矩陣 · 敏感度 ·
特異度 · 主成分 · 負荷量 · 分群 · 樣條 · 節點 · 平滑 · 集成 · 提升 · 袋外樣本

---

## 7. 尺寸與預算

| 項目 | 目標 |
|---|---|
| 單頁 | 130–240 KB（>300 KB validator 會警告） |
| PART 數 | 照 `pages.py`，不要自己增減 |
| 視覺元件 | 無固定數量；只保留有明確教學增益者 |
| `.quiz-box` | 每 PART 一個 + EX 區 4 個 |
| Q&A | 3–4 則（第 3 章 6 則） |
| `.deck-extra` | 8–12 張 |
| 詞彙卡 | 僅保留本頁涉及的統計／機器學習常用專有名詞；不設最低張數 |

---

## 8. 不要重複 pilot 犯過的錯

1. `HC.ready()` 裡放 SVG 初始化 → CDN 掛掉整組元件死掉。
2. Player 的 reset frame 用 `i = -1` 去索引陣列 → SVG 屬性 NaN。
3. SVG `viewBox` 寬度不是 620 → 字被等比放大。
4. reset 狀態顯示「第 0 折」→ 哨兵值要另外處理顯示文字。
5. `.pseudo-code` 與行間公式在窄螢幕撐爆版面 → 已在 `stats.css` 用
   `overflow-x:auto` 與 `mjx-container[display="true"]` 修掉，不要覆蓋掉。
6. `HC.initFlashcards()` 不要寫在 PAGEJS 裡——`inject_data.py` 會在資料之後呼叫。
7. **`.info-card .ic-title` 有 `text-transform:uppercase`**，會把小寫希臘字母與帶帽符號
   變形（α→Α、p̂→P̂）。側欄卡的標題不要放這些符號，放進 `.ic-row` 的內容裡沒問題。
8. **`.viz-svg .fit` 與 `.viz-svg .resid` 是 CSS 宣告，會蓋掉 SVG 的 `stroke` 呈現屬性。**
   `HC.svg` 的 `poly`/`seg` 預設 `cls` 就是 `fit`/`resid`，所以要畫多色曲線時
   必須自己傳一個 CSS 裡沒有定義的 class，否則顏色參數會被忽略。
9. **驗證不要只看「有沒有掛上」，要看截圖。** 參考線那個 bug 之所以活了八章，
   就是因為程式碼看起來對、也沒有錯誤訊息。`browser_check.js` 會存全頁截圖，
   要真的用 Read 讀過。

---

## 9. 先備入口層（`kind="prep"`）增補條款

由 pilot 頁 `p3_numpy.html`（n=16）凍結。**這一節只適用於 `pages.py` 裡 `kind="prep"` 的頁面**，
正課十一章完全不受影響。

### 9.1 Python／課前頁出處（`grounding_mode="lab"`）

課程 lab 本身就是 Python 教材——`lab_ch2.md` 的「實驗：Python 入門」（儲存格 21–176）
涵蓋 list／ndarray／索引／布林索引／字串格式化／for 迴圈，`lab_ch1.md` 涵蓋 pandas 與
seaborn 的整套用法，`lab_ch5.md`／`lab_ch6.md` 有自訂函式與預設引數。所以：

| 情況 | 做法 |
|---|---|
| 能對回 lab | `card(label, C(k), O(k), src=S(k))`，`.dx-src` 標儲存格 |
| lab 有程式碼但沒存輸出（繪圖格） | `card(..., output=None, note=…)`，`.dx-src` 照標 |
| lab 完全沒有 | **不要做成 `.deck-extra`**。改用行內 `hl()` 片段，不宣稱有實跑輸出，該節徽章掛 `<套件> 文件 · …` |

**一張卡可以併好幾格**（lab 常把一件事拆成連續幾格）。`.expected-out` 允許的形式只有兩種：
某一格的輸出，或這些格**依引用順序串接**——兩種都是逐字。`check_prep_grounding` 會逐字比對，
不符就 FAIL。不要自己打字，不要重跑。

在 enrich 腳本頂端定義三個小工具，其他先備頁照抄：

```python
CH = 2
LAB = "Ch02-statlearn-lab-zh.ipynb"
def C(*ks): return "\n".join(lab_code(CH, k) for k in ks)
def O(k):   return lab_output(CH, k)
def S(*ks): return f'<code>{LAB}</code> · 儲存格 ' + "、".join(str(k) for k in ks)
```

### 9.2 徽章

`BADGE_RE` 為先備頁追加了四個前綴，**其中第一個是可機器驗證的**：

| 徽章 | 用在哪 | 會不會被驗 |
|---|---|---|
| `課程 Lab ChN · 儲存格 k` 或 `… 儲存格 a–b` | 節標題的主要徽章 | **會**，儲存格必須真的存在於 `lab_chN.md` |
| `Python／NumPy／pandas／Matplotlib／seaborn／SciPy／statsmodels／scikit-learn／Colab／conda 文件 · …` | lab 沒有的語法點 | 否 |
| `先備 · …` | `islp_label`、EX 區徽章 | 否 |
| `AI-Stats §N`（僅內部鍵） | 顯示「參考：中文主題（第 N 章）」並連完整書目；不搬原書文字、圖與數字 | SOURCE-CLARITY 核對呈現與定位 |

引用的章號必須列在 `Page.src_labs` 裡，否則 FAIL。

### 教學精簡與難度

- 保留授課章序。課前核心自測不預設已懂模型、檢定或交叉驗證；進階案例明標延伸並連相關章節。
- 同一概念的正文、自測回饋、詞彙卡、題庫與圖旁文字必須同步修訂。
- 重複語法連回 Python 附錄；PCA 幾何、低秩近似與補值等不同角度的必要遞進應保留。
- 不以固定表格、程式碼卡或字數目標塞滿頁面；刪除無教學用途的重複內容時仍保留有效來源。

### 9.3 Page 的登記

```python
Page(n=16, stem="p3_numpy", …,
     islp=0, islp_label="先備 · NumPy 陣列", esl_label="",
     deck="", deck_pages=0, lab="", playlist="",
     kind="prep", data_key="prep_p3_numpy", src_labs=(2, 1),
     ex_links=[("🔗 官方文件", "…")],
     secs=[…])
```

- **n 只能往後加**，永遠不要在中間插頁（`w<NN>` 前綴由 n 決定）。
- `islp=0`：先備頁沒有 ISLP 章號。`data_key` 因此必填，不然詞彙卡會去撞 `ch0.json`。
- `bankquiz=False`：每節一個 quiz ＋ EX 四題已足夠，不另開題庫。
- `nav_next` 只有先備層最後一頁要填，用來接回 `introduction`。

### 9.4 元件

先備頁與正課採同一判準：不設最低數量，也不硬設每頁上限。語法、固定命令、錯誤類型與查表資訊
通常用真實 code/output 或表格更清楚；alias、slice、矩陣索引、broadcasting 等需要觀察狀態或空間
關係的題目則可以保留互動。不得為了讓每節「看起來有元件」加入播放、切換或拖曳。

其餘規則與正課完全相同，特別是這三條：SVG 初始化放在 `HC.ready()` 外面、
`viewBox` 寬度 620、隨機一律 `HC.stat.lcg(固定種子)`。

`HC.stat.normal(rand)` **回傳一個數字**，不是產生器——寫 `out.push(HC.stat.normal(rand))`，
不要 `const nrm = HC.stat.normal(rand)` 再呼叫它（pilot 犯過，browser_check 抓到）。

### 9.5 掛鉤方框

每頁至少一個 `hook(標題, 內容)`，說明「這在本站哪一章會用到」並連到正課的具體錨點。
它內部就是既有的 `.info-box.purple`，**不要為它新增 CSS**——`base.css` 被整份塞進每頁的
head GEN 區段，動它一個 byte 十一章的 sha256 全部失效。

### 9.6 文字

錯選項的回饋**不要自己開頭寫「不對」**，引擎已經會印「不對 ✗」（正解則是「正確 ✓」＋「對。」）。
其餘照 §6。

### 9.7 每頁完成的檢查

```bash
python3 tools/enrich/enrich_<page>.py
python3 tools/inject_data.py <stem>
python3 tools/build_page.py      # 十一章必須全印「無變化」
python3 tools/build_index.py
python3 tools/validate.py        # 全站 0 失敗
node tools/browser_check.js <stem>
# 然後用 Read 真的看截圖（§8.9）
```

## 10. 統計先備知識（2026-09-06）

依使用者確認新增獨立的 `group="statistics"`，與 Python 同為正課後的查閱附錄。
六頁皆為 `kind="prep", grounding_mode="concept"`；既有頁面維持預設的 `"lab"`。
六頁均在正課需要時查閱、不必先讀完；S2 計數與 S5–S6 可作延伸。全區不列入評分，無 Python 或微積分先備要求。

- 來源為 Seeing Theory 網站與 2018 年 PDF 草稿；`sources.py` 登記完整書目，
  `statistics_pages.py` 登記六頁與節次。每節另附實際網頁主題／PDF 頁碼連結。
  網站與 PDF 內容不同，不能把網頁的 CI／bootstrap 說成 PDF 的對應段落。
- 概念頁不放 `.deck-extra`、`.expected-out` 或課程 lab 執行指示；
  `.ver-note` 說明自訂算例、模型條件、模擬種子與數值核對。
  不使用既有 `ver_note()` 的 lab 文案；既有 lab 頁逐字驗證規則維持。
- 使用原創解說與算例，獨立核對公式、機率方向與成立條件。
  不複製原站程式或圖片；自訂模型標 `illustrative`，抽樣模型標 `simulation` 並固定種子。
- 每主節至少一題三選一自測，EX 四題。自測、詞彙卡、公式與圖旁解說的條件須一致。
  動態圖需區分密度與機率、單側與雙側區域、固定參數與抽樣結果；曲線區域不可越界或錯誤串接。
- 用 `python3 tools/test_statistics_contract.py` 核對來源模式隔離，
  用 `node tools/check_statistics_browser.js` 獨立核對機率、CI、Beta 與 OLS 數值／幾何，
  再跑既有全站驗證與各頁 browser check。
- 瀏覽器截圖放 `/tmp/statistics-20260906/` 並實際檢視；文字驗證結果放
  `tools/verification/statistics-20260906/`。全站所有教學視覺仍是 inline，repo 不放圖檔。


## 11. 讀者審查後的組裝檢查

- 詞彙卡 JSON 的 front/back 都是純文字，不放 `<code>`、`<b>` 或 `&lt;` 等 entity；
  rich HTML 只用在原本支援它的正文與 quiz 回饋。不要為了卡片格式直接移除共用 escape。
- 傳入 quiz/card/table 的普通 Python 字串，不需要為外層 f-string 再加一次大括號或反斜線。
  生成後須核對學生看見的語法；合併 lab 儲存格使用真正的換行分隔。
- 修改結論時，同步檢查正文、圖說／JS 狀態、Q&A、速查、詞卡與題庫；
  期望風險、有限測試誤差，以及程式實際使用的 CV 層次不可混寫。
- 只改文字可用 `tools/rebuild_content.py` 保留既有 FRAMES；刻意改數值時另走 pinned 產生器與數值驗證。


## 12. 現行教材對齊（2026-09-08；取代較早的顯示定位規則）

- 教材取自現行 `phonchi/nsysu-math524`；先同步遠端並記錄 commit、PDF/notebook hash，保留既有未提交修改。`M524_COURSE` 可指定獨立教材快照；不得回退 2025 封存來源。
- `src(...)` 可繼續傳內部 cell 定位字串，`hl.card` 統一轉成機器可讀來源屬性與現行 notebook 連結。`reader_sources.fragment` 處理來源位置，保護程式碼及已存輸出。學生文字、回饋與連結不得依賴講義頁碼或 lab cell 編號。
- 首頁、教學頁與 README 不顯示節數、圖數、題數、卡片數的介紹標語；保留實際學習元件及必要的操作進度。表格中若「儲存格」表示 notebook 操作概念，使用具體名稱（例如「執行序號」），不得與來源定位欄混用。
- 課程資料圖須依 lab 的資料範圍、前處理、估計方法、參數與圖層呈現；不可自行抽樣、改分箱平均、合併類別或省略密度／信賴區間。額外的概念互動需明確標示用途。
- 原 lab 未設 seed 的隨機圖層可固定 seed 重現同一方法；記錄差異，不宣稱隨機輸出逐像素相同。
- 數值變更須重新執行產生器。已保存的新 FRAMES 可透過 `rebuild_content.py --frames-file STEM=PATH` 組裝；不能以保留舊 FRAMES 的重建取代重新計算。
- 執行 `check_reader_contract.py`、`check_lab_rendered.py`、`test_reader_sources.py` 及原有內容／瀏覽器檢查。`check_lab_rendered.py` 使用 BeautifulSoup 核對完整呈現的程式及輸出，保留縮排。
- 驗證截圖與 log 持久保存於 `tools/verification/<本次主題>/`；此目錄的圖像是驗收證據，不受「網站視覺必須 inline」規則限制。網站本身仍不用外掛圖檔。
  唯一例外是 3D 群島面板的代表互動圖縮圖 `island/figs/<正課 stem>.webp`：由 `tools/build_island_figs.js` 從教材截取，只在點到該章時才下載；26 頁教材與離線 zip 仍然全部 inline。


## 13. 台灣教學用語（2026-09-08）

- fitting 統一使用「擬合」；動作寫「擬合模型」「重新擬合」，不省寫成「配一下」「重配」等不清楚的說法。
- likelihood 用「概似」（最大概似、對數概似、條件概似），sensitivity 用「敏感度」，sample size 用「樣本數」。
- threshold 用「門檻值」；workflow 用「操作流程／分析流程」；baked data 在讀者文字用「預先計算的資料」。
- 保留學科上的語意差別：「機率質量」不能改成「機率品質」，「水平線」不能改成「水準線」；regularization 與 normalization 不得因換詞混為一談。
- 套用 speak-human-tw 時，逐段檢查標題、正文、圖說、動態旁白、回饋與詞彙卡，並保留完整的原句／改後句／原因記錄。
- 原始 lab 程式、保存輸出、直譯器訊息及正式名稱保留原文；**講義／課本的英文敘述改用中文轉述**（§6「英文的去留」）。數字、公式、答案與運算邏輯不得因潤稿改變。
- 用 tools/check_taiwan_wording.py 阻擋已確認不採用的讀者用詞，再執行保真與生成檢查。


## 14. 導論的知識順序

- 導論以讀圖為主，不預設學生已學過類別變數編碼、對比、截距、GLM 或 bootstrap。模型例子只說明圖在比較什麼、縱軸的意思與必要限制，計算細節連到對應章節。
- 使用「信賴區間」，曲線圖可稱「逐點信賴區間」；保留它與整條曲線同時涵蓋、個別觀測預測區間的差別。
- 用「相對於平均水準的差異」解讀第四章的月份／時段係數，不將計算約束自創為導論術語。


## 15. 詞彙卡資格

- 詞彙卡只收統計或機器學習常用的專有名詞；一般描述、閱讀提示、論文標題、文章摘要、環境操作與純程式語法不列為詞彙。
- 不改名包裝非術語卡，不以張數湊內容；沒有合適名詞時使用空陣列，產生器移除詞彙卡區塊及導覽。
- 保留卡的定義也需正確，不能只憑標題通過。刪除與修訂應保留逐卡理由。


## 11. 完整自學與證明收合（2026-09-10）

- 每個講義及直接相關教材主題需有完整定義、公式與條件、可跟做的演算法或算例；出現在詞彙卡、速查表或來源徽章不等於正文已涵蓋。來源及修訂對照保存在 `tools/verification/coverage-20260910/`。
- 所有一般性證明／推導使用 `lib.proof(pid, title, body)`，輸出不帶 `open` 的 `details.qa-item.proof`，預設收合。結果、條件、直覺、演算法步驟與例題代入計算留在正文；已有完整證明應遷移而非重寫成摘要。
- proof id 沿用頁面 wNN 前綴；摘要直接寫出待證結論。沿用現有 details 的 MathJax 重排，不另加動畫或狀態系統。
- 不因 SIZE 建議警告刪掉必要教材。保留原有版型與圖表，長公式在手機上於公式區內水平捲動。
- 外部原文受阻須記錄實際錯誤與權威替代；不得把未讀原文寫成已核讀。原來源有錯時以原始教材及獨立推導核正。
- 驗收包括預設收合、Enter/Space、展開後 MathJax、桌面/手機截圖與語意內容核對；自動結構檢查不代替教材完整性判斷。


## 12. 全站閱讀層次（2026-09-10，後續使用者修訂）

- 正文採「直覺＋核心公式＋短例」，保留核心理解需要的條件、主要互動與概念自測。完整計算、長表、成套Lab及進階方法使用 `lib.detail(pid, title, body)` 預設收合；不用字數或表格列數機械判斷。
- 一個主題為一個完整單元：相關說明、公式、例子、程式、輸出、證明與計算題一起安排。既有證明仍收合，最多形成「閱讀細節→證明」兩層。正文不能引用尚未展開的上式／下圖，也不能考未提供前提的計算題。
- 已指定刪除的導論手算、中位數效率與表格合併段不恢復；導論只保留摘要統計量直覺。Ch2高維幾何細節留在收合中。
- `HC.onDetail(id, {open, close})` 管理必要的互動回呼；關閉要停播放並同步按鈕，保留當前狀態，不在再次打開時自動播放。深連結先展開祖先，再定位。
- 公式中的小於號使用 `\lt` 或HTML字元參照，避免HTML解析把數學當成標籤。不得更動Lab原始程式與輸出以消除顯示檢查；需保護code／pre範圍。
- Ch1–6的內容組裝使用 beautifulsoup4（bs4），與既有Lab渲染驗證相同；執行該組enrich前環境需能import bs4。
- `check_reading_flow.py`檢查指定刪除、細節預設狀態、層級與錨點；browser_check先測預設閱讀，再展開細節操作，不能跳過隱藏控制項。實際閱讀判斷另記錄於reading-flow驗證目錄。


## 13. 教學範圍與來源（2026-09-10，最新使用者修訂）

- 以講義實際教學為準。原公式、必要推導與直接教方法的原課程Lab保留；只列名的方法保留於收合，不循外鏈另開其他教材。統計附錄依Seeing Theory，深度學習依講義 10，搭配 ISLP Ch10 與官方 Lab。
- 不新增自訂程式、數值算例、資料或實驗。原Lab中的必要片段可以保留，原教材數字的必要解說也保留；不能只因段落有數字就刪除，需逐項核對來源。
- 非原例的數值算例及其計算題刪除，不補替代題湊數。必要概念互動圖允許示意資料，但不能當作實測排名或新增模型比較；圖的單位、軸與必要條件仍要清楚。
- 網站製作／重現／版本／generator／對值報告不放學生頁，包括收合區。內部provenance與驗證紀錄另保存。安裝頁的真實版本需求、原Lab正在教的亂數種子等仍按教學用途保留。
- 不要求每頁有程式卡、每節有固定題數或可見ver-note。空練習區以Page.show_exercises=False移除。現存程式與輸出仍由原來源核對，不放寬來源驗證。
- 使用HTML解析器整理程式卡時必須保留pre/textarea/span/div內的空白；不能以正規化後相同取代原Lab縮排／文字核對。
- 2026-10-06 使用者修訂（第 4 章後半、第 5 章）：使用者指定的概念問答可連同其數值例子嵌入正文或收合（例如 PR 曲線的 1000 負／10 正、參數量的 p=100、K=3）；講義只以圖呈現、課本只以文字描述的模擬（ISLP §4.5.2 六情境、Portfolio 真實抽樣、5000／50／100 的錯誤 CV 流程）可重建為「模擬示意」，須在頁面說明自選設定、只比較相對結果、不聲稱與書上數字相同。講義連結確認失效（HEAD 與 GET 皆 404）時不放，記錄於驗證目錄。
- 遇到確實無法判斷的來源／必要性問題先問使用者，不能以概念相關、字數或關鍵字代替判斷。已明確指定刪除的內容不得改名或折疊放回。
