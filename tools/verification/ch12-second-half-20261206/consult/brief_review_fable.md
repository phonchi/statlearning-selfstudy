# 成稿審查：第 12 章後半依學生問答補強（2026-12-06）

你是審稿人。請唯讀審閱：除了下面指定的輸出檔，不要修改任何檔案、不要 commit、不要執行會寫入 repo 的指令。

## 背景

`/home/phonchi/statlearning-selfstudy` 是 NSYSU 統計學習課程（ISLP）的中文自學網站。第 12 章頁面 `unsupervised_learning.html` 在 2026-12-01 已依講義 12 全章改寫過。這次有一段學生與 ChatGPT 的問答（33 問，全部針對講義 12 後半 p.50–92：t-SNE 的計算量、K-means、階層式分群、DBSCAN／HDBSCAN、分群的實務問題）。我們用它當作「學生會卡在哪裡」的清單，搭配講義補強頁面。ChatGPT 的回答只當線索，不當出處；寫進頁面的數字都另外驗證過。

**來源規則（使用者定案）**
- 講義文字、ISLP 第 12 章、課程中文 Lab 等同講義，可以放正文。
- 講義內嵌的連結在範圍內，但只能放收合（`<details>`）。
- 其他來源只能放收合。講義沒有的 K-means++、Mini-batch K-means、以目標值選 K 的手肘法，都只能放收合。
- 講義已有的主題，正文用 2–4 句講直覺；推導、證明、延伸放收合。
- 講義若有錯，頁面直接寫正確版本，不註明講義有錯。
- 不加新元件。這次新增 5 張詞彙卡與 3 題題庫，並對全章做了一次去 AI 味的潤稿。

## 素材

| 路徑 | 內容 |
|---|---|
| `tools/verification/ch12-second-half-20261206/consult/chatgpt_msgs2.txt` | 學生問答全文（33 問，依序） |
| `tools/verification/ch12-second-half-20261206/consult/ch12_before.txt` | 改前的學生可見文字（12 節，含收合；`###` 是小標或收合標題） |
| `tools/verification/ch12-second-half-20261206/consult/ch12_after_r2.txt` | 改後的同一份文字 |
| `tools/verification/ch12-second-half-20261206/consult/diff_r1.patch` | 原始碼與資料的 diff（`tools/enrich/unsup_*.py`、`data/*/ch12.json`） |
| `tools/verification/ch12-second-half-20261206/verify/verify_ch12b.py`、`verify_ch12b.log` | 新增數字與說法的數值驗證（19 項） |
| `/home/phonchi/nsysu-math524/static_files/presentations/12_Unsupervised_learning.pdf` | 講義（106 頁，頁碼即投影片左下角頁碼） |
| `tools/verification/ch12-unsup-deepen-20261201/consult/deck12.txt` | 講義的文字層（公式排版會亂，有疑問請看 PDF） |
| `/home/phonchi/nsysu-math524/static_files/presentations/Ch12-unsup-lab-zh.ipynb` | 課程中文 Lab |
| `~/statslearning/ISLP_website.pdf` | ISLP（第 12 章約在 PDF p.503–550） |

## 請審查（依嚴重度排序；每條註明節、引用原句、建議改法）

1. **數學與事實**：新增或改動的公式、數字、對講義／ISLP／Lab／scikit-learn 的描述是否正確。特別是 Barnes–Hut 的近鄰數與維度限制、W(C_k) 與樣本變異數的關係、K-means++ 的機率與 8(ln K+2) 界、Mini-batch 更新式與 SGD 的等價、J*_K 的單調性、centroid 反轉例與「其他 linkage 不會反轉」、single／complete 在切線高度 h 的性質、DBSCAN 與 HDBSCAN 在 Lab 資料上的雜訊點數。
2. **來源規則**：新增的正文是否都出自講義、ISLP 或 Lab；講義外的內容是否都只在收合裡。
3. **學生問答的覆蓋**：33 問中，哪些問題頁面仍然沒有回答，或回答的位置不對、讀者找不到。不必重複 ChatGPT 的全部內容，只要學生的疑問有被回答。
4. **題庫與新詞彙卡**：正解是否正確、選項與解說是否有歧義。
5. **可讀性與潤稿**：重複、前後不一致、和既有段落打架、新增文字是否太長；用語（台灣用語、全形標點）；有沒有不當指出講義有錯。

請用編號列出每條意見，標示「嚴重／中／輕」，最後給一句總結：「可定稿」或「需修改」。只輸出審查結果，不要寫程式碼。

## 輸出

請把完整審查結果寫成 Markdown 檔 `/home/phonchi/statlearning-selfstudy/tools/verification/ch12-second-half-20261206/consult/fable_review.md`（這是唯一可以建立的檔案）。寫完後只回覆這個檔案的路徑。
