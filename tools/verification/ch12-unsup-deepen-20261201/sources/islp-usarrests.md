# Violent Crime Rates by US State — USArrests（ISLP 文件 / Read the Docs）
- URL: https://islp.readthedocs.io/en/latest/datasets/USArrests.html
- 講義頁: p.14（deck12_links.tsv 中錨文字為空；連結附在 USArrests 資料說明那一頁）
- 抓取狀態: OK（`curl -sL`，HTTP 200；Read the Docs 版本為 `latest`，沒有固定版號，頁尾「© Copyright 2023, ISLP authors」「By Jonathan Taylor」；整頁讀完）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 原句：「This data set contains statistics, in arrests per 100,000 residents for assault, murder, and rape in each of the 50 US states in 1973. Also given is the percent of the population living in urban areas.」
- 變數：`Murder`（每 10 萬人逮捕數）、`Assault`（每 10 萬人逮捕數）、`UrbanPop`（都市人口百分比）、`Rape`（每 10 萬人逮捕數）。
- 來源：R base package（`?USArrests`）；Python 取得方式：`from statsmodels.datasets import get_rdataset; USArrests = get_rdataset('USArrests').data`，`shape = (50, 4)`。
- 頁面上 `describe()` 的輸出：

| | Murder | Assault | UrbanPop | Rape |
|---|---|---|---|---|
| mean | 7.788 | 170.76 | 65.54 | 21.232 |
| std | 4.35551 | 83.337661 | 14.474763 | 9.366385 |
| min | 0.8 | 45 | 32 | 7.3 |
| max | 17.4 | 337 | 91 | 46.0 |

## 對教學頁面有用的點
- 可支持講義 p.14：$n=50$、$p=4$，得分向量長度 50、負荷向量長度 4。
- **為何要標準化**（講義 p.14、p.23）：標準差從 4.36（Murder）到 83.34（Assault），變異數比約 $(83.34/4.36)^2\approx 366$ 倍（筆記者依頁面數字計算）。不標準化時 PC1 幾乎就等於 Assault。`UrbanPop` 是百分比，單位和其他三個變數（每 10 萬人逮捕數）也不同。
- 資料年份是 **1973**，講義沒寫，頁面可以補上，避免學生以為是近年資料。
- 講義 p.14 標題寫成「USAarrests」，是拼字錯誤；正確名稱是 `USArrests`。
- 講義 p.14 用「the number of arrests per 100,000 residents for each of three crimes」描述，與本頁一致。
