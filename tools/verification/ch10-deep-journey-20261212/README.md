# MATH524 深度學習教材驗證

- 課程站第 15 週，2026-12-17。發布 commit：phonchi/nsysu-math524@e2520ef81257c196d4a310c38ffe936ed8a623c6。
- 原檔 `10_Deep_journey.pptx`：SHA-256 `37c1c42c7d77e03f77528cda07a6fe7b631362d630b470a55bb9cf848bc0ba0c`。Microsoft 365 PowerPoint 匯出 `10_Deep_journey.pdf`，104 頁、960×540 pt、7,936,243 bytes。匯出檔、課程站檔和公開下載 SHA-256 均為 `222c0dd0e20fb69990194fe32c0cba37281df3d25b7692cba768f3adb982d252`。
- 逐頁看過縮圖與 10 張重點頁。主要公式、圖像和頁序完整，第 47 頁是圖表頁。PDF 有 43 頁包含 HTTP(S) 註釋，共 242 個註釋，包含同一連結分段產生的重複註釋。Lectures 與 Schedule 均查得該週 Slides 和自學連結。
- [講義網址盤點](lecture-links.tsv)保留 85 個網址的頁碼、來源形式（T 為文字，R 為超連結關聯）及 HEAD 結果。用 GET、頁面內容或原論文另核對學生頁採用的重要來源。HEAD 成功僅反映該次 HTTP 結果，受限或無法連線的網址採已讀的免費替代來源。
- [指定對話](https://chatgpt.com/share/6b1cdaac-c374-83ee-85bb-2ef95676f049)實質問題共 24 則。下表只保存課程觀念與教材定位。ISLP Lab 使用 `6bf6160a3dd180c6651ba06655b453e81f91dc20` 的來源索引，13 張程式卡的程式與輸出皆核對相符。

## 講義與教材

| 講義頁 | 自學頁 |
| --- | --- |
| 1–10、42 | 感知器、XOR、一層隱藏層與非線性 |
| 8、11–15 | MNIST、logits、條件概似及交叉熵 |
| 16–24、43 | 最佳化、反向傳播、特徵尺度、排程、批次與動量 |
| 25–28、44 | 權重懲罰、dropout、早停與兩種驗證指標 |
| 29–34、45–46 | 梯度尺度、初始化、激發函數、BN 與梯度裁剪 |
| 35–41、47–53 | 模型基準、深度與容量、雙下降、驗證選模與參考資源 |
| 54–76 | 影像陣列、卷積輸出、局部連接、共享、池化、感受野與增強 |
| 77–99 | 文本與序列、詞袋及嵌入、RNN、門控、時間切分 |
| 100–104 | 查詢、鍵和值、遮罩、多頭注意力與 Transformer |

| 問次 | 問題 | 自學定位 |
| ---: | --- | --- |
| 1 | 誰的概似 | [MNIST 與損失](../../../deep_learning.html#multi) |
| 2–3 | softmax、交叉熵和梯度的推導 | [條件概似推導](../../../deep_learning.html#w11proof-likelihood)、[輸出梯度](../../../deep_learning.html#w11proof-softmax-gradient) |
| 4–5 | 梯度方向、單筆加總、同時更新 | [梯度下降](../../../deep_learning.html#fitting)、[反向傳播細節](../../../deep_learning.html#w11detail-gradients) |
| 6–7 | 特徵尺度與第 19 頁等高線 | [梯度下降](../../../deep_learning.html#fitting) |
| 8 | 批次洗牌與 i.i.d. 條件 | [梯度下降](../../../deep_learning.html#fitting) |
| 9–10 | 動量係數、RMSProp、Adam 與 SGD | [最佳化器更新式](../../../deep_learning.html#w11detail-adaptive) |
| 11 | 第 24 頁交叉熵與分類錯誤 | [早停](../../../deep_learning.html#regularization)，ISLP 圖 10.18（印刷 p.430、PDF 第 437 頁） |
| 12 | 過度參數化與過度擬合 | [模型選擇](../../../deep_learning.html#doubledesc) |
| 13–14 | dropout 層位、尺度與集成解釋 | [正則化](../../../deep_learning.html#regularization)、[尺度慣例](../../../deep_learning.html#w11detail-dropout) |
| 15–16 | 梯度乘積、sigmoid 飽和 | [訓練穩定性](../../../deep_learning.html#stability) |
| 17–18 | fan-in/fan-out 與權重標準差 | [初始化推導](../../../deep_learning.html#w11proof-initialization) |
| 19–20 | dying ReLU、Leaky ReLU、ELU | [訓練穩定性](../../../deep_learning.html#stability) |
| 21–23 | 批次統計、可訓練參數及移動統計量 | [訓練穩定性](../../../deep_learning.html#stability)、[移動統計量](../../../deep_learning.html#w11detail-bn-eval) |
| 24 | BN 的效果與推論層融合 | [BN 融合](../../../deep_learning.html#w11detail-bn-eval) |

## 來源核對與修正

- 第 17 頁以單筆半平方誤差定義 Rᵢ，資料加總或平均另列；第 19 頁只在特定最小平方設定下把參數軸曲率解回特徵尺度。第 24 頁依圖例分辨訓練、驗證及兩個指標。
- 第 26–34 頁分開兩種 dropout 縮放慣例，把集成解讀視為近似。區分 Xavier 的尺度折衷、He 的二階動差，以及 BN 的批次與移動統計量。第 34 頁的正則化效果依驗證判斷。
- 卷積的局部連接與權重共享分開計數。ISLP 4(d) 同時解除兩種限制；互動的全連接與卷積比較均含偏置。已核對第 101 頁原稿文字式與圖示，正文依標準的 Q、K、V 投影寫法。
- Hitters 的網路用切分後的建模矩陣，lasso 使用 Pipeline 標準化。NYSE 示範含全期標準化及以測試資料監看曲線，正文區分實務評估。保留課本表格與官方 Lab 的各組結果。

## 驗收

- Astra 6.3 原生獨立審閱（`astra_acceptance`）：修正後複核 PASS，可發布。獨立重算的最大誤差，交叉熵梯度 1.71e-10、小批次梯度期望 1.11e-16、BN 融合 1.78e-15、注意力置換等變 2.22e-16。審閱核對原始資料及渲染結構，瀏覽器由主代理執行。
- 既有 118 個 DOM ID 與雙下降的預先計算資料一致。重建教材、相鄰頁、首頁、群島與 README 的輸出一致。深度學習章 0 個靜態警告，含 42 張詞彙卡。
- 全站 Lab 渲染檢查在三個無關頁面仍有既存的 8 張程式卡差異，深度學習章 13 張皆符合來源。驗收範圍為本章、導覽連結及相鄰章。
- [桌面與手機檢查](browser-focus.log)及截圖：[桌面](bn-desktop.jpg)、[手機](bn-mobile.jpg)。
