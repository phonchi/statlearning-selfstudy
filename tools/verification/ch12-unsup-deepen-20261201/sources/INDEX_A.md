# A 組來源索引：PCA 與矩陣補全（講義 p.9–38）

讀取日期：2026-12-01。下載的原始檔放在 scratchpad `srcA/`（暫存，不屬於 repo）。

| 檔案 | URL | 講義頁 | 狀態 |
|---|---|---|---|
| [tds-pca-tsne.md](tds-pca-tsne.md) | https://towardsdatascience.com/visualising-high-dimensional-datasets-using-pca-and-t-sne-in-python-8ef87e7915b | p.9 | 失敗：Cloudflare 403（curl 與 WebFetch 皆然；Wayback 有 2021-01-08 快照，但抓取被權限拒絕）；只讀到 Built In 轉載版（2022 發表、2025 更新），數字皆標為「非原 URL」 |
| [se153928-pc-scores-uncorrelated.md](se153928-pc-scores-uncorrelated.md) | https://stats.stackexchange.com/questions/153928/why-are-principal-component-scores-uncorrelated | p.12 | OK（SE API；1 則回答＋1 則留言） |
| [se123318-n-minus-1-pcs.md](se123318-n-minus-1-pcs.md) | https://stats.stackexchange.com/questions/123318/why-are-there-only-n-1-principal-components-for-n-data-if-the-number-of-dime | p.12 | OK（SE API；2 則回答＋5 則留言） |
| [islp-usarrests.md](islp-usarrests.md) | https://islp.readthedocs.io/en/latest/datasets/USArrests.html | p.14 | OK（RTD `latest`，沒有固定版號） |
| [se32174-maxvar-minerror.md](se32174-maxvar-minerror.md) | https://stats.stackexchange.com/questions/32174/pca-objective-function-what-is-the-connection-between-maximizing-variance-and-m | p.20 | OK（SE API；1 則回答＋6 則留言） |
| [se93845-pca-cross-validation.md](se93845-pca-cross-validation.md) | https://stats.stackexchange.com/questions/93845/how-to-perform-cross-validation-for-pca-to-determine-the-number-of-principal-com | p.22 | OK（SE API；2 則回答＋4 則留言；回答內連到的 Bro 2008 與 Williams 2018 未讀） |
| [springer-gic-pca-rank.md](springer-gic-pca-rank.md) | https://link.springer.com/article/10.1007/s00362-021-01276-7 | p.22 | 部分／替代：Springer 出現 JS 挑戰頁；實讀 arXiv:2004.13914v2（§1–3.2、§4.3、§6 細讀；§3.3、§4.1–4.2 略讀；§5 未讀）；書目資料以 Crossref 核對 |
| [se134282-svd-pca.md](se134282-svd-pca.md) | https://stats.stackexchange.com/questions/134282/relationship-between-svd-and-pca-how-to-use-svd-to-perform-pca | p.25 | OK（SE API；5 則回答全讀；題目留言未抓） |
| [matrix-cookbook.md](matrix-cookbook.md) | https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf | p.26 | OK（2012-11-15 版；只讀相關式：(11)–(17)、(67)、(69)–(98)、(99)–(123)、(276)–(296)；式 (95) 有筆誤） |
| [wilkinson-pca-proofs.md](wilkinson-pca-proofs.md) | https://rich-d-wilkinson.github.io/MATH3030/4.2-pca-a-formal-description-with-proofs.html | p.27 | OK（整頁讀完；頁面沒有版本或日期） |
| [fastai-randomized-svd.md](fastai-randomized-svd.md) | https://github.com/fastai/numerical-linear-algebra | p.28 | OK（nb2 的 Randomized SVD 各節，檔案 commit `ee8fe325`；nb3 相關段落；repo HEAD `694453e1`） |
| [wikipedia-matrix-completion.md](wikipedia-matrix-completion.md) | https://en.wikipedia.org/wiki/Matrix_completion | p.34 | OK（raw wikitext；revid 1387766076，2026-11-25） |

## 跨來源注意事項
- **分母**：講義（p.11、p.20、p.25、p.28）、ISLP（式 12.8–12.11）、Wilkinson 都用 $1/n$；SE 32174、134282、153928 與 sklearn（SE 612674 回答的數值驗證）用 $n-1$。特徵向量相同，特徵值差 $n/(n-1)$ 倍，PVE 不變。
- **中心化前提**：講義 p.25 寫 $S=X^\top X/n=\sum(x_i-\bar x)(x_i-\bar x)^\top/n$，p.28 寫 $S=X^\top X/n=VD^2V^\top/n$，兩處都沒有說 $X$ 已中心化。
- **ISLP 對照**：本組以本機 `/home/phonchi/statslearning/ISLP_website.pdf`（經 `pdftotext`）核對了 12.2.3 節（PVE 式 12.8–12.11）、12.2.4 節（Deciding How Many Principal Components to Use）與 12.3 節（Algorithm 12.1、註腳 5–6、missing at random、選 $M$ 的方法）；其他 ISLP 段落未核對。
