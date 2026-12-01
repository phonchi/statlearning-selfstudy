# 第二輪：成稿審查（第 12 章）

謝謝上一輪的架構意見。三方意見的綜合與定案在 `tools/verification/ch12-unsup-deepen-20261201/consult/synthesis.md`。依該定案改寫的成稿已經建置完成。請以審稿人身分審閱成稿，仍然**唯讀**，不要修改任何檔案。

## 成稿在哪裡

| 路徑 | 內容 |
|---|---|
| `unsupervised_learning.html` | 建置後的頁面（產物） |
| `tools/verification/ch12-unsup-deepen-20261201/consult/ch12_after_r1.txt` | 成稿各節的學生可見文字，含收合內容（`###` 開頭是小標或收合標題）。改寫前的版本是 `ch12_before.txt` |
| `tools/enrich/unsup_a.py` | prologue、pca、biplot、lowrank、pve、scaling |
| `tools/enrich/unsup_b.py` | completion、manifold，含新元件 w07fx（t-SNE 的吸引力與斥力） |
| `tools/enrich/unsup_c.py` | kmeans、hclust、density（新節），含新元件 w07db（DBSCAN）；另有 practical、reference |
| `tools/enrich/unsup_deepen.py` | 組裝層（STALE、FIXES） |
| `data/questions_zh/ch12.json` | 新題庫（8 題四選一） |
| `data/flashcards_zh/ch12.json` | 詞彙卡（新增 11 張，在檔尾） |
| `tools/frames/gen_unsup.py` | 兩個新元件的烘焙資料（檔案後段的 FRAMES_w07fx、FRAMES_w07db） |
| `tools/verification/ch12-unsup-deepen-20261201/verify/` | 數學核驗 `verify_unsup.log`（44 項）、t-SNE 元件與 numpy 的比對 `test_w07fx.log`、DBSCAN 元件與 sklearn 的比對 `verify_dbscan_widget.log` |
| `tools/verification/ch12-unsup-deepen-20261201/sources/` | 講義連結的閱讀筆記（INDEX_A／B／C.md） |

講義、ISLP、Lab 的路徑與上一輪相同。

## 請審查（依嚴重度排序，每條註明節、引用原句、建議改法）

1. **數學與事實錯誤**：公式、符號、數字、對講義／ISLP／Lab／連結來源的引述是否正確。特別是 t-SNE 的機率、梯度、吸引／斥力與 p.47 更新式；SVD／EVD 的 $1/n$ 與置中；矩陣補全；K-means 的恆等式與計數；Ward；DBSCAN／HDBSCAN 的定義。
2. **來源規則**：正文是否只有講義、ISLP、Lab 的內容；講義連結與其他來源是否都只在收合裡；講義的核心式子是否都在正文。
3. **遺漏**：講義 p.2–106 有哪些內容（含 synthesis 指定的學生問題 Q1–Q34）沒有出現或放錯位置。
4. **兩個新元件**：與講義定義是否一致、讀數與說明是否正確、有沒有會誤導學生之處（可讀 JS 原始碼）。
5. **題庫與新詞彙卡**：正解是否正確、選項與解說是否有歧義。
6. **可讀性**：重複、防衛句、前後不一致、頁面上是否指出了講義有錯（不應該）、用語（台灣用語、全形標點、列＝row／欄＝column）。

請用編號列出每條意見，標示「嚴重／中／輕」，最後給一句總結：「可定稿」或「需修改」。篇幅以清楚為準，不要寫成程式碼。
