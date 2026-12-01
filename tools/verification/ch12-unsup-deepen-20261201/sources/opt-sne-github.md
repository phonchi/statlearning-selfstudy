# opt-SNE（omiq-ai/Multicore-opt-SNE GitHub README）
- URL: https://github.com/omiq-ai/Multicore-opt-SNE
- 講義頁: p.50（錨文字：「opt-SNE」，在 "A heuristic suggested in opt-SNE is to set the learning rate to the sample size divided by the early exaggeration factor"）
- 抓取狀態: OK。repo 頁 HTTP 200；README 以 `raw.githubusercontent.com/omiq-ai/Multicore-opt-SNE/HEAD/README.md` 取得全文讀過。GitHub API：最後 push 2022-06-23、未封存、37 stars。未讀 bioRxiv 預印本或 Nature Communications 正式版（Belkina et al. 2019, 10:5415）。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 定位："a modified version of t-SNE that enables high-quality embeddings in the optimal amount of compute time without having to empirically tune algorithm parameters"。fork 自 Ulyanov 的 Multicore-TSNE（其本身改自 vdM 的 bhtsne）。
- 自動決定三件事："1) initial learning rate 2) number of iterations spent in early exaggeration 3) number of total iterations"。
- **學習率公式（原句）**："calculate the optimal initial learning rate (aka 'eta') based on the number of observations … The value is given by the number of observations divided by the early exaggeration factor, which in most implementations is 12 by default." 即 $\eta=N/\alpha$（α=12 時 $\eta=N/12$）。
- **何時結束 early exaggeration**：監控 KL divergence 的相對變化率（KLDRC），"When this maximum is reached, the run switches out of early exaggeration."
- **何時停止**："the KLD difference is used to stop the run. This happens when the difference from one iteration to the next is less than the current KLD divided by a constant which can be overridden by the user."
- 宣稱效益："High-quality embeddings ~2-5x faster"、可處理 5.2×10⁶ 與 2×10⁷ 點、"Improved local structure resolution"。
- 經驗："tweaking the other arguments to t-SNE (at least in context of single-cell data), doesn't meaningfully change results"；建議不要改 `theta`。
- 註記：KLDRC 在 Multicore t-SNE 與 BH t-SNE 的行為不同（前者早期振盪大），論文圖是用 BH 實作做的。
- 參數：`--learning_rate`、`--n_iter_early_exag`、`--n_iter`、`--perp`、`--theta`（"aka 'angle'"）、`--early_exaggeration`、`--optsne_end` 等。

## 對教學頁面有用的點
- 講義 p.50 的「learning rate = sample size / early exaggeration factor」與本 README 一致，出處可標 Belkina et al. (2019) opt-SNE。
- 要補一個慣例：README 沒有談因子 4；但 opt-SNE fork 自 Multicore-TSNE／bhtsne，而 Kobak & Berens 指出 bhtsne 系列 "omitted factor 4 in the gradient equation"，因此**推論** opt-SNE 的學習率也是不含 4 的定義（未讀程式碼確認）。sklearn 含 4，所以 sklearn 的 `learning_rate='auto'` 是 `max(N/early_exaggeration/4, 50)`（sklearn TSNE 文件），等價於 opt-SNE 的 N/12。Kobak & Berens 也明寫 sklearn 要用 n/48。
- 「early exaggeration 跑多久」不必固定 250 輪：opt-SNE 用 KL 變化率的峰值決定，可作為講義 p.49 第 2 點的延伸。smallvis 的 opt-SNE 實驗則發現在小資料上效果不大（見 `smallvis-site.md`）。
- 學習率太小／太大的後果講義已寫（sklearn 用語）；opt-SNE 補上「大資料要大學習率」的理由。
