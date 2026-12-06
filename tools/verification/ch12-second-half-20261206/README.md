# 第 12 章後半依學生問答補強：驗證紀錄（2026-12-06）

決策摘要見 `HANDOFF.md` §34。基準 HEAD：`9a02453`。講義 12 自 2026-12-01 之後沒有變動，課程網站不必換 PDF。

## 來源與範圍

- 使用者提供的 ChatGPT 分享對話 `chatgpt.com/share/6b14ea07-…`，標題「解釋複雜度降低原因」，共 33 問，全部針對講義 12 後半（p.50–92）。
  - 分享頁要帶完整瀏覽器標頭（Accept、Sec-Fetch-*）才拿得到 3 MB 的頁面，資料在最大的 `<script>` JSON 的 `conversation.messages`。
  - 全文解出存在 `consult/chatgpt_msgs2.txt`，不入 repo，沿用 12-01 的先例。
  - ChatGPT 的回答只當作「學生卡在哪裡」的線索，頁面上的數字都另外驗證。
- 範圍規則沿用 §32／§33：
  - 講義、ISLP 第 12 章、課程中文 Lab 可放正文；講義內嵌連結與其他來源只放收合。
  - K-means++、Mini-batch K-means、以目標值選 K 的證明與手肘法都放收合。
  - **審稿後的調整，待使用者確認**：grill 時以為講義沒有手肘，但文字層抓不到圖上的字，講義 p.67 右圖其實在 K=4 標了「Elbow」。因此在正文加了一句只描述這張圖（K=4 標肘點、3 群到 4 群降很多、之後變平），並連到收合。單調性與「不能直接挑最小」都留在收合。這不是 grill 定案的內容，使用者可以否決。
- 只改 `tools/enrich/unsup_a.py`、`unsup_b.py`、`unsup_c.py` 與兩個資料檔；沒有新元件。
  - 詞彙卡 40→45：半監督學習、K-means++、Mini-Batch K-means、完全連結、反轉。K-means++ 與 Mini-Batch 兩張標「（延伸，講義之外）」。
  - 題庫 8→11：single 與 complete、centroid 反轉、用目標值選 K。

## 33 問對照

逐題處置見 `consult/coverage.md`。已涵蓋 12 問，擴充收合 12 問，新收合 2 問，正文 7 問。

## 審稿（Herdr pane）

| 審稿人 | 第 1 輪 | 第 2 輪 | 第 3 輪 |
|---|---|---|---|
| Astra（`gpt-6.2-astra`，codex） | 需修改，12 條（`consult/astra_review.md`） | 需修改，新 A、B、C（`astra_recheck.md`） | 可定稿（`astra_confirm.md`）。約定是兩輪，這一輪只確認 A、B、C，Fable 沒有看過這三處修正 |
| Fable（`claude-fable-5-2`，claude） | 需修改，16 條（`consult/fable_review.md`） | 可定稿，3 處輕微措辭（`fable_recheck.md`） | — |

- **Astra**：
  - `herdr_delegate.py` job `d631ba33-7d72-4fd0-8128-c772fb03b9ea`，pane `w1:p5H`，同一 pane 跑了三輪；
  - 結束後已 close。
- **Fable**：
  - 第一次用 `herdr_delegate.py`（job `7ffd5256-6861-4b94-8017-dad0a926f161`）時，卡在 Claude Code 的 `--add-dir /` 信任對話框，回 `result_incomplete`；已 close，沒有送出審稿內容。
  - 改用 `herdr agent start fable-ch12 --kind claude -- --model claude-fable-5-2`，pane `w1:p5K`，請它把結果寫成檔案；兩輪都在同一 pane。
  - 這個 pane 是一般的 auto mode，不是沙盒唯讀；唯讀只靠 brief 的指示。事後已核對：`9a02453` 加上 `diff_r1.patch` 等於第 2 輪前的備份，再加上 `diff_r2.patch` 等於第 3 輪前的備份與最終的 `unsup_b.py`、詞彙卡。所以 Fable 沒有動過任何原始檔。Astra 由 `herdr_delegate.py` 以 codex 沙盒唯讀執行。
  - 結束後已 close。
- **處理**：
  - 逐條處理寫在 `consult/brief_recheck.md` 與 `brief_confirm.md`；
  - 各輪改動分別在 `consult/diff_r1.patch`（第 1 輪前的全部改動）、`diff_r2.patch`、`diff_r3.patch`。

### 主要修正（兩位都提出）

- **嚴重**：`$h_1<h_2$` 的 `<h` 被 HTML 當成標籤開頭，整段巢狀結構的說明（Q19）在頁面上消失。已改為 `&lt;`，瀏覽器確認段落完整；全頁沒有其他非標準標籤。
- **K-means++**：
  - 改成正面敘述「Lab 的 `n_init=20` 是換 20 組用 K-means++ 挑出的初始群心」，避免和 Lab 的說明文字衝突。
  - D² 抽樣與 8(ln K+2) 界標明是原版。
  - 補上 scikit-learn 的貪婪版：每步 2+⌊ln K⌋ 個候選，已在 1.6.1 原始碼核對。
  - 離群值的說法降調。
- **t-SNE 稀疏輸入**：1.6.1 實測 `init='pca'` 加 CSR 時兩種方法都報錯；1.8.0（`~/.local` 的 base 環境）原始碼已無此檢查，Fable 與 Astra 也都實跑成功。頁面改為「1.6 要改成 `init='random'`；1.8 已取消這個限制」。
- **目標值差兩倍**：一維例與「K 要取多少」說明 inertia 與 ΣW(C_k) 的關係，最後的值補上 8。
- **HDBSCAN**：Lab 用的 `hdbscan` 套件算 `min_samples` 時不含點自己，scikit-learn 含（scikit-learn 說明文件的 Notes），照 Lab 跑的數字會略有不同；補上講義 p.85 用 100 時 scikit-learn 的 137 點。頁面寫「趨勢相同」，但 m524 環境沒有 `hdbscan` 套件，沒有實跑。依據只有 Fable 用 scikit-learn 的 `min_samples = min_cluster_size + 1` 模擬的 34、56、79、98（兩群），未驗證。
- **其餘**：
  - W(C_k) 與樣本變異數改成逐特徵；
  - {0..4} 例的同距不唯一；
  - 「任何群數」限定在合併高度嚴格上升時；
  - p 值段落分開 Monte Carlo 與 clusterboot；
  - DBSCAN 子樣本穩定的條件；
  - Mini-batch 的「一直等於平均」條件；
  - 三處前後打架的問句；
  - 收合標題補上 Mini-batch K-means 與 K-means++，讓讀者找得到。

### 不採納

- **Astra 第 1 輪第 9 條後半**（DBSCAN 半徑太大時記憶體 O(n²)）：該格是講義對照表的原話，這個例外也不是學生問的問題。只有 Astra 提出，第 2 輪兩位都接受這個理由。
- **詞彙卡導言改字**（兩位都建議）：導言是全站 26 頁共用的 `tools/build_page.py` 模板，改了會動到其他章。改成在兩張延伸卡標「（延伸，講義之外）」，兩位都接受。

## 驗證

| 項目 | 結果 | 紀錄 |
|---|---|---|
| 新增數字與說法 | 19/19 PASS | `verify/verify_ch12b.py`、`verify_ch12b.log` |
| 12-01 的數學核驗 | 44/44 PASS | `verify/verify_unsup_rerun.log` |
| validate | 0 失敗、8 警告 | `validate_r5.log` |
| validate --net | 4 失敗，都是其他章既有的外部連結（empathy87 檔名含空白、neptune.ai、PSU、causeweb 的 SSL）；第 2、3 輪沒有新增外部連結 | `validate_net_r2.log` |
| check_* 七項 | 全過 | `checks_r5.log` |
| check_lab_rendered | 16 行，全在 model_selection、p2_flow_functions、resampling_methods 三頁，這三頁這次沒有改動；第 12 章 0。§33 記的是「8 個既有失敗」，和這次的 16 行對不上，原因未查，也沒有跑改動前的基準 | `check_lab_rendered_r4.log` |
| browser_check | 全站 0 問題（第 4 版）；最終版第 12 章 0 問題，45 張詞彙卡 | `browser_full_r4.log`、`browser_r5.log` |
| 展開全部收合截圖 | 桌面 merr 0、hs 0、wide 0；手機 merr 0、hs 0、wide 59（改前 58）。多出的 1 個沒有逐一定位；看過的手機截圖裡，超寬的都是公式框內可捲動的公式，頁面本身沒有橫向捲動 | `shots_r4.log`、`shots.js` |

學生可見文字的各輪快照：`consult/ch12_before.txt`、`ch12_after_r1.txt` 到 `ch12_after_r5.txt`（r5 是最終版）。

最後一版（`consult/diff_r4.patch`）在兩位定稿之後才改：
- p.67 正文刪去單調性那半句，只留圖的描述；
- 「完全連結」詞彙卡改成「把相隔很遠的點串成一群」，和正文一致。

兩處都只刪減或統一用語，沒有送審。

## 潤稿（speak-human-tw，跳過確認、事後摘要）

12-01 已經全章潤稿過一次。這次全章重讀，找到並修改了 8 處，都屬於「其實／真正／本質上／非常／顯然」這類空的強調詞：

| 原句 | 為什麼要改 | 改成 |
|---|---|---|
| 「但也註明這裡其實可以合理主張不要縮放」 | 「其實」是空的強調詞 | 「但也註明這裡可以合理主張不要縮放」 |
| 「numpy 的第三個回傳值其實是 $V^T$」 | 同上 | 「numpy 的第三個回傳值是 $V^T$」 |
| 「欄平均顯然不…」 | 「顯然」替讀者下判斷 | 「欄平均不…」 |
| 「我們真正想知道的是」 | 「真正」是空的強調詞 | 「我們想知道的是」 |
| 「它本質上比…」 | 「本質上」沒有增加資訊 | 「它比…」 |
| 「計算非常有效率」 | 強度詞過度使用 | 「計算很有效率」 |
| 「分群其實由誰決定」（襪子元件旁白） | 「其實」是空的強調詞 | 「分群由誰決定」 |
| K-means++ 段落的「不是…而是…」句型 | 同一章已有其他「不是…而是」；這句還會被讀成反駁 Lab | 第 2 輪改成正面敘述（見上） |

## 講義勘誤清單（只給使用者，頁面不註明）

- **p.53**：「Barnes–Hut t-SNE … only works for … dense dataset」。在 scikit-learn 1.6，`barnes_hut` 與 `exact` 都接受 CSR 稀疏矩陣，只有預設的 `init='pca'` 不支援稀疏輸入；1.8 連這個限制也取消了。這句說法已過時，但不會讓學生算錯。
- **p.85**：四張圖用 `min_cluster_size` 5、10、30、100，Lab 的第四組是 50，兩者對不上。這不算錯誤，只是學生拿 Lab 對照講義時會發現不同。頁面已說明。
