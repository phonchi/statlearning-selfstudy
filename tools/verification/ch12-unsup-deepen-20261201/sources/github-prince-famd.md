# MaxHalford/prince — Factor analysis of mixed data（GitHub README 與 FAMD 文件頁）
- URL: https://github.com/MaxHalford/prince#factor-analysis-of-mixed-data-famd
- 講義頁: p.92（錨文字：「factor analysis of mixed data」，第 4 點「Use factor analysis of mixed data to reduce the mixed data to a set of derived continuous features which can then be clustered」）
- 抓取狀態: 部分（`curl` 取 `raw.githubusercontent.com/MaxHalford/prince/master/README.md`，HTTP 200；master HEAD 9aa7ea6a0c4c7642834a48a4921e7194c28eba43（2026-11-14）。README 中已無 FAMD 的說明段落，只剩標題連到 https://maxhalford.github.io/prince/famd ；另抓該文件頁（非講義連結，HTTP 200）讀了 Resources、Data、Fitting、Eigenvalues 段。錨點 `#factor-analysis-of-mixed-data-famd` 現在只對應一個標題）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- Prince 是 Python 的多變量探索性分析套件，scikit-learn 風格 API，支援 supplementary rows／columns 與權重；以 scikit-learn 與 R FactoMineR 交叉測試。
- README 的方法選擇流程：有欄位群組 → MFA；否則若有類別資料：也有數值 → **FAMD**；只有類別且多於兩欄 → MCA；兩欄 → CA；若無類別：分析形狀 → GPA；資料在流形上 → PGA；否則 → PCA。
- FAMD 文件頁：「Factor analysis of mixed data is a general purpose method. It supports both numeric and categorical data.」參考 Escofier (1979)。範例用 beers 資料（is_organic、style 等類別欄與 alcohol_by_volume 等數值欄）。
- 參數：`prince.FAMD(n_components=2, n_iter=3, rescale_with_mean=True, rescale_with_std=False, …, engine="sklearn", handle_unknown="error")`；文中說「By default, rescale_with_mean is True and rescale_with_std is False」，控制底層 PCA 的置中與標準化。輸出 `eigenvalues_summary`（範例前兩個成分只解釋 3.70% 與 1.65% 變異）、`row_coordinates`。
- 文件頁沒有寫 FAMD 對數值與類別變數的具體加權方式。

## 對教學頁面有用的點
- 支持講義 p.92 第 4 點：FAMD 把混合資料轉成連續的成分分數（`row_coordinates`），之後可用 K-means、HDBSCAN 等分群——相當於「混合資料版的 PCA」。
- README 的流程圖可作為「什麼資料用哪種因素分析（PCA／CA／MCA／FAMD／MFA）」的收合區素材，連到第 12 章 PCA。
- 注意：講義的錨點已過時（README 已移除 FAMD 段落），頁面連結建議改指 https://maxhalford.github.io/prince/famd 。範例中前兩個成分解釋的變異很低，提醒學生降維後再分群可能丟失大量資訊（此為評論）。
- FAMD 的數學細節（數值變數標準化、類別指標依頻率加權）本次未從來源讀到，頁面若要寫需另找來源。
