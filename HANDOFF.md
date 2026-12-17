# 交接說明

這份給接手維護的人（含未來的自己）。**先讀這份，再讀 [`tools/STYLE_CONTRACT.md`](tools/STYLE_CONTRACT.md)。**

**2026-09-10 章序更新：**非監督式學習已移至支持向量機之後、深度學習補充之前；順序以 `tools/pages.py` 為準，既有 n 僅作固定元件識別碼。

**2026-09-06 定位紀錄：**目前共 26 頁。首頁順序為課前準備 → 正課 → 統計附錄 → Python 附錄；
兩組先備知識均為查閱用、選讀、不列入評分。最新位置調整見 §17；前文保留各階段記錄。

---

## 1. 現狀

十一章全部完成並上線：**https://phonchi.github.io/statlearning-selfstudy/**

2026-08 起多了一層**先備入口**（`kind="prep"`，n=12 起），給沒寫過 Python 的人先讀。
九頁全部完成，並於 2026-08-29 **重排成三區**（見 §9.1）。
它跟正課的差別、以及工具鏈為它做了哪些擴充，全部寫在 §9；撰寫規格在
[`tools/STYLE_CONTRACT.md`](tools/STYLE_CONTRACT.md) §9。

| 頁面 | ISLP | 大小 | 圖表 | SVG 元件 | 詞彙卡 | 題庫 |
|---|---|---|---|---|---|---|
| `introduction` | Ch.1 | 160 KB | 1 | 3 | 23 | — |
| `statistical_learning` | Ch.2 | 253 KB | 2 | 7 | 26 | — |
| `linear_regression` | Ch.3 | 306 KB | 2 | 7 | 32 | 5 |
| `classification` | Ch.4 | 218 KB | 2 | 5 | 28 | 6 |
| `resampling_methods` | Ch.5 | 162 KB | 5 | 3 | 23 | — |
| `model_selection` | Ch.6 | 205 KB | 6 | 4 | 27 | — |
| `unsupervised_learning` | Ch.12 | 490 KB | 3 | 8 | 40 | 8 |
| `beyond_linearity` | Ch.7 | 245 KB | 5 | 7 | 28 | — |
| `tree_based_methods` | Ch.8 | 456 KB | 2 | 10 | 40 | 8 |
| `support_vector_machines` | Ch.9 | 330 KB | 2 | 5 | 37 | 6 |
| `deep_learning` | **Ch.10 · 補充** | 210 KB | 2 | 4 | 27 | — |

合計 2.3 MB · 37 個 Chart.js 圖表 · 55 個手寫 SVG 元件 · 296 張詞彙卡 · 18 題題庫 · 約 125 個 quiz（初版數字）。
2026-11-22 重算（11 章，依 `browser_check` 計數與 `data/` 檔案）：3.7 MB · 27 個 Chart.js 圖表 · 73 個 SVG 元件 · 319 張詞彙卡 · 20 題題庫（第 3、4、8、9 章）。
2026-12-01 重算（第 12 章改寫後，同一算法）：3.76 MB · 27 個 Chart.js 圖表 · 75 個 SVG 元件 · 330 張詞彙卡 · 28 題題庫（第 3、4、8、9、12 章）。上表其他章的數字未逐一更新，以這行為準。

章節順序依**講義與使用者明確指示**：非監督式（講義12）接在支持向量機（講義09）之後，
集成學習那一週折進「樹狀方法與集成學習」。順序只由 [`tools/pages.py`](tools/pages.py) 承載。

**第 11 頁是補充章。** 本課沒有教 ISLP 第 10 章（第 10 週的 `10_GAM.md` 是 GAM，屬第 7 章），
所以那一章沒有講義 PDF、沒有中文 lab、沒有課程錄影。它的定位、出處與其他章不同，
細節見 §5.1。「補充」兩個字不是寫死在標題裡的，由 `pages.py` 的 `plain`
（`深度學習（補充）`）與 `islp_label`（`ISLP Ch.10 · 補充`）承載，
一路帶到 index 卡片、TOC、chapter-nav、footer 與 README 五處。

---

## 2. 最重要的一件事：`.html` 全部是產物

**不要手改任何 `.html`。** 它們由工具產生，`validate.py` 會用 sha256 比對 GEN 區段並報錯。

| 你要改什麼 | 改哪個檔 |
|---|---|
| 某一節的文字、公式、quiz、Q&A、程式碼卡 | `tools/enrich/enrich_<page>.py` |
| 圖表用的資料（數字） | `tools/frames/gen_<page>.py` |
| 詞彙卡、題庫 | `data/flashcards_zh/chN.json`、`data/questions_zh/chN.json`（**N 是 ISLP 章號**） |
| 章節順序、標題、徽章、prev/next、習題節號 | `tools/pages.py`（唯一真實來源） |
| 樣式 | `tools/template/stats.css`（`base.css` 是沿用的共用系統，別動） |
| 共用 JS（`HC.*`、`Player`、quiz、scroll-spy） | `tools/template/shared.js` |
| landing page 與 README 的章節表 | 不用改，`tools/build_index.py` 會算出來 |

改完一律跑這一串（改了 `pages.py` 或 `template/` 就不要加 `<stem>`，要全跑）：

```bash
cd ~/statlearning-selfstudy
python3 tools/enrich/enrich_<page>.py     # 內容 → HTML（會順便重跑該章的 frames 產生器）
python3 tools/inject_data.py <stem>       # 詞彙卡／題庫 → DATA 區段
python3 tools/build_page.py               # GEN 區段（head/nav/TOC/標題列/chapter-nav/footer/shared.js）
python3 tools/build_index.py              # index.html 與 README 章節表
python3 tools/build_island.py             # island/index.html（3D 知識群島，見 §26）
python3 tools/build_project.py            # project/index.html（期末專題指南，見 §28）
python3 tools/validate.py --net           # 20 項具名檢查
node    tools/browser_check.js            # 瀏覽器逐項
git add -A && git commit && git push      # Pages 會自動重建
```

`<stem>` 是頁面檔名去掉 `.html`；`enrich_*.py` 的檔名不一定等於 stem
（例如 `enrich_nonlin.py` → `beyond_linearity`），對照表在 `tools/pages.py`。

---

## 3. 本機依賴（不在 repo 裡，換機器要重建）

### 3.1 `m524` conda 環境 — 產生圖表資料用

版本刻意對齊課程的 `packages.txt`，數字才可重現。

```bash
conda create -n m524 python=3.11 -y
conda run -n m524 pip install numpy==1.24.4 pandas==2.3.2 scikit-learn==1.6.1 \
  scipy==1.13.1 statsmodels==0.14.2 matplotlib==3.8.4 seaborn==0.13.2 \
  ISLP==0.4.0 pygam==0.10.1
```

注意：`statsmodels` 課程環境是 0.13.2，但它在 Python 3.11 沒有 wheel，所以用 0.14.2
（本課用到的 OLS／GLM 摘要沒有差異）。`load_data('USArrests')` 與 `load_data('Heart')`
在 ISLP 0.4.0 會 `FileNotFoundError`——USArrests 要照 lab 用
`statsmodels.datasets.get_rdataset('USArrests').data`。

### 3.2 puppeteer + Chrome — 跑 `browser_check.js`

裝在 repo 外面（repo 不放 `node_modules`）：

```bash
mkdir -p ~/.cache/selfstudy-node && cd ~/.cache/selfstudy-node
npm init -y && npm i puppeteer-core
npx puppeteer browsers install chrome
```

Chrome 版本不用寫死，`browser_check.js` 會抓 `~/.cache/puppeteer/chrome` 底下最新的。
截圖會存在 `~/.cache/selfstudy-node/shots/`。

### 3.3 素材來源

`tools/paths.py` 用環境變數覆寫，預設值是：

- `M524_COURSE` → `~/nsysu-math524-2025`（講義 PDF 與中文 lab notebook）
  ：`gh repo clone phonchi/nsysu-math524-2025 ~/nsysu-math524-2025`
- `M524_BOOKS` → `~/statslearning`（`ISLP_website.pdf`、`ESLII_print12.pdf`）
- `M524_LAB_CACHE` → `~/.cache/selfstudy-labs`（官方 ISLP lab 的下載快取，只有第 10 章用，
  會自己抓，不用預先準備；見 §5.1）

還需要 `pdftotext`（poppler）。

`data/source_index/` 是這些素材抽出來的索引，**已 commit**，所以平常維護不需要重跑。
真要重建：`python3 tools/index_deck.py && python3 tools/index_book.py all && python3 tools/extract_lab.py`。

`index_book.py` 有一張 `MANUAL` 補丁表：ESL 第 11 章（Neural Networks）的 verso 頁首
只印章名、沒有「11.」前綴，自動偵測抓不到，重跑索引時整章會從 `esl_chapters.tsv` 消失。
手改 tsv 會被下一次重跑蓋掉，所以釘在程式裡。

---

## 4. 兩道品質關卡

### `tools/validate.py` — 20 項具名檢查（純 stdlib，不用裝東西）

`STRUCT` 單例區塊 · `NAV-SYNC` 三處編號與 section 順序同步 · `ANCHOR` id 唯一且錨點可解析 ·
`ORDER` cards 一定最後 · `BADGE` 每個 h2 至少一個合格徽章 · `QUIZ-TRIPLE` 三選一、
恰好一個正解、**每個選項都要有 `data-fb`** · `DATA-L` `hlLine()` 對得上 `data-l` ·
`ID-PREFIX` 每個 id 與頂層 JS 宣告都含 `w<NN>` · `GEN-REGION` sha256 比對 ·
`FORBIDDEN`（無 polyfill.io／tailwind CDN、Chart.js 必須釘 4.5.1 + SRI、無 `<img>`、
無圖檔、無 `config.plugins =` 賦值、Chart.js 顏色不可用 `var(--x)`）·
`MATHJAX`（JS 字串內無 `$`、含數學的 innerHTML 附近要有 `HC.retype`）·
`FRAMES-META` 烘焙資料要有 src/seed/versions/gen · `GROUNDING` 每張 `.deck-extra` 要有
`.dx-src`、預期輸出要能在 lab 索引裡找到 · `INDEX-SYNC` 卡片與母檔數字一致 ·
`FLASHCARD` / `BANKQUIZ` 母檔格式 · `SIZE` · `LINKS`（`--net`）·
`ISLAND-SYNC` 3D 群島產物同步、章序、相對連結、Three.js 釘版與 SRI（`--net` 時重新下載比對雜湊）。

### `tools/browser_check.js` — 真的開瀏覽器

console 無錯 · 按下每個按鈕、推每個滑桿與 select 到底 · 點每個 quiz 確認有回饋 ·
翻詞彙卡／洗牌／全部翻面 · 每個 Chart.js canvas 要真的畫出來 · 每個 SVG 元件不能是空的 ·
Q&A 展開後數學要排版 · **390×844 手機版頁面本體不得橫向滾動** ·
**攔掉 cdn.jsdelivr.net 重載**（模擬 CDN 失效）：圖表要退回 `.chart-fallback`
而手寫 SVG 元件必須仍然活著 · 全頁截圖。
`island/index.html` 另跑三種狀態（WebGL 正常／CDN 被攔／`getContext` 回傳 null）×
桌面與手機：3D 要真的畫出來、點建築開面板、鍵盤 Enter／Esc、26 個入口都可見。

> **驗證不要只看「有沒有掛上」，要看截圖。** 參考線那個 bug 之所以活了八章，
> 就是因為程式碼看起來對、console 也乾淨。用 Read 工具讀 PNG。

---

## 5. 內容出處紀律

這是這個站最重要的性質，改內容時不要破壞：

- `.deck-extra` 裡的程式碼與「預期輸出」一律用 `lab_code(CH, cell)` / `lab_output(CH, cell)`
  **逐字取自課程 lab**，並用 `.dx-src` 標儲存格編號。**絕不重跑、絕不自己打數字**——
  你的環境跟課程環境不同，而 notebook 裡已經是老師本人跑出來的結果。
  `lab_output()` 找不到輸出會直接報錯，那是刻意的。

### 5.1 補充章（`deep_learning`）的出處為什麼不一樣

本課沒有教 ISLP 第 10 章，所以 `data/source_index/` 裡沒有 `deck_10.tsv`、
也沒有中文 lab。那一章改用**課本官方的英文 lab** 當出處：
`intro-stat-learning/ISLP_labs` 的 `Ch10-deeplearning-lab.ipynb`（BSD 2-Clause），
**釘 commit `6bf6160a3dd180c6651ba06655b453e81f91dc20`**——不釘的話上游一改，
站上引用的儲存格編號就會錯位。

`tools/extract_lab.py` 的 `OFFICIAL` 表管這件事：它會把 notebook 抓到
`~/.cache/selfstudy-labs/`（**repo 不放 notebook**，那份有 600 KB 且含 base64 圖），
再用同一個 `extract()` 產生 `data/source_index/lab_ch10.md`。只有這份 `.md` 進 repo。

所以 `lab_code(10, cell)` / `lab_output(10, cell)` 照常運作，紀律一模一樣。
**這一步不能省**：沒有 `lab_ch10.md` 時 `validate.py` 的 GROUNDING 第二段會因為
`labtext` 是空字串而**整段靜默跳過，連 warn 都不會有**，`.expected-out` 等於零檢驗。

兩個衍生的差異：官方 lab 的註解是英文，所以那一章的程式碼**不翻譯**，
中文解說一律寫在卡片外面；`lib.ver_note()` 的文字寫死「逐字取自課程 lab notebook」
對這一章是假話，REF 區改成手寫的 `<p class="ver-note">`。

還有一件會咬人的事：**課本表格的數字跟官方 lab 跑出來的不一樣**
（Hitters 的 MAE 課本是 254.7／252.3／257.4，lab 是 259.7／235.7／221.8；
MNIST 錯誤率課本 1.8%，lab 3.8%），因為切分、epoch 數與套件版本都不同。
頁面上兩組都標清楚是誰的，還拿這個落差當了一則 quiz。改內容時不要把它們混著講。
- 自己算的圖表資料放在 `tools/frames/gen_*.py`，固定種子，`meta` 要有
  `src` / `seed` / `versions` / `gen`，而且產生器的 stderr 會印一行自我對照
  （例如 LOOCV degree 1 = 24.2315 對上 lab 儲存格 32 的 `np.float64(24.23151351792922)`）。
- 引用課本圖只**指名**（「ISLP 圖 5.2 右」），**絕不嵌原圖**——repo 裡完全沒有圖檔，
  每張圖都是從資料或參數重畫的。這同時解決了版權問題。

---

## 6. 已知的坑

全部寫在 [`tools/STYLE_CONTRACT.md`](tools/STYLE_CONTRACT.md) §5 與 §8，這裡只列最會咬人的四個：

1. **`chart.config.plugins = [...]` 靜默失效**（Chart.js 4 的 Config 只有 getter）。
   參考線一律用 `HC.refs(id, [HC.vline(...), HC.hline(...)])`。validator 會擋。
2. **Chart.js 顏色不能寫 `var(--x)`**，canvas 不認得，會靜默變黑。用 `HC.tok.*`。validator 會擋。
3. **SVG 元件的初始化一律放在 `HC.ready()` 外面**，否則 Chart.js 載不到時它們會跟著死。
4. **MathJax 的行間公式**要 `max-width:100%!important` **加上** `min-width:0!important`
   才不會在窄螢幕撐爆版面（它的樣式表是 runtime 注入的，而 `\tag{}` 會設 inline `min-width`）。

---

## 7. 還沒做的事

- ~~`speak-human-tw` 逐頁檢查~~ **已完成（十一頁全跑過）**。做了三件事，每一頁一個 commit：
  - **破折號密度**是全站唯一嚴重的 AI 痕跡，原本每 169–249 字就一個，
    skill 建議 300–500。降到每 274–456 字一次，語意沒動，只把不做事的破折號
    降級成逗號或句號（`——但` → `，但`、`——這` → `。這` 這一類）。
  - **`噪音` 統一成 `雜訊`**（43 處）。六個檔案原本兩種寫法混用，違反契約 §6 的「同頁一致」，
    而且統計脈絡在台灣是用雜訊。
  - 三處零星修正：`落地`→`實際導入`、`同一個算法`→`同一套演算法`、
    `（假陽率, 真陽率）`的半形逗號、`第 7 題（b)(c)` 的全半形括號混用。

  值得記下來的是**沒查到什麼**：套話（「值得注意的是」「綜上所述」）與立場真空
  （「各有優缺點」「因人而異」）**全站零命中**，中國用語掃描的命中也幾乎都是誤判
  （「演算法」含「算法」、「變數組合」含「數組」、「水平邊緣」是方向不是水準）。
  這個站的散文本來就有主張、也沒有罐頭句。以後再跑只要盯破折號密度就好。
- 題庫（`bankquiz`）目前有第 3、4、8、9、12 章。要加就寫 `data/questions_zh/chN.json`
  並在 `pages.py` 把那一章的 `bankquiz=True`。第 10 章是補充章，沒有題庫。
- `data/questions_zh/` 的題目是四選一，`.quiz-box` 的是三選一——兩套引擎不同，這是刻意的
  （題庫由 `inject_data.py` 在前端產生，不受 `QUIZ-TRIPLE` 檢查管）。

---

## 8. 相關 repo

| repo | 是什麼 |
|---|---|
| `phonchi/nsysu-math524` | 課程網站（live，Fall 2026 待更新）。`materials.md` 已連到本站 |
| `phonchi/nsysu-math524-2025` | Fall 2025 封存站。本站的「講義 PDF」與「中文 Lab」都指向這裡（凍結，連結不會爛） |
| `phonchi/ds-python-selfstudy` 等 | 同系列的自學站。本站的設計系統沿用它的 `base.css` |

**課程網站還需要老師決定的**（跟本站無關）：`course_semester` 改 Fall 2026、
`_data/hw_policy.yml` 的 elearn 課程 ID（現為 Fall 2025 的 `20328`）、新學期助教、
`_lectures/*.md` 的上課日期、要不要把 `Mid_term_2025.zip` 補進歷年期中考清單。

封存站有 3 個改不動的舊網址：`01_Introduction.pdf` 內嵌 2 個、`01-06_Recap.pdf` 內嵌 1 個
（PDF 二進位註解物件），會指向 live 站。除非重出投影片，否則接受它。


---

## 9. 先備入口層（2026-08 新增）

### 9.1 它是什麼

正課十一章預設你已經會 Python。先備入口層補的就是這一段：

**九頁全部完成，並重排成三區。**

站台現在的順序是 **課前準備 → 正課十一章 → 附錄：Python 先備知識**。
分區由 `Page.group`（`"pre"`／`"core"`／`"appendix"`）承載，
**顯示順序看的是 `PAGES` 字面值的排列，跟 `n` 無關**——重排之後 n 已經與順序脫鉤
（課前準備是 12、13、20，正課 1–11，附錄 14–19）。`group` 刻意與 `kind` 分開：
`kind="prep"` 管的是「這頁要過 `check_prep_grounding` 那層檢查」，九頁都維持不變。

區與區之間的接縫用 `nav_next`／`nav_prev` 明寫：`00c_ai_assisted → introduction`。
**正課末章刻意不接附錄**——附錄是查閱用的，不該把讀完正課的人導過去。

`p7_ai_assisted` 已改名為 `00c_ai_assisted`（舊網址會 404，站台當時上線一天）。

| n | stem | 出處 lab | 規模 |
|---|---|---|---|
| 12 | `00a_why_code`（AI 時代的資料分析學習迴圈）·**課前準備** | Ch1 | 106 KB · 0 動態元件 · 18 卡 |
| 13 | `00b_setup`（環境安裝，Colab 為主）·**課前準備** | Ch1、Ch2 | 141 KB · 6 元件 · 24 卡 |
| 14 | `p1_python_basics` | Ch2、Ch1 | 121 KB · 6 元件 · 24 卡 |
| 15 | `p2_flow_functions` | Ch2、Ch5 | 138 KB · 6 元件 · 25 卡 |
| **16** | **`p3_numpy`**（pilot，規格由它凍結） | Ch2、Ch1 | 150 KB · 7 元件 · 26 卡 |
| 17 | `p4_pandas` | Ch1、Ch2 | 138 KB · 7 元件 · 25 卡 |
| 18 | `p5_visualization` | Ch1、Ch2 | 140 KB · 7 元件 · 24 卡 |
| 19 | `p6_modeling_api`（statsmodels 與 sklearn） | Ch3、Ch5 | 139 KB · 6 元件 · 25 卡 |
| 20 | `00c_ai_assisted`（AI 輔助統計分析：從提問到驗證）·**課前準備** | Ch1、Ch5、Ch12 | 139 KB · 0 動態元件 · 3 卡（見 §29） |

一般先備頁沿用正課的元件與自測規格；`00a`、`00c` 是概念型例外，
不設動態元件下限，每主節一題 quiz、EX 三題（見 STYLE_CONTRACT 9.4）。詞彙卡只收統計術語（2026-09 起，見 `data/flashcard_exclusions.json`），張數依內容而定。

`00a` 與 `00c` 的分工：**00A 講「如何在 AI 時代完成資料分析學習迴圈」**，
AI 可參與找資料、清理、EDA、文字探勘、建模與溝通，但不能替學生跳過想法、嘗試、證據與修正；
**00C 講「如何實際執行 AI-assisted statistical workflow」**，以一個 Auto 貫穿例涵蓋分流、資料字典、
小步清理、讀圖、讀模型比較、兩種標準誤、反駁、重現性與資料安全（2026-11-04 改版，見 §29）。書籍內容只做短幅轉述，程式與輸出仍回到課程 lab。

### 9.2 工具鏈為它做了什麼（commit `494d293`）

`Page` 多了五個有預設值的欄位，既有十一章的字面值一字未動：

| 欄位 | 用途 |
|---|---|
| `kind` | `"core"`／`"prep"`。分流 EX 區、footer、cards、study-guide 四處文案 |
| `data_key` | 詞彙卡／題庫的檔名鍵。先備頁 `islp=0`，**沒有它會去撞 `ch0.json`** |
| `src_labs` | 本頁允許引用的 lab 章號。GROUNDING 對這組檔案的聯集比對 |
| `ex_links` | EX 區的 pill（官方文件），取代正課的 ISLP 解答站 |
| `nav_next` | 先備層最後一頁用來接回 `introduction` |

**`neighbours()` 也改了，這一條最容易踩。** 舊版是 `BY_N.get(n±1)`，只要註冊 n=12，
`deep_learning`（n=11）就會長出「下一章」，它的 `chapternav` GEN 區段 sha256 立刻改變。
現在是「同 `kind` 依 `n` 排序取前後」——正課 n=1–11 連續，輸出與舊版逐 byte 相同。

`validate.py` 這邊：`BADGE_RE` 追加四個前綴、GROUNDING 的來源改成聯集、
**來源索引不存在從「靜默跳過」改成 `fail()`**（§5.1 警告過的那個坑，順手填了），
另加 `check_prep_grounding()`——fail 等級，整段被 `kind=="prep"` 包住，正課一行都不會執行。

### 9.3 出處：先備頁不需要新來源

課程 lab 本身就是 Python 教材。`lab_ch2.md` 儲存格 21–176 那一整段標題就叫
「實驗：Python 入門」，涵蓋 list／ndarray／索引與子矩陣／布林索引／字串格式化／for 迴圈；
`lab_ch1.md` 的 181 格是完整的 pandas 與 seaborn 用法。所以先備頁照樣走
`lab_code()`／`lab_output()` 逐字引用，**不新建任何外部來源**。

這也順便解掉了授權問題：規劃時參考的
`gedeck/ai-assisted-statistics-for-data-scientists` 是 **GPL-3.0**，
它的 notebook 程式碼一行都不能進這個 repo。參考書
《AI-Assisted Statistics for Data Scientists》(O'Reilly 2026) 只提供概念與章節架構，
用 `AI-Stats §N` 徽章指名，不搬文字、圖與數字。書的 PDF 放 `~/statslearning/`，
`.gitignore` 已擋 `*.pdf`，`check_repo` 也會擋。

`check_prep_grounding` 對 `.dx-src` 的要求比正課硬：儲存格必須真的存在於該 `lab_chN.md`、
`.expected-out` 必須**逐字等於**該格輸出（或所引數格依序串接）、一頁至少一張 lab 引用卡、
`課程 Lab ChN · 儲存格 k` 徽章所指的儲存格也要存在。

### 9.4 index 與 README

`build_index.py` 把 core 與 prep 拆成兩區，先備區折在正課下方。
**一頁 prep 都沒有時整區不輸出**，所以 Phase 0 那次 commit 的 `index.html` 與舊版逐 byte 相同。

### 9.5 寫下一頁的時候

先讀 `tools/STYLE_CONTRACT.md` §9，再抄 `tools/enrich/enrich_p3_numpy.py` 的骨架
（頂端那三個小工具 `C()`／`O()`／`S()` 直接照抄，只換 `CH` 與 `LAB`）。
**n 只能往後加**，中間插頁會讓 `w<NN>` 前綴整批位移。

### 9.6 實作過程中被工具鏈擋下來的四件事

這四個都是真的錯，記下來給下一個人：

1. **併格卡的輸出寫成字面 `\n`**（p3，18 處）→ `GROUNDING-PREP` 的逐字比對擋下。
   順手把該檢查放寬成「某一格的輸出，或這些格依引用順序串接」，兩種都仍是逐字。
2. **`build_index` 的 prep 區塊 f-string 用了雙大括號**，先備卡片整區沒輸出 → `INDEX-SYNC` 擋下。
3. **`ID-PREFIX` 是區分大小寫的**（00a）：`W12_TRUTH` 這種全大寫常數不算含有 `w12`，
   要寫成 `w12Truth`。
4. **`HC.stat.normal(rand)` 回傳的是一個數字，不是產生器**（p3）→ `browser_check` 抓到 pageerror。

另外有一次流程失誤值得記：**p1 與 p2 是同一次註冊的**，所以 commit `a2be187` 只有 p1 有內容時，
`validate` 會因為 p2 還是空骨架而報 1 個失敗。§9.5 說的「只註冊正在寫的頁」是對的，照做。

已知還沒做的：`p3_numpy` 的廣播元件在 stage 上緣留白偏多（不影響閱讀，沒動）。
`p1`／`p2`／`00a`／`00b` 沒有 Chart.js 圖表（純機制頁，契約 §9.4 允許 0–2 個）。

---

## 10. 2026-08-29 全站視覺稽核

完整決策見 `tools/VISUAL_AUDIT.md`。本輪不設定「每頁應有幾張圖」，也不以總數愈少愈好；
判準改成視覺是否真的呈現幾何、隨機變動、資料狀態或參數效果。正文視覺區塊由 125 組降為
106 組，主要移除 00B 重複導覽、假量化方法地圖、重複 ROC/KNN 圖與固定折分播放器。

每個 `viz()` 現在必須帶 `provenance=(kind, detail)`，kind 只能是 `course-data`、
`book-redraw`、`simulation`、`illustrative`；HTML 會顯示 `.viz-source`，`validate.py`
以 `VIZ-PROVENANCE` 檢查數量與類型。講義／ISLP／ESL 是概念黃金標準，lab 是精確數字來源；
合成與自訂資料必須讓學生一眼看出不是課本實證。

高風險修正包括：不可縮減誤差改用獨立 test 網格；LDA/QDA 固定同一資料比較；bootstrap
統一使用 Portfolio α；Lasso geometry 改解析/KKT 解；P5 改 canonical Anscombe；截斷軸與
boxplot 共用同一資料；P6 刪除虛構 leakage MSE；RBF 分開 γ/C；刪除合成 OVO 7% 與手寫
情感規則假 RNN；permutation importance 改報測試 R² decrease mean±SD。

除一般驗證外，必跑：

```bash
python3 tools/check_visual_claims.py
python3 tools/validate.py --net
node tools/browser_check.js
```

---

## 11. 2026-09-05 教學與來源修訂

完整決策與驗證記錄見 [`tools/TEACHING_AUDIT.md`](tools/TEACHING_AUDIT.md)。
三區與授課章序保留；修正正文、自測、詞彙卡與題庫的錯誤通則，精簡 00A／00C 重複清單，
補齊 00B 起步路徑與 P2 前置概念。既有 lab 引用與烘焙數值保留。

`tools/sources.py` 將 `pages.py` 內部書籍鍵轉成中文來源標記，提供同頁完整書目與定位。
來源書名在導讀首次介紹，`AI-Stats §N` 不再直接顯示給學生。
`validate.py` 新增 SOURCE-CLARITY 與跨頁錨點檢查；更新書目後需重跑 `build_page.py`。

**期中使用電腦教室電腦。** 學生本機練習建議以 `pages.CLASSROOM_PACKAGES` 指向的
現行課程版本清單對齊教室。2026-09-05 清單中的 Python 為 3.9.13、statsmodels 為 0.13.2、
Matplotlib 為 3.5.2；清單若更新，需核對 00B 的日期、版本表、安裝範例與詞彙卡。
`pages.ENV_NOTE` 是本站既有圖表的歷史生成環境，不是考前安裝版本依據，不要為了更新教室版本改掉它。

## 12. 第一章改為「統計學習導論與 EDA」

決策與驗證見 [`tools/INTRO_EDA_AUDIT.md`](tools/INTRO_EDA_AUDIT.md)。正文按新版講義重排為
新聞、領域分工、基本學習問題、推薦系統、十個想法、EDA、資料集與後續入口。
資料總表完整 22 筆、五欄，6 合成／16 真實；Advertising 依使用者確認列合成。

第一章講義依使用者指示同步至現行課程 repo，連結使用 main 分支，按鈕不加版本標註。
`Page.deck_url/deck_label/deck_note` 支援單頁來源版本，
`legacy_anchors` 保留重排後的舊書籤，`page_css` 僅供本章表格與圖形閱讀版面。

正文與自測在 `enrich_intro.py`；總表在 `intro_catalog.py`；五組九張 SVG 在 `intro_visuals.py`。
圖形資料由 `gen_intro.py` 重算，`frames()` 使用既有 m524 環境，主 enrich 用系統 python3。
沒有重跑或改寫保存的 lab 輸出。不要把 N/P 總表、模型 p、索引欄與圖形矩陣欄數混為一談。

## 13. P5 補入 Seaborn 函式分類（講義第 29 頁）

`p5_visualization.html#w18seaborn` 以三欄分類卡呈現關係、分布、類別家族，以及 Figure-level／Axes-level。
手機改為單欄排列；第一章 EDA 段落直接連到此處。另整理 jointplot／pairplot、迴歸圖與矩陣圖。
修正以名稱結尾判斷層級、Figure-level 直接回傳 Figure 等說法，說明 kind 與 row／col 分工及 rug=True。
新增兩題自測與四張詞彙卡（P5 共 28 張）。

依據：01 講義 p.29 與 Seaborn 0.13.2 官方 function_overview／API 文件。
驗證記錄在 `tools/verification/seaborn-map-20260905/`：全站結構通過、P5 瀏覽器與新題回饋通過，
139 個外部連結零失敗（2 個既有 Colab HEAD 405 警告）。以少量自訂資料核對 API 控制層級，未重跑課程 lab。

## 14. 全站 speak-human-tw 改寫

詳見 [`tools/HUMANIZE_AUDIT.md`](tools/HUMANIZE_AUDIT.md)。已同步處理 20 頁教材、首頁、
標題、圖說、旁白、自測、詞卡與題庫，完整原句／改後句／原因在 `tools/verification/humanize-20260905/`。

新聞以統計學習的應用能力帶出共同基礎。後續撰寫直接說明定義、操作與證據，避免再次加入
修辭性否定對比、維護歷史與誇大比喻。邏輯否定、公式及資料來源界線保持清楚。
本輪保留 b93f4be 的 FRAMES 物件，沒有重算資料；所有新文案仍以 enrich／pages／data 母檔為準。

## 15. Seeing Theory 統計先備六頁（2026-09-06）

首頁順序為 **課前準備 → 統計先備知識 → 正課 → Python 附錄**。
S1 機率、S2 條件機率、S3 分布、S4 推論為核心查閱路徑；S2 計數與 S5 貝氏、S6 迴歸選讀。
全區選讀、不列入評分，不需要 Python 或微積分基礎。課前準備仍可直接進正課，六個統計頁也各有捷徑。

`tools/statistics_pages.py` 由 `pages.py` 在正課前加入六頁，保留既有 n=1–20，新增 n=21–26。
各頁母檔為 `tools/enrich/enrich_s1_probability.py` 至 `enrich_s6_regression.py`，
詞彙卡在 `data/flashcards_zh/stats_s*.json`。共用來源由 `tools/sources.py` 處理。

`Page.grounding_mode` 預設 `lab`，僅新概念頁明設 `concept`，不再強制課程 lab 卡。
新的 `GROUNDING-CONCEPT` 檢查逐節來源與自測、PDF 頁碼、四題 EX、來源註記，並拒絕未核對的程式輸出卡。
原有 `GROUNDING-PREP` 仍會核對既有先備頁的每個 lab 儲存格。
首頁 INDEX-SYNC 已限定真實 `.ch-card`，不會把「直接進正課」捷徑當作章節卡。

六頁的生成：

```bash
python3 tools/build_page.py
for script in tools/enrich/enrich_s[1-6]_*.py; do python3 "$script"; done
python3 tools/inject_data.py
python3 tools/build_page.py
python3 tools/build_index.py
python3 tools/test_statistics_contract.py
python3 tools/check_visual_claims.py
python3 tools/validate.py --net
node tools/check_statistics_browser.js
SHOT_DIR=/tmp/statistics-20260906/all node tools/browser_check.js s1_probability s2_conditional s3_distributions s4_inference s5_bayesian s6_regression
```

教學與來源決策見 `tools/STATISTICS_PREREQUISITES.md`，驗證文字紀錄在
`tools/verification/statistics-20260906/`。截圖依 inline-only 契約放 `/tmp/statistics-20260906/`。
六頁初稿先完成本機驗證；後續讀者審查修訂與發布方式見 §16。


## 16. 全站獨立讀者修訂（2026-09-06）

審查快照在 `tools/READER_AUDIT.md`，F01–F20、S01–S05 的修正與驗證在
`tools/READER_FIXES.md`。保留四區與授課順序，統一正文／回饋／速查／詞卡的條件，
修正 P1 字串與 PCA 步驟，說清 CV 示範的內外層界線。來源索引、42 個 FRAMES、187 份保存輸出保持原樣。

詞彙卡母檔現在一律是純文字，`validate.py` 會攔截格式標籤與 entity；`shared.js` 仍維持 escape。
來源類型標籤的白字修正已放入共用 stats.css。全站 browser check 新增詞卡實際文字與 MathJax error 檢查。

文字修訂可用 `python3 tools/rebuild_content.py [stem ...]` 重用現有 FRAMES；
若改圖表數字，仍須跑一般 enrich／frames 產生流程。新 regression suite 是 `tools/test_reader_fixes.py`，
詳細執行環境見修正紀錄。所有輸出由母檔生成，仍不可手改 HTML。

本次依使用者要求將統計先備六頁與讀者修正一併提交至 main 並推送；GitHub Pages 由 main 根目錄建置。


## 17. 統計先備移至附錄（2026-09-06）

依使用者指示，統計先備與 Python 採相同的查閱附錄定位。首頁順序改為
課前準備 → 正課十一章 → 附錄：統計先備知識 → 附錄：Python 先備知識。
移除首頁的統計「核心路徑」宣示與 S1–S4 對應徽章；頁面提示正課需要時查閱、不必先讀完。
S6 頁尾與 P6 相同，不再把正課導論標成「下一章」；正課回補連結仍保留。
頁面網址、n 編號、正文、自測與數值資料保持原樣，位置由 pages.py 與 build_index.py 生成。

---

## 18. 第 2 章補上迴歸函數與維度詛咒兩節（2026-09-10）

使用者指出講義 02 的 p.10–15 是重點，但自學站只用兩三句話帶過。這一輪把它拆成兩個新的小節，
夾在既有的「兩種誤差」與「參數式與非參數式」之間，`pages.py` 的節表是唯一真實來源：

| 節 | id | 徽章 | 內容 |
|---|---|---|---|
| PART 02 | `regfunc` | ISLP §2.1｜講義 02 · p.10–12 | 迴歸函數 f(x) = E(Y \| X = x)、最佳性的完整證明、資料點夠／不夠、最近鄰平均 |
| PART 03 | `curse` | ESL §2.5｜講義 02 · p.13–15 | 每軸覆蓋比例 0.1^(1/p)、講義 p.15 的球／超立方體體積比表、Γ 公式與 10% 鄰域所需半徑 |

同時「兩種誤差」那一節補上講義 p.11 的**條件版本**與完整推導；原本濃縮在該節的最近鄰與
維度詛咒段落移到新節，該節徽章改成「講義 02 · p.11」。

- 兩段推導都放在 `<details class="qa-item">`（`lib.qa()`）裡，預設收合，展開時由 shared.js 重排數學。
  推導的 LaTeX 用 module 層的 raw string（`IRR_PROOF`、`REG_PROOF`）寫，不塞進 f-string，
  才不用把每個大括號加倍。
- 新元件：`w02nbr`（鄰域平均，固定種子 200 筆，live）與 `w02cur`（球／超立方體 SVG ＋ Chart.js 曲線，
  講義 p.15 閉式解即時計算，含 Lanczos 的 `w02lgamma`）。SVG 的 setup／draw 在 `HC.ready()` 外面，
  Chart.js 的 `w02curChartDraw()` 在裡面。
- **新增 section 時 `build_page.py` 不會自己長出 `<section>`**（它只重繪既有 GEN 區段，
  只有 `cards` 會自動補）。作法是先改 `pages.py`，再用 `build_page` 的 `gen()`／`sec_head()`／
  `stub_body()` 產生骨架插到目標 section 前面，然後照常跑 `build_page.py` 重編號。
### 18.1 另外兩條收合證明（同日追加）

使用者接著指名講義 02 另外兩處只寫結論、沒有推導的地方，一樣用 `<details>` 補上：

| 位置 | 出處 | 內容 |
|---|---|---|
| PART 06 `mse` | 講義 p.27 最後一行 | 測試誤差在期望上不低於訓練誤差：以 `R(f*)` 夾在中間的兩條不等式，外加樂觀程度 `ω = (2/n)ΣCov(ŷᵢ, yᵢ) = 2dσ²/n`（第 6 章 Cp／AIC 的來源） |
| PART 07 `biasvar` | 講義 p.28「Proof of the decomposition」 | 偏差–變異拆解：兩層隨機（`Tr` 與 `ε₀`）分清楚，湊 `ε₀` → 交叉項歸零 → 再對 `m = E[f̂(x₀)]` 加減一次 |
| PART 08 `bayes` | 講義 p.32、34 | Bayes 分類器在 0–1 損失下最佳：條件風險 `1 − p_c(x)` → 逐點取 argmax → 全期望公式推到全域；附損失／最佳解對照表與「Bayes 決策理論 ≠ 貝氏統計」的說明 |

`biasvar` 那條特別交代它與 PART 01 推導的關係：P01 把 `f̂` 固定，這裡把 `Tr` 的隨機性也放進來，
所以可縮減那一塊才會再裂成偏差² 與變異。兩條證明的 LaTeX 同樣用 module 層 raw string
（`MSE_PROOF`、`BV_PROOF`）承載。

- 驗收：`validate.py --net` 0 失敗（3 個是既有的檔案大小警告）、
  `browser_check.js statistical_learning` 0 問題（2 圖表 · 7 SVG · 10 按鈕 · 26 詞彙卡），
  並逐節看過截圖確認兩個推導盒展開後的數學與新元件的數值。

### 18.2 分類的耐維度補充，以及 Codex 全章數學複查（2026-09-10）

先補上講義 p.33 的「分類比較耐得住維度」：在 `bayes` 節的 KNN 公式之後加一個收合盒
（`CLS_ROBUST`），內容是兩類的等式 `R(Ĉ) − R(C*) = E[|2η(X) − 1| · I(Ĉ ≠ C*)]`、
由它得到的 plug-in 界 `R(Ĉ) − R(C*) ≤ 2E|η̂ − η|`，以及這條界是單向的意義；
並說明它仍然 breaks down（邊界薄殼變厚、要機率本身時沒有保護）。

接著用 `claude-codex-collab` 請 Codex 唯讀複查**整章**的數學與數值
（job `0aa550f0-9edf-48dd-b568-e9d39d6a0a91`，`--target codex`，read-only）。
Codex 重算了維度詛咒的每一格、模擬與 KNN 的每個引用數字、以及 lab 的輸出，
確認五條證明的主要代數步驟與所有幾何／模擬數字**無誤**，但指出前提與敘述上的問題。
已採納並修正的（逐項核實過，不是照單全收）：

| 主題 | 改法 |
|---|---|
| `MSE_PROOF` optimism | 條件在訓練輸入 `X` 上，`ω(X) = (2/n)ΣCov(ŷᵢ, yᵢ | X)`；線性平滑器 `ω = 2σ²tr(S)/n`，說明 `d` 要用 `tr(S)`、這是 in-sample 樂觀程度、BIC 不由此推出 |
| `MSE_PROOF` 前提 | 標題與設定改成「模型類事先固定 ＋ 精確 ERM」，並給出 `f̂ ≡ −y₁` 這個反例說明「看過資料才決定」不夠 |
| `BV_PROOF` 前提 | `E[ε|X] = 0`、`Var(ε|X) = σ²` 的條件版本，並註明異變異時要讀成 `Var(Y|X = x₀)` |
| `regfunc` 資料點夠 | 樣本平均是**估計**，`E[(Y_new − ȳ_m)²|x] = τ² + τ²/m`，`m → ∞` 才收斂 |
| `curse` | 固定比例是講義的示範不是必然（`m → ∞` 而 `m/n → 0` 可行）；`R > 1` 之後整球體積 ≠ 落在立方體內的體積（p = 6 實際覆蓋 9.9985%）；`p = 20` 的 `2.5 × 10⁻⁸` 補上單位；兩曲線交叉不是理論門檻，並補上均勻分布與超立方體鄰域的前提 |
| `irreducible` | 加變數後方向寫反 → 改成 `E[Var(Y|X, Z)] ≤ E[Var(Y|X)]`；相關係數的缺口不是不可縮減誤差 |
| ESL 式 7.10 | 補上固定訓練輸入的條件；偏差對 `k` 不保證單調 |
| `w02flexDraw` | df = 25 的狀態文字原本寫「測試 MSE 最大」，實際 df = 2 才最大（3.260 vs 1.495）——真的講錯，已改 |
| quiz／敘述 | `qIrr` 87% → 87.5%；`qKnn` 不再說「跟不可縮減無關」；`qEx3` 的 U 型改成典型形狀；「什麼都沒學到」「它大於 0」「無法分開估」「60.9 當基準線」都收緊 |
| `gen_statlearn.py` | `assert min(ktest) >= bayes_err` 是不成立的普遍斷言（`bayes_err` 本身是 MC 估計），改成本種子下的容差檢查；巢狀保證的註解只保留訓練 MSE |
| `reference` 表 | 二次四捨五入 3.433／0.788／1.046 → 3.432／0.787／1.047 |

**沒改的**：`K` 在 Bayes 證明是類別數、在 KNN 是鄰居數（各處都有局部定義，不算錯）；
Codex 建議把類別數改記成 `C`，但那會跟講義與 ISLP 的符號不一致。

驗收：`validate.py --net` 0 失敗、`browser_check.js statistical_learning` 0 問題，
`bayes` 節截圖逐條看過。Codex 的完整回覆存於
`~/.local/share/claude-codex-collab/runs/0aa550f0-9edf-48dd-b568-e9d39d6a0a91`。

---

## 19. 全站英文原句改寫成中文（2026-09-10）

使用者要求「這類的文字請全面掃過都翻成中文，不要留英文」，指的是像
`the Bayes classifier has the smallest error (in the population)` 這種從講義或課本
抄下來的**整句英文**。範圍是全站加 `data/`。

實際掃出來 **25 處，集中在 5 支 enrich**：`enrich_statlearn.py` 13、`enrich_trees.py` 6、
`enrich_nonlin.py` 3、`enrich_svm.py` 2、`enrich_resampling.py` 1。
其餘 21 支 enrich、`tools/*.py` 與**全部 `data/**.json` 都沒有整句英文**——
詞彙卡裡的英文都是術語欄（`Curse of Dimensionality` 這種），依約定保留。

- 翻譯時保住原句的限定詞：`typically`→「通常」、`can be`→「可以照用」、
  `need no longer be local`→「不再算是局部的」。上一輪才依 Codex 複查把絕對化用語收緊過，
  翻譯不能把它們翻回絕對句。
- 引言框標題一併改掉：`info("講義第 27 頁的原句", …)` → `info("講義第 27 頁怎麼說", …)`，
  句子已經是中文了，再叫「原句」會誤導。
- **重生用 `tools/rebuild_content.py`，不是各章的 `enrich_*.py`**。它從 enrich 來源重生
  正文與頁面 JS，但逐字保留既有的 baked `FRAMES`——純文字改動就該走這條，
  既不必為 12 支產生器重跑 conda `m524`，也保證圖表數字一個都不會動。
  驗收時 `git diff -- '*.html' | grep -c '^[+-]const FRAMES_'` 必須是 **0**。

新增 `tools/check_english_prose.py`（**只報告、不 raise、沒併進 `validate.py`**）：
沿用 `check_reader_contract.Visible`（它已跳過 `<script>`／`<style>`／`<pre>`／`<code>`）、
`validate.js_strings` 與 `check_taiwan_wording` 取詞彙卡的作法，掃出讀者可見文字裡
**連續 5 個以上的英文單字**。兩個設計重點：括號內的英文一律當術語對照跳過
（`（regression function）` 這種），allowlist 直接讀 `sources.BOOKS` 與 `pages.title_en`，
不手抄會過期的副本。

驗收：改版前的 `statistical_learning.html` 用這支腳本抓到 **13 處**，改版後全站 **0 處**；
`validate.py --net` 0 失敗、`check_taiwan_wording.py` PASS、
`browser_check.js` 對五頁 0 問題。契約條文見 `tools/STYLE_CONTRACT.md` §6「英文的去留」。

## 20. 第 3 章依講義 03 重整：LINE 前移、推導補齊、因果與區間釐清、診斷工具箱（2026-09-22）

使用者看完 `linear_regression.html` 後提出九點加兩則插話，核心是「照講義循序漸進」。
決策（grill 確認）：因果段改成**中介為主、混淆作對照**；LINE 移到 P01 開頭可見；
兩個新的概念互動圖都加；診斷工具**嚴格只講講義工具**，其餘收合；工具一律「中文（標準英文名）」。

| 節 | 改動 | 新 id |
|---|---|---|
| P01 `slr` | 開頭改為講義 p.4 的模型與 LINE 四假設，附「哪個結果需要哪個假設」表；新可見小節「斜率是個別資料點斜率的加權平均」（$\hat\beta_1=\sum w_is_i$、$h_i=1/n+w_i$ 預告）與「尺度與標準化不改變擬合值」 | `w03proofScale` |
| P02 `inference` | 命名抽樣分布並接到 `w03samp` 直方圖；可見寫出 $\hat\beta_1=\sum c_iy_i$ 與 $\sum c_i=0$、$\sum c_ix_i=1$ → SE；常態→t→區間收合；散文中 `β̂₁` 等 Unicode 組合字元改為 MathJax（修正顯示異常）；刪除 LINE Q&A；新可見小節「信賴區間與預測區間：兩個問題、兩種寬度」含講義兩式、教材數字與 CI／PI 帶元件；徽章加 `3.2.2`、`p.23–24` | `w03-detail-normal-ci`、`w03band*` |
| P04 `mlr` | newspaper Q&A 重寫：中介結構（newspaper→radio→sales）為主，共同原因的混淆結構作對照，兩張靜態 SVG DAG，明講迴歸分不出兩者；附 causeweb 漫畫連結 | `w03dagArrowMed`、`w03dagArrowConf` |
| P06 `problems` | 開頭「LINE 失效會壞掉什麼」；六問題表改五欄（工具標準名／為什麼看得到／講義處理）；新可見小節「診斷圖的橫軸為什麼是 ŷ」含三軸洗牌元件與既有 `w03proofResidualAxes`；逐工具小節：殘差圖、殘差對觀測順序圖、學生化殘差圖、槓桿＋Cook's distance（講義 p.47 公式）＋影響圖、相關矩陣＋VIF；Q-Q、scale-location、Durbin–Watson、WLS、穩健 SE 移入收合；講義 StackExchange／Wikipedia 補充連結 | `w03axis*`、`w03-detail-extra-diagnostics` |
| `reference` | 公式速查加加權平均、線性組合、CI／PI、Cook's distance；六問題速查改標準名 | — |

其他檔案：`reading_flow_ch1_6.py` 的 `GROUPS[3]['problems']` 移除 `residual-geometry`（改可見），
`BRIDGES[3]['inference']` 改為只指回 P01 的 LINE；`pages.py` P02 徽章；
`data/flashcards_zh/ch3.json` 修 VIF 卡的裸 LaTeX、新增「抽樣分布」「Cook's Distance」「中介變數」三張。
講義的 PSU（online.stat.psu.edu）連結一律**不放**：本機連不上，`validate.py --net` 會以連線例外 fail；
StackExchange 對 HEAD 回 403，只 warn。

驗收（log 與截圖在 `tools/verification/regression-lecture-order-20260922/`）：
`rebuild_content.py` 保留 FRAMES（`git diff` 的 `const FRAMES_` 行數 0）；`validate.py --net` 對第 3 章 0 失敗
（全站僅 `support_vector_machines` 三條既存的 NTU SSL 連結失敗）；`check_taiwan_wording`、`check_reader_contract`、
`check_lab_rendered`、`check_teaching_scope`、`check_visual_claims`、`check_reading_flow` 全過；
`check_english_prose` 0 處；`browser_check.js` 0 問題（2 圖表、7 SVG、22 按鈕、32 詞彙卡）；
`test_reader_fixes.py` 的兩個失敗（`FRAMES_w08*` 與 `lab_ch1.md` 基準）在改動前的 HEAD 上同樣失敗，而且該測試在第一個不合就中止，不會走到第 3 章；因此另外直接比對：第 3 章 6 張 `.expected-out` 的 sha256 與順序與改動前完全相同（2026-09-06 的 baseline 記 12 張，是後來「依講義清理額外算例」那次提交留下的落差），`FRAMES_w03*` 與 baseline 逐 byte 相同。
數學性質（$\sum w_i=1$、$\sum c_i=0$、$\sum c_ix_i=1$、$h_i=1/n+w_i$、$\mathrm{Corr}(e,y)=\sqrt{1-R^2}$、
斜率 $1-R^2$、Cook's D 兩式相等、尺度不變）以 numpy 隨機資料逐項核對。

### 20.1 Codex（gpt-6-astra）獨立唯讀複查與後續修正（2026-09-22）

依使用者要求，用 `claude-codex-collab` 的 supervisor 請 Codex（設定檔 model `gpt-6-astra`，read-only 沙箱）
複查第 3 章的斷裂感、不一致與正確性。job ID `97568d2b-07b4-4409-94f0-aa883c875eb2`，
prompt 與輸出在 `~/.local/share/claude-codex-collab/runs/97568d2b-…/`（不進 repo）。
它回報 21 項，逐項核實後全部採納並修正（含既存問題），重點：

- 假設對照表：PI 的常態要求不能靠大樣本放寬，拆成獨立一列；「標準誤公式」改標為估計量變異數。
- 尺度不變：SE 用 $|s|$、只有 $s>0$ 時斜率 t 不變、截距的 t 一般會變；交叉引用改指「下一節的標準誤 QUIZ」與「下方的直方圖」。
- 加權平均的求和明定只取 $x_i\ne\bar x$ 的項；LINE 的等價敘述補上各 $Y_i$ 相互獨立。
- t 分位數全頁統一為 $t_{1-\alpha/2,\,n-2}$，並註明講義的 $t_{\alpha/2}$ 是同一個上尾臨界值。
- 誤差相關的 SE 方向：限定「講義示範的正相關情境下低估」，一般方向視相關結構；資料複製例子改為「大約 $1/\sqrt2$」。
- 因果段：壓抑效應改寫成「其他結構也可能…」，不再說兩張 DAG「同一個結構反過來」。
- 既存錯誤：p 值不是係數除以 SE；沒有截距時失去的是 $\hat y=\bar y$，標準 ridge／lasso 訓練 R² 不為負；
  未拒絕 $H_0$ 不寫成「無關」；換基準水準的敘述改為「可能改變」；KNN quiz 限定為圖 3.20 的實驗；
  RSS「不可能上升」、R² 只是顯示值相同；$X^TX$ 是 $(p+1)\times(p+1)$；VIF 5／10 改為警戒值。
- 速查表：共線性「仍無偏但不穩定」、高槓桿「可能，要合看殘差與 Cook's distance」。
- 元件：殘差對槓桿圖的點大小改依 Cook's distance 編碼，名符其實成為影響圖；VIF 滑桿改千分之一刻度，
  「跳到 Credit」改用 `FRAMES_w03vif.corr.limitRating`（0.9969，VIF 約 160）。

同一輪依使用者指示，四圖診斷元件改成只放講義有教的四張圖：殘差圖／殘差對觀測順序圖／學生化殘差圖／殘差對槓桿圖（影響圖），
Q-Q 與 scale-location 按鈕移除（說明仍在收合的延伸閱讀）；新增第 ⑥ 組「誤差相關（示意時間序列）」，
資料在瀏覽器內以 `HC.stat.lcg(6103)` 產生 AR(1)、ρ = 0.9 的誤差，不動 `FRAMES_w03diag`；
FRAMES 內含「配適值」與 scale-location 的舊旁白改由 JS 的 `w03diagNotes` 覆蓋。
驗收：`validate.py --page linear_regression` 0 失敗、五支 check 腳本全過、`browser_check.js` 見 `browser_check_round2.log`，
截圖 `shots/r2_*.png`。

## 21. 第 4 章後半與第 5 章依講義逐頁對齊，並嵌入 16 則概念問答（2026-10-06）

使用者要求：第 4 章後半與第 5 章「全面對齊講義，包含補充連結，加深加廣，密度參考第 3 章」，另外併入 16 則概念問答；程式一律收合、補充可收合，並和 Codex 討論。

**決策（grill）**：第 4 章範圍為講義 p.22–61（p.1–21 只補連結與 logit⇄logistic）；問答就地嵌入、由實作者 refine 並判斷可見或收合，保留使用者給的數值例子（`STYLE_CONTRACT.md` §13 已加註此例外）；Fisher LDA 由收合改為可見小節（標〔選讀〕）；附錄 p.56–60 在第 4 章寫精簡收合版並連到第 6 章與非監督式學習；LOOCV 變異主文照講義語氣，「不一定較高」集中在一個收合補充；新增 4 個元件＋3 組模擬示意圖；完成後兩個 commit 並 push。

**第 4 章新增／改動（`enrich_classification.py`）**
- `lda`：可見小節 `w04-maha`（一維標準差、特徵分解 $\sum y_i^2/\lambda_i$、白化，含元件 `w04mahaSvg`）、`w04-bayes-boundary`（Bayes 邊界 vs 估計邊界、Bayes 錯誤率，連到 `statistical_learning.html#w02proofBayes`）；Fisher 小節 `w04fisher` 改可見，新增投影座標／投影向量、$\operatorname{Var}(a^\mathsf{T}X)=a^\mathsf{T}\Sigma a$；收合 `w04-detail-maha-eigen`、`w04-detail-projected-variance`、`w04-detail-fisher-eigen`。`reading_flow_ch1_6.py` 移除 `fisher` 群組。
- `qda`：講義 p.33 其他 $f_k$ 形式、p.34 完整展開、`w04-param-count`（含 p=100、K=3 的 5350／15450／600）、NB 後驗乘積、p.36 玩具例（0.944）、p.37 Default 結果。元件 `w04lda2Svg` 改為「綠虛線＝真參數 Bayes 邊界、紅線＝60 點估計的 LDA／QDA 邊界」，並列兩種測試錯誤率。
- `threshold`：FPR／FNR 定義與 75.7%→41.4%；可見小節 `w04-pr`（1000 負／10 正例、盛行率基準）；`w04thrRoc` 加 ROC／PR 切換（由既有 `FRAMES_w04thr` 直方圖計算，FRAMES 未改）。
- `compare`：LDA $a_k,b_k$ 明式、NB 共用 $\sigma_j^2$ 的 $b_{kj}$、講義 p.40 原則、`w04-scenarios` 六情境表與箱形圖 `w04scenSvg`（`FRAMES_w04scen`，依 ISLP 文字重建的示意模擬，平均差、t 自由度 3、情境 5 函數為自選）；兩則收合問答（t 分布邊界：同 Σ、同 ν、等先驗才線性，log-odds 仍非線性；多項式特徵加進 LDA／QDA／NB／logistic）。
- `poisson`、`reference`：Bikeshare 變數、概似式、收合 `w04-detail-glm-appendix`（p.54–55 與 8 個連結、OvO／OvR）與 `w04-detail-linear-algebra`（p.56–60）；公式速查補 6 列。
- 詞彙卡 +5（Mahalanobis、Bayes 錯誤率、FNR、PR 曲線、投影後變異）。

**第 5 章新增／改動（`enrich_resampling.py`）**
- `prologue`：測試／訓練誤差定義、Cp／AIC／BIC 預告、可見小節 `w05-hyper`（參數 vs 超參數、模型 vs 演算法超參數）。
- `loocv`：可見 `w05-loocv-shortcut`（$h_i$ 直覺、$\hat y_{(i)}$ 公式、0.8／0.02 例）、`w05-loocv-drawbacks`（講義三缺點與平均的變異式）；刪掉原本重複 hedge 的問答。
- `kfold`：講義加權式 $\sum (n_j/n)\mathrm{MSE}_j$；〔選讀〕`w05-shuffle`、`w05-shufflesplit`（含切分索引元件 `w05splitSvg`，瀏覽器內固定種子）；lab 儲存格 44、46 卡片（收合）。
- `kbias`：依講義語氣改寫；收合 `w05-detail-loocv-variance` 包住既有 `w05proofCvVariance`。`cvclass` 改加權式並描述圖 5.8。
- `cvwrong`：數字改回講義 5000／50／100；救回孤兒元件 `w05misChart`（`FRAMES_w05misuse` 以講義設定重產：錯誤流程 0.001、正確流程 0.501）。
- `bootstrap`：名稱由來、`w05-boot-sim`（講義 0.5996／0.083，`w05simChart`＝新 `FRAMES_w05sim`，模擬 SD 0.0797）、`w05-boot-world`（$\mathrm{SE}_B$）、`w05-boot-ci`（百分位 (0.43, 0.72)、曲線 CI 五步驟、區塊 bootstrap）、預測誤差與 OOB 說明；lab 儲存格 53、65–77 卡片；置換檢定四步驟與附錄連結。
- 詞彙卡 +3（超參數、模型 vs 演算法超參數、蒙地卡羅交叉驗證）。

**Codex（gpt-6-astra，唯讀）**：大綱審查 job `53228626-9b28-4438-abcc-c02f06688ed7`、完稿複查 job `95961139-8ccc-4cee-a346-05310fc613dd`（紀錄在 `~/.local/share/claude-codex-collab/runs/`，不進 repo）。完稿複查 9 項中 8 項核實後修正（LDA 收斂改「不保證」、GLM 誤差敘述限定 Bernoulli／Poisson、QDA 元件說明與估計邊界一致、負相關時長短軸按鈕對調、StratifiedKFold 示意折大小改為各 8、SE 不寫成平均距離、情境 5 標「共 100 筆」、既存的「LOOCV 的 ρ 接近 1」改寫）；第 9 項是確認 404 而刻意不放的連結，不採納。

**驗證**（`tools/verification/ch4-ch5-lecture-alignment-20261006/`，見其 README 與 `run.log`）：`verify_math.py` 18/18；`verify.py HEAD` 0 失敗（既有 FRAMES 逐 byte 相同、lab 文字保留、講義連結全數在頁）；`validate.py` 兩頁 0 失敗（classification 331 KB 只有 SIZE 警告）；`check_*` 全過；`browser_check.js` 0 問題；1440／390 px 截圖已逐張檢視。已知非本次問題見該 README。`check_teaching_scope.py` 會重寫 `tools/verification/teaching-scope-20260910/` 的清單 JSON，本次一併提交（內容是依目前頁面重算的 details 清單與計數）。

### 21.1 第二輪 refine：第 5 章貼合講義頁序、選讀收合、橘框；第 4 章 GLM 加深；補充連結改寫成收合（2026-10-06）

使用者要求：「選讀盡量收合、適當加入橘框、貼合講義」，並追加第 4 章 GLM（為什麼不用線性迴歸、指數分布族與為何選它、收合補充負二項與 Gamma 迴歸），以及把主文中的「講義補充連結」直接寫成收合內容；完成後用 `speak-human-tw` 潤稿（兩個 subagent 平行）。grill 決定：**講義主線可見、其餘收合**；「為什麼不用線性迴歸」只補計數資料。

- **第 5 章**：講義 p.20–21（Optional）整段移到 p.19 之後並收合為 `w05-detail-shuffle`（含切分元件，`HC.onDetail` 開啟時重繪）；超參數細節 `w05-detail-hyper`、LOOCV 捷徑直覺 `w05-detail-loocv-intuition`、三缺點詳解 `w05-detail-loocv-drawbacks`、分類切分器 `w05-detail-splitters`、名稱由來、區塊 bootstrap 步驟、三分之二推導、訓練 vs 測試 MSE 推導 `w05-detail-train-test-mse` 皆收合；圖 5.6 說明移回 k-fold 節；bootstrap 依講義頁序（模擬 → 回到真實世界 → 一般圖像與 SE_B → 區間 → 區塊 → 預測誤差）。橘框 8 個：兩種方法分工、驗證集兩缺點、LOOCV 捷徑、CV 最小值位置、k=5／10、模擬結果、SE_B、bootstrap vs 預測誤差（另有既存「一句話原則」）。收合群組 `bootstrap-intervals` 改為只談預測區間（標題「用 bootstrap 建立預測區間」，GROUPS[5] 同步）。
- **第 4 章**：`poisson` 節改寫為 `w04-why-not-lm`（三問題＋取 log 的限制，橘框）、`w04-poisson`（自然選擇理由、λ=5 例）、`w04-glm`（兩個共同點、連結函數、指數族定義與三分布對照表、典型連結、GLM 一般做法、「為什麼選指數分布族」橘框）；收合 `w04-detail-expfam-why`（平均／變異推導、典型連結 score 與凹性、IRLS）、`w04-detail-negbin`、`w04-detail-gamma`。
- **補充連結改寫成收合**：第 4 章 `w04-detail-qda-derivation`、`w04-detail-nb-derivation`、`w04-detail-lda-logodds`、`w04-detail-noise`、`w04-detail-linear-classifier`、`w04-detail-wald`、`w04-detail-common-cause`、`w04-detail-iris-pca`；Mahalanobis、Fisher、ROC AUC、recall／precision、判別 vs 生成等連結移入既有收合。資料集說明頁連結（Default、Auto、Bikeshare）、sklearn CV 總覽、資料洩漏、lowess 仍為主文一行。
- **潤稿**：兩個 subagent 依 `speak-human-tw` 只改新增散文（第 4 章 13 處、第 5 章 8 處）；`tools/verification/ch4-ch5-lecture-alignment-20261006/check_polish.py` 比對潤稿前後的數學式、數字、網址、id、`<code>`、quiz 正解完全相同。
- **Codex 唯讀複查** job `8193fd38-f5da-4f89-a4e8-87b8bfc10c4b`：4 項皆核實並修正（凹性唯一性補「X 滿欄秩」、GLM 表的線性平均改為 $\beta_0+\beta^\mathsf{T}x$、區塊 bootstrap 補整除條件、潛在變數交叉引用改指後方收合）。
- **工具**：`tools/browser_check.js` 加 `shot()` 後援——全部收合展開後頁面超過 Chrome 全頁截圖上限（Page is too large）時改截前 16000px，其餘檢查照常。
- **驗證**：`validate.py` 全站 0 失敗；`verify.py HEAD` 0 失敗（FRAMES 不變、講義連結全在）；`verify_math.py` 18/18；`check_*` 全過；`browser_check.js` 兩頁 0 問題；1440／390 px 截圖已檢視。classification.html 現為約 348 KB（SIZE 警告）。

## 22. 第 5、6 章依講義再修訂：bootstrap 觀念、兩階段選模、Lasso 三解釋與全面 LaTeX（2026-10-13）

使用者提出 15 點。grill 決策：遺失的第 5 點貼文已補（為何不直接對所有子集做 CV）；第 10–13 點採「主文一句核心＋細節收合」；
第 14 點 LaTeX 範圍為第 5、6 章全面；完成後 Codex 唯讀複查，再分章 commit 並 push。

**第 5 章**（`enrich_resampling.py`、`lecture_alignment_ch5.py`）
- cvwrong：新增收合 `w05-detail-misuse-code`，放產生 `FRAMES_w05misuse` 的同一模擬程式（未改 FRAMES）。
- 刪除超出範圍的 percentile／basic／BCa 與 Portfolio 區間程式（原 `w05-detail-bootstrap-ci-methods`、`PORTFOLIO_CODE`）。
  改為 `w05-boot-world` 主文一段「為什麼一定要有放回」與收合 `w05-detail-boot-why-replace`（plug-in、放回模擬獨立抽樣、iid／代表性／平滑性與矩條件）。
- α 推導 `w05proofPortfolio` 移到 α 公式下方（`reading_flow_ch1_6.py` 移除原本搬到節末的規則）；預測區間收合移到 `w05-boot-block` 前、
  預測誤差收合移到 OOB 後；新增 `w05-boot-appendix` 小標包住 jackknife／置換檢定。三分之二推導只保留 `w05-detail-two-thirds`。
- 詞彙卡 +1（Plug-in 原則）。

**第 6 章**（`enrich_modelsel.py`、新檔 `modelsel_lecture_notes.py`、`lecture_alignment_ch6.py`）
- 序言改為講義四個理由；子集節依講義三步驟，新增 `w06-detail-two-stage`、`-subset-deviance`、`-snooping`、`-guided-search`、`-orthogonal-forward`。
- 準則節新增 `w06-detail-cp-intuition`、`-aic-bic-goals`、`-adjr2-df`；one-SE 新增 `w06-detail-cv-se`（sd/√K、RepeatedKFold）。
- Lasso 節 `dx-geom` 改為講義三種解釋（`w06-why-geom`／`-diag`／`-bayes`，`w06-detail-diag-closed-form`），`w06-detail-shrinkage-map` 移到解釋三旁；新 h3 `w06-lasso-path`。
- 詞彙卡 +3（有效模型空間、資料窺探、漸近效率與選模一致性），修正軟門檻（λ/2、需 XᵀX=I）、BIC 的 n ≥ 8、Credit 分歧大小。

**LaTeX**：兩章可見數學改 `$...$`（兩個 subagent 分章處理）；`pages.py` 的 h2 可用 MathJax，但 `formula`、nav 短名、詞彙卡、
status banner 與 JS 寫入文字依契約保留 Unicode。注意 f-string 內 `\approx` 若寫成 `\a` 會變成 BEL 控制字元。
讀者文字不能寫「講義 p.N」（`reader_sources.prose` 會刪除），新增段落已改寫。

**驗證**：見 `tools/verification/ch5-ch6-lecture-refine-20261013/README.md`。Codex job `db56457b-2c3b-4e0a-a6da-9179af2ccdaa` 的 4 項中度問題已核實修正。


## 23. 第 5、6 章去冗餘與超綱內容（2026-10-13）

規則：講義只給連結或一句帶過的主題，保留概念（1–2 句或既有對照表）＋講義連結，刪程式、推導與多段操作說明；新舊重複時保留使用者要求的新區塊、刪舊副本。
- **第 5 章**（`5f5a63f`）：刪 `w05-detail-jackknife-bias`＋`w05proofJackknife`、`w05-detail-bootstrap-prediction`、`w05-detail-splits`、殘差 bootstrap PI 程式（`PREDICTION_CODE`）、巢狀 CV 對照表與程式（`NESTED_CODE`）、切分器示範程式（`SPLITTERS_CODE`）、OOB 集成段、BCa 殘留；`w05-detail-nested-cv` id 保留（第 9 章連入）。巢狀 CV／切分器原內容來自 `7f5adda`、`6c43579`，需要時可從那裡取回。
- **第 6 章**：刪 `w06-detail-classification-selection`（AIC/BIC 一句併入 `w06-detail-subset-deviance`）、`w06proofLasso`、`w06proofConstraint`；`lasso-solution`、`lar-group`、`pls-algorithm`、`penalty-constraint`、`shrinkage-map`、`pcr-appendix`、`ridge-bias`、`selection-cv`、`cp-risk` 縮短（id 保留，`lecture_alignment_ch6.source_links` 會掛講義連結）。Q&A 與 info 框的重複段改成指向新收合區。
- 驗證：`tools/verification/ch5-ch6-lecture-refine-20261013/trim-ch5.log`、`trim-ch6.log`、`trim_shots.log`（FRAMES diff 0、validate／reading_flow／coverage／browser 全過、MathJax error 0）。

## 24. 第 6 章：$C_p$／AIC／BIC 懲罰項推導合併成一個收合（2026-10-14）

使用者貼上三準則推導筆記，並選擇「合併成一個三準則總收合」。新增 `w06-detail-criteria-origins`（`modelsel_lecture_notes.py`，接在 `AIC_BIC_CORE` 的 `aic-bic-goals` 之後），
包含五部分：$C_p$ 的 $2r\sigma^2$（含近似偏差抵消）、KL→AIC（兩次二階展開，各得 $k/2$；指定錯誤時改用 TIC 跡項）、高斯迴歸的 $n\log(\mathrm{RSS}/n)$、
$\sigma^2$ 已知時 AIC 與 $C_p$ 的排序等價、Laplace→BIC，最後是對照表與 $\log n$ 表。記號：$d$ 是預測變數個數，$r$ 是迴歸係數個數（含截距），$k$ 是全部估計參數。
去除重複：`cp-intuition` 的「係數 2 的來源」縮成一段，改為指向新收合；`cp-risk` 刪除 `w06proofCp`（推導已移入新收合）；
`criteria-scale` 的「$C_p$ 等於 AIC 有哪些前提」改為「軟體的 AIC 和課本的 $C_p$ 不是同一個量尺」；info 框與觀念釐清 Q&A 也改成指向新收合。
驗證：`tools/verification/ch5-ch6-lecture-refine-20261013/criteria-origins.log`（validate／check_*／browser 全過）、`verify_criteria_origins.py`／`.log`（全數 PASS；AIC 的樂觀偏差與精確值 $\tfrac{n+r}{2}\tfrac{n}{n-r-2}-\tfrac n2$ 的差距在 3 個 MC SE 內）、
`origins_shots.js`／`.log`（mjx-merror 0、無橫向捲動）。commit `34c6743`。

**同日第二輪（冗餘與符號）**：刪 `aic-bic-goals` 表的「公式」「懲罰隨 n 增加」兩列（新收合對照表已有）、新收合的 $\log n$ 倍數表（與主文 $n\ge8$、$n=400$ 約三倍重複）；截距常數的說明只留在 `cp-risk`（`reading_flow_ch1_6.py` 收合前段落改為指向它，並修正「比较」簡體字）；`criteria-scale` 的等價段改成只指向新收合；兩則問答縮掉重述主文的段落。新收合補齊所有符號定義（$n,y,X,\mu,\varepsilon,H$、$g,f,\theta,Y,E_g,\ell,\ell_{\text{new}},\theta_0,I,Q,\theta^\ast,J,K$、$M,P(M),\pi,J_n$、行列式），表格改用 $-2\ell(\hat\theta)$ 量尺。檢查紀錄附加在 `criteria-origins.log`。

## 25. 課程錄影只放當學期（2026-10-15）

使用者要求拿掉往年錄影。`pages.py` 的 `playlist` 只保留 2026 年的 `PLM37wbEIt77U`（0910，第 1 章）與 `PLFJni7Ws0IM0`（0924，第 3 章）；
`PLHNZtBNWQ-…` 開頭的七個清單（2025 年、兩個 2023 年，依各清單首部影片的上傳日期核對）全部清空，第 2、7、8、9、12 章暫時沒有錄影。
單支影片放在 `extra_pills`，標題已逐一對照 YouTube 原標題：第 3 章 1001 兩支、第 4 章 1001／1008 三支、第 5 章 1008 GLM 與 CV＋1015 Bootstrap、第 6 章 1015 兩支（清單 `PLaqIlhRn4u10`）＋1022 Lasso、PCR 與 PLS、高維度問題與總複習三支（清單 `PLdjmTSeMn7F0`）、第 7 章 1105 多項式迴歸與階梯函數、樣條、局部迴歸與期末專題三支（清單 `PLXxPMtNjLG3g`）＋1112 GAM、第 8 章 1112 迴歸樹與分類樹兩支（清單 `PLGbEnXrDH8LQ`，依 ISLP 順序先迴歸樹再分類樹）＋1119 投票分類器與 Bagging、隨機森林與 Boosting、XGBoost／LightGBM／CatBoost 三支（清單 `PLK36nMQe2GbM`）、第 9 章 1126 最大邊界分類器、支持向量分類器、支持向量機三支（清單 `PLY_rbBpqSOTQ`）、第 12 章 1203 非監督式學習導論、主成分分析（PCA）、矩陣補全與 t-SNE 三支（清單 `PLOy4DeudMJJU`，課程網站第 13 週）＋1210 t-SNE 與分群、K-means 與階層式分群、DBSCAN 與其他注意事項三支（清單 `PLXITlPzQ7FdA`，課程網站第 14 週）、第 10 章（深度學習）1217 深度學習與多層感知器、神經網路擬合與學習率排程、正則化與為何需要深度學習三支（清單 `PLcyY6el5bU54`，課程網站第 15 週）。
之後每週新錄影：當週播放清單放課程網站 `_lectures/NN_weekN.md`，自學站依影片內容拆到對應章節的 `extra_pills`。
例外（使用者 2026-10-15 決定）：課程網站 `nsysu-math524` 第 2 週 `_lectures/02_week2.md` 保留 2025 年的 0917 清單 `PLHNZtBNWQ-87OBZ1ggt-ZMj3gK2LfUufD`，不要移除；「只放當學期」的規則只適用於自學站。

**2026-10-22 離線版：**`python3 tools/build_offline.py` 會把根目錄已建好的 27 個 HTML 打包成斷網可用的 zip，輸出到 `dist/`（不進 git）。
MathJax（`mathjax@3.2.2` 的 es5，去掉 `sre`）與 Chart.js 4.5.1（核對 sha384）放進 `vendor/`，移除 Google Fonts 改用系統字型，首頁標註離線版與產生日期。
內容更新後要重新打包，先跑完 build 流程再執行。

---

## 26. 3D 統計學習知識群島 `/island/`（2026-10-29）

線上：https://phonchi.github.io/statlearning-selfstudy/island/ 。導覽用的附加層，**不取代**原首頁，
也不嵌入教材；點建築後由面板連到原本的 26 頁。

| 你要改什麼 | 改哪個檔 |
|---|---|
| 建築名稱、簡介、正課 → 先備的「需要時可查閱」 | `tools/island_meta.py`（stem 為鍵；缺頁、多頁、refs 指錯都會讓產生器報錯） |
| 章節順序、標題、分區 | 照舊只改 `tools/pages.py`，島上自動跟著變 |
| 樣式 | `tools/template/island.css` |
| 列表、足跡、面板、入夜按鈕（UI 層） | `tools/template/island.js` |
| 場景：島、地標、道具、橋、海、生活感、標籤、日夜 | `tools/template/island-scene.js`（與 island.js 依序 inline 進同一個 module） |
| Three.js 版本 | `tools/build_island.py` 的 `THREE_VER` 與 `THREE_SRI`（四個檔都要重算 sha384，含被間接 import 的 `three.core.js` 與 `RoundedBoxGeometry.js`） |

改完：`python3 tools/build_island.py` → `python3 tools/validate.py --net` → `node tools/browser_check.js island`。
`island/index.html` 是產物，不要手改。

**架構。**單檔、DOM 優先：四座島的章節列表由 Python 直接輸出成語意 HTML，沒有 JS、CDN 失效或
WebGL 不可用時就是 2D 卡片地圖；WebGL 可用才 dynamic import Three.js、加上 `body.webgl-ready`，
同一份列表變成 3D 旁的快速列表。資料內嵌在 `<script type="application/json">`，不用 fetch，所以
`file://` 也能開。Three.js 以 importmap 釘版載入，`integrity` 涵蓋每個實際抓取的模組；
importmap 的 integrity 要 Chrome 127 以上才會強制，舊瀏覽器仍拿到釘版檔案。

**場景（2026-10-29 v2，黏土微縮風）。**以 REA 拆解 island.vista.tw、aweilab 物理群島與 isleforge 的「精緻度底線」後重做，只借概念與參數、程式全部自寫：
- 島＝不規則輪廓的分層倒角擠出（沙底／深崖帶／草頂，11 深度學習多一層高地），外圈半透明淺水環與浪花環；正課 11 章各自一座小島，依授課順序以二次貝茲拱橋連成蛇形航線，課前港口、統計森林、Python 工坊是三座附屬島，外圍有小沙洲收邊。
- 道具走 `PartKit`：零件清單（box、圓角 box、cyl、cone、sphere、rock、prism）最後依種類合併成 InstancedMesh、逐實例上色；會動的東西（噴泉、小人、帆船、鳥、雲）另建 mesh、不投影，小人用假陰影圓盤。
- 光影：半球光＋投影主光＋補光，`PCFShadowMap`（r18x 已移除 PCFSoft，用 `shadow.radius` 柔化）、ACES；**陰影只烘一次**（`shadowMap.autoUpdate=false`，建好與足跡變更時設 `needsUpdate`）。改 shadow camera 範圍後一定要 `updateProjectionMatrix()`，否則只有預設 ±5 的範圍有陰影。
- 標籤是 HTML（`#islLabels`），每次繪製時投影定位；正課 11 章常駐，擠不下時退成只顯示編號，再擠不下才隱藏；zoom ≥ 1.6 才展開附屬島的單元標籤、收起島名。標籤 `tabindex=-1`、`aria-hidden`，鍵盤仍走右側列表。
- 入夜：天色、霧、半球光、主光、海色平滑過渡，窗戶與路燈的 glow 材質亮起、光暈 Sprite、星點；狀態存 localStorage `slss-island:night`。
- **效能（2026-10-29 v3）**：
  - 載入：importmap 把 `three.module.min.js` 內部 import 的未壓縮 `three.core.js` 對應到 `three.core.min.js`（`CORE_REMAP`）；四個模組在 `<head>` modulepreload 並平行 import。Fast 4G 節流實測，可互動時間 16.1 秒 → 3.7 秒，傳輸 3.3 MB → 0.59 MB。
  - 字型：島嶼頁不載整套網頁字型（原本 Noto Sans／Serif TC＋JetBrains Mono 約 2.6 MB、40 個請求，佔傳輸九成），改用系統字型堆疊（CSS 變數 `--sans`／`--mono`）；只有頂列標題以 Google Fonts 的 `text=` 下載 Noto Serif TC 900 的那幾個字（約 3 KB，`build_island.TITLE`）。桌機實測 2853 KB → 約 255 KB（Vista 298 KB）。
  - 版面：`<head>` 的小 script 在有 WebGL 時先加 `html.gl-pending`，3D 版面與「群島載入中…」先出現；`scene.warm()`（`compileAsync`＋第一幀）完成才淡入畫布，失敗則退回 2D。
  - 繪製：除了海面一律 `MeshLambertMaterial`。島的各層依材質合併（`mergeIsles`）；小人、船、鳥、雲、噴泉球等用 `instancify()` 合成 InstancedMesh、每個動畫幀同步矩陣；拾取盒 `visible=false`；光暈與地面光斑只在入夜時繪製。每幀 367 → 39 個繪製呼叫，約 30 萬 → 18 萬個三角形。陰影 2048（手機 1024）只烘一次。
  - 節能：只剩環境動畫時約 30fps，互動時全速；45 秒沒有任何輸入就停止動畫（`window.__islandIdleMs` 可在測試時調短），有輸入即恢復。DPR 依幀時間自動 1.5 → 1.25 → 1，互動時夠快再升回，最低一級仍慢才停用生活感。分頁隱藏、捲出畫面、`prefers-reduced-motion` 時停止。
  - **繪製迴圈只能有一條**（2026-10-29 修正）：`controls.update()` 在 frame 裡會觸發 change → `requestRender()` 排下一幀，所以 frame 結尾只在 `raf` 為 0 時才再排，否則每轉一次鏡頭就多一條迴圈（修正前在 RTX 5070 上真實拖曳時一幀畫十幾次、最慢 117 ms）。browser_check 會比對拖曳期間的繪製次數與畫面幀數。標籤只在狀態或位置改變時才寫 DOM。
  - 真實 GPU 驗證：WSL 連不到 Windows Chrome 的除錯埠，做法是把注入量測腳本的副本放到 Windows 暫存資料夾、用 Windows Chrome 開啟，PowerShell 以 `SendInput` 送出真實滑鼠拖曳，結果下載成 JSON 到 Downloads 再讀回。headless 的軟體算圖無法判斷流暢度。
  - 測試接口：`window.__island.stats()` 回傳繪製次數、DPR 等級與繪製呼叫數；browser_check 用它檢查閒置暫停與「繪製呼叫 ≤ 80」。

**足跡。**「造訪」＝從島上點過前往教材；「完成」＝學生自己按 ✓。只存在該裝置瀏覽器的 localStorage
（鍵 `slss-island:trail:v1`），原教材頁不會也不需要寫入。

**離線 zip 不含島嶼**（需要 CDN 上的 Three.js）；`build_offline.py` 的 README.txt 已註明。


**嚮導「維導」與代表互動圖（2026-10-30）。**
- **導覽**：
  - 3D 就緒約 1.5 秒後，舞台右上角冒出「嗨，我是維導，要我帶你逛嗎？」，8 秒後縮成「維導帶路」。
  - 點下去選路線（順序就是按鈕順序）：
    - ① 第一次來：啟航島＋正課，14 站；
    - ② 照正課走：11 站；
    - ③ 補先備：統計森林島＋Python 工坊島，12 站。
  - 導覽沿用原本的面板：上方是維導的對話列，下方是黏在底部的「上一站／下一站／結束導覽」。
  - 進度 `{route, i}` 存在 localStorage `slss-island:tour:v1`，結束時保留，走完才清掉；再開時會問「要接著走嗎？」。
  - 退出導覽一律走 `endTour()`：Esc、關閉、結束導覽、改選別章都會經過這裡，對話列不會殘留在一般面板上。
  - 只有 3D 模式才有導覽。
- **文案**：都在 `tools/island_meta.py`。
  - `GUIDE`：每頁一兩句導覽詞，26 頁都要有。
  - `TOUR`：路線與台詞。
  - 產生器會檢查缺漏與路線 stem。
- **3D 嚮導**（`island-scene.js`）：
  - 外型沿用 `person()`，加上帽子、圍巾與提燈；燈的 emissive 接在 `applyNight`，入夜才亮。
  - 平時站在領航站旁偶爾揮手。`guideTo(stem)` 會以拋物線跳到該站朝鏡頭的那一側。
  - 跳躍是 `frame()` 裡的 `stepGuide()` 狀態（和 `fly` 一樣），**不能自己排 rAF**。
  - browser_check 會比對跳站期間的繪製次數與畫面幀數。故意多排一條迴圈時，這項檢查確實會報錯。
- **代表互動圖**：只有正課 11 章才有，設定在 `island_meta.FIGS`。
  - `fig` 是教材裡圖的元素 id；`prep` 與 `wait` 是截圖前要先執行的動作（例如先跑到收斂）；`whole=False` 時只截圖本身。
  - 縮圖由 `node tools/build_island_figs.js [stem…]` 產生到 `island/figs/<stem>.webp`。這需要網路，因為 Chart.js 從 CDN 載入。**教材改版後要重跑並 commit。**
  - 面板裡的「去操作這張圖 →」連到 `頁面.html#圖id`。
  - 這是 repo「視覺全部 inline」規則**唯一的例外**（使用者同意，STYLE_CONTRACT 已記載）。`validate.py` 只放行 `island/figs/*.webp`，而且檔案集合必須與 `FIGS` 相同。
- **錨點捲動**（`shared.js` 的 `HC.revealHash`）：瀏覽器的原生錨點捲動，會被之後的 MathJax／Chart.js 排版推開，原本落點偏差 120～411 px。
  - 現在頁面高度改變時，會把目標拉回距頂端 24 px。讀者一捲動或操作就停止，最多持續 5 秒。
  - 11 個深連結實測都停在 24 px。

---

## 27. 第 7 章依講義與教學筆記充實（2026-10-31）

使用者提出 12 點（基底展開、CI 推導、階梯函數、固定與學習基底、節點連續、B-／P-spline、圖 7.6 的 df、平滑樣條的 $g$、有效自由度、附錄基底、局部迴歸權重與 df）。收合取捨由 GPT-6 與 Fable 各自判斷後綜合；使用者決定「併入既有並補足」，並做 W2、W3 兩個元件。

**主軸**是兩條線，不說「一切都是固定基底」：基底展開（多項式到 GAM）與線性平滑器 $\hat y=Sy$、$\mathrm{df}=\operatorname{tr}S$（含局部迴歸）。

**實作**
- 新檔 `tools/enrich/nonlin_lecture_notes.py`，在 reading_flow、teaching_scope、lecture_alignment 之後才套用。`rep`／`cut` 要求比對字串恰好一次，上游文字改了會報錯。要改第 7 章內容時先看這裡。
- 新收合 `w08-detail-basis-fixed-learned`；其餘併入既有 `logit-ci`、`step-coding`、`spline-calculation`、`natural-basis`、`smoothing-df`、`smoothing-computation`、`w08proof-smooth`、`local-calculation`。刪除重複的薄板、效果圖、OLS 殘差段落與三個講義文字層截斷的壞連結。
- 元件：`w08shrink`（`FRAMES_w08shrink`：Wage 相異年齡的加權 Reinsch 懲罰特徵值，61 個）；`w08loessSvg` 加方框／tricube 切換，指標「最大折動」是每 0.25 歲格點的二階差分最大值，一階差分會把尾端陡坡算成跳動，34 點格點則看不出差別。
- 詞彙卡 +2（P-樣條、線性平滑器），改寫「基底函數」。
- 後續追加收合 `w08-detail-spline-compare`：迴歸樣條、平滑樣條與懲罰迴歸樣條的簡短比較。

**一併修正的既有錯誤**
- GAM 卡片把 age 的 ANOVA（儲存格 96）當成 year 的結論；改用儲存格 95（線性 p≈0.002、非線性 p≈0.435）。
- 圖 7.7：課本是 15 次，講義是 14 次，差在 df 是否含截距。
- 矩陣內的 `&A`、`&P` 會被建置流程改成 `&A;`、`&P;`，顯示多餘分號。**矩陣裡 `&` 後面直接接字母時，一律寫 `&amp;` 或在 `&` 後加空格；小寫更危險，`&alpha` 會變成 α 實體而不報錯。**
- 式號：頁面未顯示的 (7.2)、(7.9)、(7.17) 改成文字；`x_0^{15}` 的錯誤解釋改為槓桿值。

**拖曳卡頓（同日）**
- `HC.drag` 原本把移動事件聽在把手上，元件重畫又換掉把手，拖一下就斷（第 7 章切點與節點、第 10 章前向傳播節點、第 12 章 PCA 旋轉）。現在聽在 `window`，並以 rAF 合併移動事件。`browser_check.js` 的 `DRAG_CHECKS` 用真滑鼠驗證能連續移動，新增可拖把手時加進去。
- 第 7 章的 3000 個散點改成 `w08dotPaths`（6 條 path）並只畫一次；階梯與節點元件改用 `w08ages` 的分組統計，數值與舊版逐字相同。背景散點現在在 `dots` 層，信賴區間色帶蓋在它上面。
- 第 10 章前向傳播節點：y 軸方向相反且用絕對位置，一按就跳值；改成相對拖曳、往上變大，節點上的文字也不再擋住圓心。
- `.axtitle` 設 `pointer-events:none`：節點元件的標題原本會擋住預設位置的把手。

**推測，非事實**：圖 7.10 的 16.4、5.3 接近局部二次的 $\operatorname{tr}(LL^T)$（16.57、5.33），局部線性 $\operatorname{tr}L$ 只有 10.64、3.69；R `loess` 的 `enp` 確實是 $\operatorname{tr}(LL^T)$（原碼 `one.delta + 2*trL - N`），但課本未交代圖的設定。

**驗證**：見 `tools/verification/ch7-lecture-refine-20261031/README.md`。Stack Exchange 連結擋抓取，未讀原文。


## 28. 期末專題指南 `project/`（2026-11-04）

給學生的「真實資料來源 × 用 MCP 接上 AI agent（Claude Code／Codex／OpenCode）× 可重現交件」單頁，搭配當學期期末專題規範（docx 在 `~/statslearning/Final_Project_2026/`，不進 repo）。

- **不註冊進 `pages.py`**：它不是教材章節，沒有 lab 出處、詞彙卡與題庫；註冊會連動 `island_meta`、3D 場景座標、首頁分區與 `nav_next`。做法比照 `island/`：內容寫在 `tools/build_project.py`，樣式 inline `base.css + stats.css + tools/template/project.css`，借用 `tools/enrich/lib.py` 的 `info()`／`table()`／`detail()`。
- **首頁入口**：`build_index.py` 的「相關資源」多一張 `res-card`（刻意不用 `ch-card`，否則 INDEX-SYNC 會把它當章節卡），README 多一行。
- **檢查**：`validate.py` 新增 `check_project()`（重建後逐 byte 比對、站內相對連結與錨點存在、頁內錨點、禁 `<img>`／`<script>`、`UNWANTED` 用語）；`browser_check.js` 新增 `checkProject()`（桌面 1366 與手機 390 各開一次：console 錯誤、水平溢出、目錄連結）。外部連結**不進** `--net` 的 LINKS：`fred.stlouisfed.org` 會擋非瀏覽器請求，改版時人工在瀏覽器點一次。
- **內容原則**：不寫學期日期與配分（以當學期規範為準）；額度、方案、指令會變，頁面標注 `build_project.CHECKED`，改內容時一併更新。主軸是「agent 找資料 → 回原機關下載原始檔 → 本機分析」，讓 MCP 額度不成為專題的依賴。
- **查證依據**（2026-11-04）：Twinkle Hub 官方 `llms.txt`、`/zh-TW/docs?aud=claude|codex`、定價頁；OpenCode 1.18.30 以假金鑰實測 `opencode.json` 的 remote MCP 設定可被讀取並連到端點（回 401，屬預期）。同日以使用者的真實金鑰，照頁面指令讓 Claude Code 2.1.318、Codex CLI 0.165.0、OpenCode 1.18.30（免費模型 `opencode/deepseek-v4.1-flash-free`）各查一次 `lvr-trades`：三者皆成功，每次 1 次資料查詢、`meta.usage.credit_price` = 1；紀錄在 `~/statslearning/Final_Project_2026/consult/twinkle_test_20261104.md`。其餘來源的調查紀錄在 `~/statslearning/Final_Project_2026/consult/sources_survey.md`。

建置串（§2）已加入 `python3 tools/build_project.py`。

**同日追加（第 2 輪，GPT-6 Astra 與 Fable 諮詢後）**：P03 開頭新增「先了解 MCP 能做什麼」的階段對照表（選題／找資料／初探／建模／報告）；P04 新增免費額度內做得到的四種查詢與「常見誤用」；新增 P05「用 AI 分析時要核對的事」（資料洩漏、資料本身、評估方式、解讀、查證 AI 說法、保護資料），原 P05／P06 順延為 P06／P07。依據是實測：**Twinkle 免費方案每次查詢最多 10 列**（明細與聚合結果皆同，回應 `_meta.query_rows_cap`），聚合對全量資料計算。方案若調整，P03 表格、限制段落與 P04 範例要一起改。


## 29. 00C 依《AI-Assisted Statistics》加深加廣並重寫（2026-11-04）

使用者要求依 `~/statslearning` 的書加深加廣、不冗餘，並與 Fable（Claude Fable 5.1）與 Astra（Codex gpt-6-astra）討論。兩者各做一次架構建議與一次成稿審查，確認的問題已修正。

- **新架構（7 節）**：prologue 分工與分流（含「LLM 為何會錯」：補洞造文、in-context learning、CoT 兩面）→ context 資料字典（Auto YAML）→ iterate 小步清理 → plots 讀圖找證據（收合：PCA 載荷，Ch12 儲存格 13、29）→ compare 讀模型比較（收合：Ch5 儲存格 26、46）→ uncertainty 兩種標準誤（收合：Ch5 儲存格 67–77）→ record 反駁與紀錄。全頁一個 Auto 例；Boston 卡移除；`src_labs=(1, 5, 12)`；`sources.AI_TOPICS` 新增第 1、4 章。
- **書的轉述**：不搬原書文字、圖與數字，不點名產品；書中案例只描述錯誤類型，示範一律用課程 lab 輸出。參考表刪去 00A 已收的研究文獻，改連 00A。
- **詞彙卡**：3 張統計術語（完整案例分析、模型設定錯誤、成對 bootstrap）。
- **課程 lab 修正（`~/nsysu-math524`）**：Ch05 lab 的 `boot_SE`（儲存格 59）依 `D.index` 標籤重抽，而 ISLP 0.4.0 的 Auto 以車名為 index、147 列同名，`D.loc` 會整批取出同名車（一份重抽約 690 列），bootstrap SE 被低估成 0.73／0.00609（cell 72 文字與此一致）。改為依列位置抽樣（儲存格 59），`alpha_func` 同步改 `.iloc`（儲存格 53），cell 72 文字改為 0.85／0.0074，並補存 61、71、75 的輸出（0.0912；0.848807／0.007352；2.067840／0.033019／0.000120），與 ISLP 書印出值一致；55、57、61、69 的既有輸出確認不變。重抽樣頁的卡片說明同步修正。紀錄與腳本：`tools/verification/ai-assisted-20261104/`（注意：本機環境為 pandas 3.0.2／numpy 2.4.3／statsmodels 0.15，與課程 Colab 不同；獨立佐證是位置抽樣逐位重現 ISLP 書中數字）。
- **已知既存失敗（非本次造成）**：`tools/test_reader_fixes.py` 兩項、`tools/test_statistics_contract.py` 一項，在改版前的 HEAD 上同樣失敗。



## 30. 第 7 章後半與第 8 章：為什麼用樹、集成的直覺（2026-11-08）

使用者提供 ChatGPT 教學對話（局部迴歸基底展開、GAM、單棵樹的分裂與剪枝；**沒有任何集成內容**）與 `~/nsysu-math524/static_files/presentations/coin.html`（51% 硬幣多數決），要求開頭強調為什麼用樹與集成的直覺、對照講義補遺漏、`speak-human-tw` 直接潤稿，並與 Astra、Fable 討論（後兩輪改用 Herdr pane）。紀錄與 job ID 在 `tools/verification/ch7-8-trees-ensemble-20261108/README.md`。

**第 8 章**
- 新節 `motive`（PART 01，**放在 Hitters prologue 之後**：Fable 主張、使用者拍板）：樹的長處（自動交互作用、單調轉換不變）→ 單棵樹不穩定 → 元件 A `w09coinSvg`（獨立投票的精確二項機率，奇數 M 到 10001，PMF 自動放大＋正確率對 M）→ 元件 B `w09rhoSvg`（$\rho+(1-\rho)/B$ 的地板）→ 路線圖表。推導（常態近似、Condorcet、Hoeffding、講義 75% 與平手規則、coin.html 的兩個錯誤前提）在收合 `w09-detail-coin-math`。
- 舊投票元件 `w09vote*` 移除；`why` 改名「投票分類器」，只展開「不同演算法」與硬／軟投票。`prologue` 的樹／線性對照表移到 motive。
- 單樹：top-down 與 greedy 的區別、停止規則、類別分割 7 種與 one-versus-rest、greedy 盲點收合 `w09-detail-interaction-limits`（在 grow）、weakest-link 數值例與巢狀證明（模函數＋祖先封閉集合）、70/30 Gini 例、Heart 描述與 `Thal:a` 讀法。集成各節加直覺段與講義遺漏的數字（圖 8.8 圖例、Heart 13 取 4、基因例 15 類 45.7% 與二元 24% 分開講、圖 8.13、BART 初值）。全章 PART 編號改節名錨點（模組最後檢查不得殘留）。
- 一併修正既有錯誤：見 README「審查意見的處理」。

**第 7 章**：loess、gam 開頭各補兩條主線的動機段；backfitting 收合去重並補「何時真的需要 backfitting」；效果圖拆成獨立收合 `w08-detail-gam-effects`（PR＝CR、AV 不同、ISLP 圖是成分圖、偏殘差圖何時誤導、PDP 用途）；分類 GAM 規格與 Wage GAM 的 4／5 df；圖 7.8 的 16 vs 6.8 df。修 §27 遺留的 `\lambdad_j` 黏字。

**實作**
- 新檔 `tools/enrich/trees_lecture_notes.py`（第 8 章最後一層，`augment(BODIES, PAGEJS)` 回傳新 PAGEJS；舊 vote JS 區塊原地換成 coin／rho JS，**不能接在最後**，否則初始化呼叫早於宣告）與 `tools/enrich/nonlin_second_half.py`（第 7 章，在 `nonlin_lecture_notes` 之後）。`rep`／`cut` 恰好一次的寫法沿用 §27；`take`／`add`／`block` 處理整個收合的搬移與插入。
- **`build_page.py` 不會替既有頁面新增 section**：新 `Sec` 要先在 HTML 手動插一個 `<section id=…><!-- GEN:BEGIN sec:… --><!-- GEN:END sec:… --></section>` 空殼，再跑 build_page 與 enrich。
- `pages.py`：第 8 章新增 `motive`、`why` 改名；徽章頁碼修正（Ch7 natural 加 p.46、gam 改 p.34–54；Ch8 modern 加 p.70–73、stacking 改 p.63–69、74–80）。詞彙卡第 8 章 +2（Condorcet、相關的地板）、第 7 章 +1（偏殘差圖）。題庫 ch8 一句改寫。

**驗證**：`verify_math.py` 28 項 PASS；全站 validate 0 失敗、browser_check 0 問題；check_* 系列通過；`check_lab_rendered` 的 8 個失敗在 HEAD 上相同（既存）。刻意未處理的既有冗餘列在 README。

**同日後續（範圍修剪）**：ρσ² 推導與元件 B 移入收合 `w09-detail-rho-floor`（正文只留白話；bagging 正文自行寫出公式與符號）。依使用者拍板新增 `tools/enrich/scope_trim.py`（兩章最後一層）：第 8 章講義一句帶過的 XGBoost／GOSS／MVS／DART／BART 後驗／SAMME／置換重要度／target encoding 細節縮成 1–2 句（Huber 等損失因講義 p.69 有表而保留）；第 7 章只刪自算數字與推測，使用者 10/31 提過的主題保留；Hoeffding 與 $E[X_1X_2\mid X_1]$ 段刪除；補齊兩章未定義符號與縮寫。細節與審查 job ID 見驗證目錄 README「後續」一節。**之後若要再改這兩章，注意 `scope_trim.py` 跑在最後，會比對前幾層的輸出。**


## 31. 第 8 章集成學習全面加深加廣（2026-11-17）

使用者要求依講義 08（p.30–80）與其中連結、加上一段 ChatGPT 教學問答，把集成部分全面加深加廣，並與 Gemini 3.8（`agy`，`gemini-3.8-flash-high`）、Astra、Fable 討論改寫與潤稿。紀錄、job ID、來源筆記與審查處理在 `tools/verification/ensemble-deepen-20261117/README.md`。

**決策**
- **推翻 §30「範圍修剪」對集成部分的縮減**：XGBoost 推導、GOSS／EFB／MVS／DART、ordered boosting、類別編碼、BART 先驗與 MCMC 都補回並加深。正文寫直覺、核心公式與短例；推導、證明、套件細節、成套 lab 一律放收合。單棵樹各節與第 7 章不動。BART 依講義附錄的定位整段放在 stacking 的收合。
- **STYLE_CONTRACT §13 的例外**：這一章的集成部分，使用者明確允許用講義連結（StatQuest、官方文件、論文）與學生問答裡的算例，以及標明「概念示意」的元件資料。2026-09 依講義刪除的自算置換重要度（`w09vimpSel`）仍不放回。
- **分節（10 節，舊 id 保留）**：`why` 投票與基學習器 → `bagging` → `rf` → `boosting`（AdaBoost＋演算法 8.2＋一般負梯度）→ 新 `importance` → `modern`（XGBoost）→ 新 `splitsearch` → 新 `categorical` → 新 `successors`（LightGBM、CatBoost、DART、調參、套件選擇、樹演算法簡史）→ `stacking`（含 BART 收合）。三方共識加二比一多數定案（使用者指示「有共識就直接寫」）。
- **新元件**：`w09xgb*`（葉值與增益，StatQuest 四點例；示意不設 `min_child_weight`）、`w09split*`（精確／等頻分箱／Hessian 加權分位，LCG 種子 26117）、`w09stack*`（折外預測流程，K=3／5，正確與錯誤做法）。三者都是 SVG＋滑桿／按鈕，沒有可拖把手，不必加 `DRAG_CHECKS`。
- 詞彙卡第 8 章 30→40（新增軟投票、基學習器、梯度提升、偽殘差、置換重要度、加權分位草圖、Leaf-wise 生長、對稱樹、目標編碼、折外預測；改寫 6 張的過時說法）；題庫 3→8。

**實作**
- 新層 `tools/enrich/ensemble_deepen.py` 掛在 `enrich_trees.py` 最後（在 `scope_trim.ch8` 之後），**整節覆寫**十個集成節的 `BODIES`；上游各層照常執行、結果被覆寫，所以 `scope_trim.py` 與 `trees_lecture_notes.py` 沒有改。內容在 `ens_a.py`（why、bagging、rf、importance）、`ens_b.py`（boosting、modern、splitsearch）、`ens_c.py`（categorical、successors、stacking）；共用工具 `ens_common.py`（`grab_viz`／`grab_details` 從上游輸出取出既有元件，id 不變；`lab()`；`links()`）。組裝層另做兩件事：檢查舊句不得殘留（`STALE`），以及清掉「講義 p.73」被讀者層刪頁碼後留下的半形空格。
- **之後要改集成各節，改 `ens_*.py`，不要改上游各層**（上游對這十節的修改會被覆寫）。要改 motive 或單棵樹各節，仍照 §30 的層序。
- 開發預覽：`ENS_SKIP=1` 讓 `enrich_trees` 略過新層；`python3 tools/enrich/ens_snapshot.py` 存上游快照（含 FRAMES）到驗證目錄的 `consult/old_bodies.json`（不入 repo），`python3 tools/enrich/ens_preview.py ens_b <輸出.html>` 拼出單一模組的預覽頁，不寫 repo。
- `pages.py`：第 8 章新增四個 `Sec`，徽章頁碼對齊講義；新節空殼依 §30 的方法先手插再跑 `build_page.py`。

**核實後的重要更正**（細節見驗證目錄 `consult/synthesis.md`）：XGBoost 的精確搜尋用預先排序的欄區塊、只排序一次；講義 p.56 的 O(n log n)→O(n) 是 scikit-learn 傳統 GBDT 對 HGBT 的對比；Hessian 加權分位草圖只對應 `tree_method='approx'`，預設 `hist` 不用；`min_child_weight` 是子節點 Hessian 和下限；XGBoost 1.5 起原生支援類別（講義與 lab 的「實驗性」已過時）；CatBoost CPU 預設 Plain＋MVS、分裂評分 Cosine；講義 p.56「箱數不能超過 255」是 scikit-learn HGBT 的限制；AdaBoost 講義對稱式取 η=½ 與 ESL 演算法 10.1 等價；OOB 抽球 n=20 的極限是 35.85%；lab 儲存格 238 把投票結果標成 `StackingClassifier`、135 的「6→2」與輸出（3）不一致、heart 網格每次只搜一個參數。

**驗證**：三組核算 17／78／23 項全過；validate 0 失敗（本頁 456 KB 的 SIZE 警告）；全站 browser_check 0 問題；check_* 全過；`check_lab_rendered` 8 個既存失敗與 HEAD 相同；展開截圖 mjx-merror 0、無橫向捲動。


## 32. 第 9 章全章稽核與加深，講義 08／09 上線（2026-11-22）

老師 11-22 重出講義 09。使用者要求三件事：把課程網站的 PDF 換成新版；依一段 ChatGPT 學生問答（29 問）強化第 9 章，超出範圍的內容放收合，以講義為黃金標準；改完請 Astra 與 Fable 審閱。紀錄、job ID、來源筆記與審閱處理都在 `tools/verification/ch9-svm-deepen-20261122/README.md`。

**課程網站**
- `phonchi/nsysu-math524` commit `110d1b8`：08（11-17 版）與 09（11-22 版）講義一起上線。08 的上線是使用者在 grill 時決定的。
- 只 stage 這兩個 PDF；工作目錄裡的 pptx、Zone.Identifier 等未追蹤檔沒有動。
- 自學站的講義連結本來就指向 live repo 的 main，不必改。`deck_08`、`deck_09` 的索引無變化。

**範圍規則（使用者定案，之後改第 9 章都照這個）**
- 講義文字、ISLP 第 9 章、課程中文 Lab：等同講義，可放正文。
- 講義內嵌連結：範圍內，但只能放收合。
- 以上都沒有的內容：只能放收合。
- 這條規則套用到全章既有正文，逐段稽核。講義已有的主題，正文用 2–4 句講直覺，推導放收合。
- 不加新元件，改加題目與詞彙卡。
- 講義附錄 p.37–40 依 §31 的先例放收合，p.40 三種核的優缺點表例外，放正文。

**實作**
- **新層 `tools/enrich/svm_deepen.py`**：掛在 `enrich_svm.py` 最後，在 `lecture_alignment_ch9.augment` 之後，整節覆寫七節。
  - 內容分在 `svm_a.py`（prologue、maxmargin）、`svm_b.py`（soft、hinge）、`svm_c.py`（kernel、multiclass、vslogit）。
  - 共用工具在 `svm_common.py`：`grab_viz`、`grab_details`、`grab_quiz`、`grab_qa` 從上游取出既有元件，id 不變；`lab()` 固定用第 9 章。
  - 組裝層有兩份清單：`STALE` 是不得殘留的舊句；`FIXES` 更正沿用的上游段落，每個字串必須恰好出現一次。
- **之後要改第 9 章各節，改 `svm_*.py`**。上游各層（`enrich_svm` 本體、`svm_completion`、`reading_flow`、`teaching_scope`、`lecture_alignment_ch9`）的輸出會被覆寫。`SVM_SKIP=1` 可以略過新層。
- **新增題庫的步驟**：在 `pages.py` 設 `bankquiz=True`，並依 §30 先在 HTML 手插 `<section id="bankquiz">` 空殼（GEN 區段），再跑 `build_page.py`。否則 `check_reading_flow` 會報 `#bankquiz` 錨點找不到。
- **錨點**：`check_teaching_scope.py` 要求 `w10-primal-dual`、`w10-soft-dual`、`w10-proof-hard-dual`、`w10-proof-soft-dual` 存在。`w10-primal-dual` 現在是 maxmargin 正文「怎麼解：primal 與 dual」的標題。
- **`pages.py`**：徽章頁碼改為 maxmargin「p.8–9、17」、soft「ISLP §9.1.5、9.2／p.10–16、18」、hinge 加「p.30–31」、kernel「p.19–28、40」。
- **詞彙卡與題庫**：詞彙卡 29→37 張，新增仿射子空間、純量投影、函數間隔、幾何間隔、Mercer 定理、核嶺迴歸、核 PCA、ε-不敏感損失；題庫新增 6 題。

**稽核發現並修正的既有問題**
- 上游閱讀層把講義的核心式收進了收合：ISLP 式 9.9–9.11、9.12–9.15、9.25、二次映射例、p.31 的四句比較。這些都已提回正文。
- multiclass 節有三句在描述早已移除的元件。
- SVR 收合有 `&y;`／`&w;` 的實體錯誤。
- 多類別表格有一列「K 很大時考慮 OVA」，沒有出處。

**審閱後的重要更正**（細節見 `consult/brief_recheck.md`）
- 預算大只保證「可行」。const ≥ 2·min(n₊,n₋) 時，式 (3) 的最佳解退化成 β=0；超過這個門檻時，式 (1) 的 M 沒有上限。
- 軟邊界固定的是參考邊界 f=±1，不是「最近點函數間隔為 1」。
- 核嶺迴歸改用不含截距、不置中的寫法。欄置中後 XXᵀ 必奇異。
- 支持向量的兩種定義（幾何定義與對偶的 α̂>0）只在退化時不同。
- 「比較對象是 KNN」沒有來源，正文改用 ISLP 的說法。
- 講義 p.19 的圖是一類在中間、另一類分在兩端。
- 「K 不大用 OVO」是講義的建議，不是 ISLP 的。
- 講義附錄 p.38 感知器的更新式方向相反，頁面已註明；尚未回報老師。

**審閱**：Astra 三輪（job `72e22753…`→`89cfb9f3…`→`ac7b3d94…`，最終「可定稿」），Fable 兩輪（第 2 輪「可定稿」）。Astra 第 2 輪認為正文的三個等價式過長；講義 p.15 原文就有這三式，保留未縮，交由使用者決定。

**驗證**：`verify_svm.py` 54 項 PASS；validate 只剩其他章既有的 4 個外部連結失敗；check_* 全過；`check_lab_rendered` 的 8 個既存失敗與 HEAD 相同；第 9 章與全站 browser_check 0 問題；展開全部收合後的截圖 mjx-merror 為 0、沒有橫向捲動。



## 33. 第 12 章全章稽核與加深，講義 12 上線（2026-12-01）

老師 12-01 更新了講義 12 的 pptx。使用者要求：
- 轉成 PDF 放上課程網站；
- 以講義（含其中的連結）為基準，參考一段 ChatGPT 學生問答（34 問）全面強化第 12 章；
- 在 Herdr pane 與 Fable 5.2、Astra 6.2、Gemini 4 討論。

紀錄、job ID、來源筆記、三方意見與講義勘誤清單都在 `tools/verification/ch12-unsup-deepen-20261201/README.md`。

**課程網站**
- `phonchi/nsysu-math524` commit `2dd4523`：用 Windows PowerPoint 匯出 PDF（106 頁），只 stage 這個 PDF。
- 第 13 週 `_lectures/13_week13.md` 原本就連到它，不必改。

**定案（grill）**
- 範圍規則沿用 §32，並對全章逐段稽核。
- 節序改為依講義頁序：manifold 移到 completion 之後；新增 `density` 節（DBSCAN／HDBSCAN，講義 p.81–85）。
- 新增兩個元件：w07fx 示範 t-SNE 的吸引與斥力，w07db 示範 DBSCAN 的核心、邊界、雜訊點。另新建題庫（8 題），詞彙卡 29→40。
- 三方都做三輪（架構、成稿、複核），有共識或二比一就直接定案。
- 全章跑 speak-human-tw。
- 講義勘誤只列清單給使用者，頁面直接寫正確版本。
- 驗證全部通過後 commit 並 push。

**實作**
- **新層 `tools/enrich/unsup_deepen.py`**：掛在 `enrich_unsup.py` 最後，整節覆寫 12 節加 reference。
  - 內容分在 `unsup_a.py`（PCA 六節）、`unsup_b.py`（completion、manifold＋w07fx）、`unsup_c.py`（四個分群節＋reference＋w07db）。
  - 共用工具與 55 個講義連結的 `URL` 表在 `unsup_common.py`。
  - 組裝層有四份清單：`STALE`、`FIXES`（上游 exercises）、`POST_FIXES`、`JS_FIXES`（上游襪子元件旁白）。
- **之後要改第 12 章各節，改 `unsup_*.py`，不要改上游各層**：上游的輸出會被覆寫。只有 exercises 與 PAGEJS 裡的舊元件靠 FIXES 或 JS_FIXES 更正。
- **開發與預覽**：`UNSUP_SKIP=1` 可略過新層。`python3 tools/enrich/unsup_snapshot.py` 存上游快照，`python3 tools/enrich/unsup_preview.py unsup_b <輸出.html>` 拼出單一模組的預覽頁，不寫 repo。
- **`pages.py`**：12 個 Sec 依講義頁序排列，徽章頁碼對齊新講義。manifold 拿掉「ESL 進階」，scaling 標題改為「尺度、符號與計算」，加 `bankquiz=True`，頂部公式列補上 SVD、t-SNE、DBSCAN／HDBSCAN。
- **節序與空殼**：`build_page.py` 不會重排既有 section。這次手動把 `<section id="manifold">` 區塊搬到 completion 之後，`density` 與 `bankquiz` 依 §30 先手插 GEN 空殼。
- **元件資料**：`gen_unsup.py` 新增 `FRAMES_w07fx`（10 維、3 群各 8 點、perplexity 4、p.47 的初始化）與 `FRAMES_w07db`（構造資料：ε=1、minPts=4 時原點是共享邊界點；minPts=3 時原點變成核心點，兩群合併；已用 sklearn assert）。兩個新元件都用 `getScreenCTM()` 處理點擊座標。

**稽核發現並修正的既有問題**
- 講義與 ISLP 的核心式子大多藏在收合裡（式 12.3、12.6、12.11、12.17、12.18、t-SNE 全部公式、Ward），這次全部提回正文。
- 瑞士捲的說明寫反了。
- 「t-SNE 擴張稀疏的群」也寫反了：distill 說的是把密的群撐開。
- 襪子元件加入離群值後，「八位都擠進另一群」只在原始次數成立；標準化與金額尺度都是 4 對 5。
- centroid 元件的樹實際上沒有反轉。
- biplot 的 `components_.T` 寫錯。
- 列空間與行空間用反。
- 舊節號 P0x 殘留。
- DBSCAN 與 HDBSCAN 講了四次、mean shift 三次、白化三次。
- exercise 3 的正解說成了通則。

**審閱**：三方最終都是「可定稿」。Astra 共五輪，Fable 四輪，Gemini 三輪，job ID 見驗證目錄 README。

**驗證**
- `verify_unsup.py` 44 項 PASS；t-SNE 元件與 numpy 照 p.47 的計算相符；DBSCAN 元件在 261×2 組參數下與 sklearn 相符。
- validate 0 失敗；`--net` 只剩其他章既有的外部連結失敗。
- check_* 全過；`check_lab_rendered` 的 8 個既有失敗不變。
- 第 12 章與全站 browser_check 都是 0 問題；展開全部收合後 mjx-merror 為 0，沒有橫向捲動。

**其他**：講義的 55 個連結中，47 個已放上頁面；沒放的 8 個與原因列在驗證目錄 README。全章潤稿涵蓋正文、測驗回饋、元件旁白、詞彙卡與題庫，學生看得到的破折號最後是 0 個。離線版 `dist/` 尚未重新打包，要的話先跑 `python3 tools/build_offline.py`（§25）。

**交給使用者決定**
- 講義勘誤清單（README 最後一節）：p.45、p.46 的 t-SNE 公式已全部在 2026-12-01 晚間版講義修正。
- exercises 的第三方解答連結屬全站 GEN 模板，是否改成收合要全站一起決定。
- `HC.svg` 的 `toView`／`toData` 在 `xMidYMid meet` 下可能偏移，影響既有的拖曳元件。

## 34. 第 12 章後半依學生問答補強，課程網站加教學意見調查（2026-12-06）

使用者要求：
- 先把教學意見調查的連結放上課程網站；
- 再依 ChatGPT 分享對話 `6b14ea07-…`（33 問，講義 12 p.50–92）搭配講義補強第 12 章；
- 在 Herdr pane 與審稿人討論。

紀錄、job ID、33 問對照表、逐條處理與勘誤清單都在 `tools/verification/ch12-second-half-20261206/README.md`。

**課程網站**
- `phonchi/nsysu-math524` commit `f848e76`：`_lectures/14_week14.md` 正文最上方加一行粗體連結，指向 `https://selcrs.nsysu.edu.tw/tch_evaluate/`，英文標題與 math208 相同。

**定案（grill）**
- 只做增量補缺口，沿用 §32／§33 的範圍規則。
- K-means++、Mini-batch K-means 與選 K 的證明只放收合。
- 詞彙卡加 5 張（40→45），題庫加 3 題（8→11），不加元件。
- 全章 speak-human-tw 直接潤稿，事後摘要。
- 審稿只找 Fable 5.2 與 Astra 6.2 兩輪（成稿 → 複核）。
- 驗證通過後 commit 並 push。

**審稿後的調整，待使用者確認**
- grill 時以為講義沒有手肘法，但講義 p.67 右圖其實在 K=4 標了「Elbow」，PyMuPDF 文字層抓不到圖上的字。
- 正文因此加了一句只描述這張圖的話，並連到收合；手肘法本身仍在收合。

**實作**：只改 `unsup_a.py`（潤稿）、`unsup_b.py`（Barnes–Hut 的近鄰與空間樹、perplexity 說法）、`unsup_c.py`（kmeans、hclust、density、practical 四節），以及兩個資料檔。

**順帶修正的既有問題**
- density 正文原本說 DBSCAN「沒有一組參數能同時把稀疏團和密集團分好」，但 `eps=2, min_samples=50` 就分得開。已改成重跑 Lab 得到的數字：雜訊 20 與 107，`eps=3` 時兩團合併。
- `$h_1<h_2$` 的 `<h` 被 HTML 當成標籤，整段消失。之後在 HTML 裡寫小於號一律用 `&lt;` 或 `\lt`。
- p 值段落原本把 Monte Carlo 檢定與 clusterboot 混在一起。

**審閱**
- 兩位最終都是「可定稿」。Astra 三輪，最後一輪只確認 A、B、C；Fable 兩輪。
- Fable 的 pane 不是沙盒，唯讀靠指示。已用 patch 鏈核對，Fable 沒有動過原始檔。
- `herdr_delegate.py` 起 Claude pane 時卡在 `--add-dir /` 的信任對話框；Fable 改用 `herdr agent start … -- --model claude-fable-5-2`，並請它把結果寫成檔案。

**驗證**
- `verify_ch12b.py` 19/19 PASS，`verify_unsup.py` 仍是 44/44。
- validate 0 失敗；`--net` 只剩其他章既有的 4 個外部連結失敗。
- check_* 全過。
- `check_lab_rendered` 有 16 行失敗，都在沒改動的三頁，第 12 章是 0。這和 §33 記的「8 個」對不上，原因未查。
- 全站 browser_check 0 問題；展開全部收合後 mjx-merror 為 0。

**交給使用者決定**
- 講義勘誤清單（README 最後一節）：p.53 的「dense dataset」已過時；p.85 的參數和 Lab 不同。
- 詞彙卡導言是全站共用模板，目前寫「整理本章講義與 ISLP」。若要把延伸卡也寫進導言，要全站一起決定。
- 離線版 `dist/` 尚未重新打包（§25）。
