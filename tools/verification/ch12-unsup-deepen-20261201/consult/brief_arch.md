# 架構諮詢 brief：自學站第 12 章（非監督式學習）全章稽核與加深

你是獨立審稿人。**唯讀**：不要修改任何檔案、不要 git 操作。請用繁體中文回答；程式碼、公式符號、路徑、專有名詞保留原文。

## 背景

`/home/phonchi/statlearning-selfstudy` 是 NSYSU 統計學習課程（ISLP）的中文自學網站。第 12 章頁面 `unsupervised_learning.html` 由 `tools/enrich/enrich_unsup.py`（加上 `reading_flow_ch7_8_9_12.py`、`teaching_scope_ch7_8_9_12.py`、`lecture_alignment_ch12.py` 幾層）產生。老師 2026-12-01 更新了講義 12（106 頁）。這次要以講義為基準，全面稽核並加深這一章。

## 使用者已定案、不需再討論的決策

1. **來源規則**：講義文字、ISLP 第 12 章、課程中文 Lab 等同講義，可放正文。講義內嵌的連結在範圍內，但只能放收合（`<details>`）。其他來源一律只放收合，或不放。這條規則要套到全章既有正文，逐段稽核，不是只管新增的內容。講義已有的主題，正文用 2–4 句講直覺並放講義的核心式子；推導、證明、延伸放收合。
2. **節序依講義頁序**：prologue → pca → biplot → lowrank → pve → scaling → completion → manifold（從章末往前移）→ kmeans → hclust → **新節 `density`**（DBSCAN／HDBSCAN，講義 p.81–85）→ practical。講義附錄的延伸方法一律放收合。既有 section id 全部保留。
3. **新增兩個互動元件**（手寫 SVG＋滑桿／按鈕，不用 Chart.js）：
   - t-SNE 的吸引力與斥力（依講義 p.47 的更新式，可調 early exaggeration α）；
   - DBSCAN 的核心點／邊界點／雜訊點（可調 ε、minPts）。
   另外新建第 12 章題庫（四選一），並補詞彙卡。
4. 一段 ChatGPT 學生問答只當作「學生會卡在哪裡」的清單。它的答案未經核實，不可直接搬。
5. 講義本身若有錯：頁面直接寫正確版本，不註明講義有錯；另列勘誤清單給使用者。
6. 全章最後會用台灣用語潤稿。

## 素材（請自行閱讀）

| 路徑 | 內容 |
|---|---|
| `/home/phonchi/nsysu-math524/static_files/presentations/12_Unsupervised_learning.pdf` | 新版講義（106 頁）。頁碼即投影片左下角的頁碼 |
| `tools/verification/ch12-unsup-deepen-20261201/consult/deck12.txt` | 講義的 `pdftotext -layout`（以 `\f` 分頁；公式排版會亂，有疑問請看 PDF） |
| `tools/verification/ch12-unsup-deepen-20261201/consult/deck12_links.tsv` | 講義的 55 個內嵌連結與頁碼 |
| `tools/verification/ch12-unsup-deepen-20261201/sources/` | 講義連結的閱讀筆記（另有 subagent 正在寫，可能尚未齊全） |
| `unsupervised_learning.html` | 目前的頁面（產物） |
| `tools/verification/ch12-unsup-deepen-20261201/consult/ch12_before.txt` | 目前頁面各節的學生可見文字（含收合內容；`###` 開頭是小標或收合標題） |
| `tools/verification/ch12-unsup-deepen-20261201/consult/chatgpt_msgs.txt` | ChatGPT 學生問答，Q1–Q34（未核實） |
| `tools/pages.py`（搜尋 `stem="unsupervised_learning"`） | 各節標題、副標、徽章頁碼 |
| `data/source_index/lab_ch12.md` | 課程中文 Lab 的儲存格索引 |
| `~/statslearning/ISLP_website.pdf` | ISLP 課本（第 12 章約在 PDF p.503–550） |
| `tools/STYLE_CONTRACT.md` | 撰寫規範 |
| `tools/verification/ch9-svm-deepen-20261122/README.md` | 上一章用同一套規則改寫的紀錄，可作先例 |

## 請回答（依 A–F 分節，每點附講義頁碼）

**A. 分節規格**：對 12 節（含新 `density`）逐節給出：講義頁碼範圍、建議標題與副標、正文要放什麼（直覺＋講義核心式）、哪些放收合。請特別處理以下歸屬問題：
- 講義 p.25–28（SVD／EVD、Lagrange 與 Rayleigh quotient、$X=UDV^T$、得分 $XV=UD$、randomized SVD）放哪一節？
- 講義 p.29（主成分的其他用途）與 p.7（線性投影、內在維度）放哪裡？
- 講義 p.54–58（分群的用途、分群與 PCA、好的 EDA 分群演算法四條件、三種分群方法）放在 kmeans 開頭，還是另有安排？
- 講義 p.86–88（相異度的選擇、尺度）目前在 hclust 與 practical 都有一部分，應如何整理？
- 講義附錄 p.95–106（延伸主題、自監督、ZCA 白化、perplexity、mean shift、分群當前處理、半監督、實務問題）分別放哪一節的收合？

**B. 既有內容稽核**：
- 違反來源規則、出現在正文的段落（非講義／ISLP／Lab 的內容卻放在正文）；
- 講義或 ISLP 的核心式被收進收合、應提回正文的地方；
- 重複或冗餘（例如同一概念在兩個收合各講一次）、描述已不存在元件的句子、讀起來像在回應審稿的防衛句；
- 錯誤或可疑的數學敘述。
請具體引用 `ch12_before.txt` 的句子。

**C. 學生問題 Q1–Q34**：逐題給出你自己核實過的簡短正確答案（1–3 句），並指定放置位置（哪一節的正文、收合、Q&A，或不採用）。若 ChatGPT 的回答有錯，請指出。

**D. 兩個元件的設計**：資料怎麼產生（固定種子、點數、維度）、控制項、讀數面板、與講義公式的對應、教學重點，以及可能誤導學生之處。t-SNE 元件請說明怎麼把吸引項與斥力項畫成箭頭；DBSCAN 元件請說明邊界點同時屬於兩群時如何處理，以及 minPts 是否含自身。

**E. 講義勘誤**：請獨立核對講義 p.42–47 的 SNE／t-SNE 公式（正規化分母、$Z$ 的定義、梯度、p.47 更新式的符號），以及全份講義中其他你發現的錯誤（含 p.10–11、p.25–28、p.62 等）。每條註明頁碼、講義寫法、正確寫法與依據。

**F. 題庫與詞彙卡**：建議 8 題四選一題庫（題幹、選項、正解、解說，每題對應講義頁）與 10 張新詞彙卡（詞、一句定義）。

篇幅以清楚為準，大約 3000–5000 字。不要寫成程式碼。
