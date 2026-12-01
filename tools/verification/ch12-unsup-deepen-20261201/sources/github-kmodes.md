# nicodv/kmodes（GitHub README 與原始碼）
- URL: https://github.com/nicodv/kmodes
- 講義頁: p.92（錨文字：「Use k-prototypes」，第 3 點「Use k-prototypes to directly cluster the mixed data」）
- 抓取狀態: OK（`curl` 取 `raw.githubusercontent.com/nicodv/kmodes/master/README.rst`，HTTP 200；master HEAD 61265b159e8a33af779fba005912a5185fd82078（2024-01-17）。另讀 `kmodes/kprototypes.py` 的 docstring 與 gamma 設定、`kmodes/util/dissim.py` 的函式清單）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- Python 實作 k-modes 與 k-prototypes，介面仿 scikit-learn。
- 「k-modes is used for clustering categorical variables. It defines clusters based on the number of matching categories between data points.」對照 k-means 以 Euclidean 距離處理數值資料。
- 「The k-prototypes algorithm combines k-modes and k-means and is able to cluster mixed numerical / categorical data.」
- 實作：k-modes（Huang 1997、1998）、以密度初始化的 k-modes（Cao 2009）、k-prototypes（Huang 1997）。
- 用法：`KModes(n_clusters=4, init='Huang', n_init=5)`；k-prototypes 用 `KPrototypes().fit_predict(X, categorical=[1, 2])` 指定哪些欄是類別，其餘視為數值。
- 原始碼：類別相異度預設 `matching_dissim`（$\sum_j\mathbb 1[a_j\ne b_j]$，即 Hamming／simple matching）；另有 `jaccard_dissim_binary`、`jaccard_dissim_label`、`euclidean_dissim`、`ng_dissim`。`KPrototypes` 預設 `init='Cao'`、`n_init=10`、`gamma=None`；總成本為 `num_costs + gamma * cat_costs`；`gamma` 為 None 時自動設為 `0.5 * np.mean(Xnum.std(axis=0))`（數值欄標準差平均的一半）。
- FAQ：不接受 NaN；初始化失敗時（「Clustering algorithm could not initialize」）建議減少群數、檢查資料、清理與標準化、提高列數對欄數比。

## 對教學頁面有用的點
- 支持講義 p.92 第 3 點：k-prototypes 的相異度 $d(x,y)=\sum_{\text{num}}(x_j-y_j)^2+\gamma\sum_{\text{cat}}\mathbb 1[x_j\ne y_j]$，中心是「數值欄平均＋類別欄眾數」。
- 可提醒：$\gamma$ 決定數值與類別的相對權重，預設值依數值欄的標準差而定，所以數值欄是否先標準化會改變結果。
- 與 Nature 論文的關係：該論文測的是 R 的 `clustMixType::kproto`，不是這個 Python 套件；結論可參考但不能直接當作本套件的效能證據。
