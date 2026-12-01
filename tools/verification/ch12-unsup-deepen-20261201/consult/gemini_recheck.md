第三輪複核意見（第 12 章）
已逐一核對新版 unsupervised_learning.html、ch12_after_r2.txt、unsup_a/b/c.py、unsup_deepen.py、data/questions_zh/ch12.json、data/flashcards_zh/ch12.json
與三份驗證紀錄，並以程式抽驗新增的 FRAMES_w07db 參數敘述與全頁用語。
──────
一、第二輪 19 條意見逐條複核

1. manifold 對稱化與離群值（條件方向寫反） → 已處理。正文已改為「p_{i|j} 都很小；但它自己那一列 ∑ⱼ p_{j|i} = 1，所以對稱化之後 ∑ⱼ pᵢⱼ ≥ 1/(2n)」，收合亦補上完整下界推導。
2. manifold 新元件 w07fx 箭頭在 α ≥ 3 飽和凍結 → 已處理。改為以 α = 12（一般階段以 α = 1）定共同比例尺（最長 140 px）且不逐支截短，test_w07fx.log 第 5 項確認 25
組時間點×點皆不飽和；步長改為 1／2／5 並刪除 h=10 段，說明文字亦同步更新。
3. exercises 第三方解答連結留在正文 → 未處理（不採納，理由合理）。確認屬 build_page.py 全站共用模板，留待全站統一決策，不阻擋本章定稿。
4. bankquiz 題庫第 6 題原始 2^{H(Pᵢ)} → 已處理。已改為 2<sup>H(Pᵢ)</sup>，核對建置後的 HTML 正確輸出。
5. prologue Hinton 英文原句與 manifold "somewhat controversial" → 已處理。兩處均已改為自然中文轉述，全頁不再殘留違規英文長句。
6. density 收合 minPts = 2 與 single linkage 等價條件 → 已處理。已精確寫明「大小至少 2 的群完全相同；差別只在孤立點：DBSCAN 把它標成雜訊，切樹則把它當成單點群」。
7. density 正文 min_samples 與 sklearn 預設 → 已處理。已移入 w07-detail-density 收合。
8. scaling 正文 SVD D² 維度前提 → 已處理。已補明「取精簡 SVD 且 n ≥ p 時，U 是 n × p、D 是 p × p 的對角矩陣（一般情形把下式的 D² 寫成 DᵀD）」。
9. density 兩個 Lab 收合重複與輪廓係數重複 → 已處理。已整併為單一 w07-detail-density-lab「原 Lab：DBSCAN 與 HDBSCAN」，並改以連結指向 practical 的 #w07-detail-cluster-metrics。
10. bankquiz 題庫第 8 題與 qDb 重複且缺 HDBSCAN → 已處理。已重寫為「為什麼需要 HDBSCAN」，四個選項與解說皆正確且無歧義。
11. cards 舊詞彙卡「連結方式（Linkage）」仍寫四種 → 已處理。已更新為五種並納入 Ward。
12. manifold 新元件 w07fx 第 0 步階段讀數與倍率單位 → 已處理。改為「前 50 步（已走 0 步）」，並移除易誤導的「箭頭放大倍率」欄。
13. 全章用語未統一 → 已處理。實測渲染 HTML 已統一為 分佈（12 處）、像素（5 處）、偏差（5 處）、離群值（14 處）；僅存 1 處「分配」為「硬分配」，屬正確用法。
14. unsup_b.py 未使用死碼 dim_detail → 已處理。已刪除；內在維度留於 pca 收合的理由合理。
15. kmeans 收合 K!/Kᴷ 條件 → 已處理。已補「若隨機挑 K 個點當初始群心，而且 K 個真實群的大小相近」。
16. density 元件 provenance 內部核對字樣 → 已處理。已刪除。
17. 頂部公式列與 reference 速查表漏列 → 已處理。頂部公式列已補 SVD、t-SNE、DBSCAN／HDBSCAN；速查總表已補 t-SNE 欄，與下方公式表對齊。
18. 細節遺漏（演算法框 qᵢⱼ^{(t)}、相關係數距離 Lab、openTSNE／PHATE） → 已處理（主要項目）。演算法框已補 qᵢⱼ^{(t)} 定義，practical 新增 w07-detail-corr-distance
收合涵蓋相關係數距離（含至少 3 個特徵）與 fastcluster；openTSNE／PHATE 維持精簡不另開卡，無礙閱讀。
19. cards 詞彙卡 Rayleigh Quotient 分母括號與中文名 → 已處理。已改為「瑞利商（Rayleigh Quotient）」，補上分母括號 vᵀSv／(vᵀv) 並註明 S 為共變異數矩陣。
──────
二、新發現的問題

無嚴重或中度問題；以下兩條為極輕微之措辭／顯示細節（可視時間順手修，不構成定稿阻礙）：

1. 【輕 · 數值敘述微瑕】density 正文（unsup_c.py L340）
• 原句：「0.65 時三群並存，一直到 1.45 都還是三群；到 1.50，橋點把所有點接成一群。」
• 查核：以 FRAMES_w07db 實算 eps=1.50, minPts=4，結果確實合併為 1 群，但左上角遠處孤點（[-2.6, 1.9]）仍為雜訊點（noise = 1），並非「所有點」都入群。
• 建議改法：改為「到 1.50，橋點把原本三群接成一群（只剩 1 個遠處孤點仍是雜訊）」。
2. 【輕 · 元件說明微瑕】manifold 新元件 w07fx（unsup_b.py L138、L560–562）
• 原句：「橘色：兩者相加，就是按下『單步』後 yᵢ 實際移動的方向與距離。」
• 說明：因 k = 140 / ref 的 ref 與 f 都含 w07fxH，切換步長 h（1／2／5）時右側數值讀數會隨 h
縮放，但畫布上三支箭頭的繪製長度保持不變（下一句已註明「三支箭頭共用一個比例尺」）。若改寫為「實際移動的方向與相對大小」，語意會更精準。

──────
總結：可定稿