# A generalized information criterion for high-dimensional PCA rank selection（Statistical Papers / Springer；實讀 arXiv 預印本）
- URL: https://link.springer.com/article/10.1007/s00362-021-01276-7
- 講義頁: p.22（錨文字：「quite challenge」，出現在「Information criterion can be used instead, however, in high dimensional setting the selection is quite challenge」）
- 抓取狀態: 部分／替代。Springer 頁面用 `curl` 拿到 HTTP 200，但內容是「Client Challenge / Please enable JavaScript」挑戰頁；WebFetch 被 303 轉到 `idp.springer.com/authorize`；`/content/pdf/...pdf` 回傳的也是 HTML，**期刊版未讀到**。
  Crossref API（HTTP 200）確認書目：Hung Hung, Su-Yun Huang, Ching-Kang Ing，*Statistical Papers* 63, 1295–1321，2022-01-10 出版（無摘要）。
  實際讀的是 **arXiv:2004.13914v2**（2020-08-05，stat.ME，PDF HTTP 200，經 `pdftotext`）。讀了摘要、§1、§2（AIC/BIC 回顧、GIC 推導、Theorem 1–2、式 (14)–(15)）、§3.1–3.2（Theorem 3–8、Remark 3）、§3.3 開頭（Theorem 9 前後）、§4.3 資料分析與 §6 結論；§3.3 其餘部分與 §4.1–4.2 模擬只用關鍵字略讀；§5 因素分析**未讀**。**下文的定理與式號都是 arXiv v2 的編號**，期刊版可能不同。
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 問題：決定 PCA 的 rank $r_0$，也就是共變異數矩陣中「dominant eigenvalues」的個數。模型為 generalized spiked covariance：$\lambda_1>\dots>\lambda_{r_0}\gg\lambda_{r_0+1}>\dots>\lambda_p$。
- 工作模型（式 3）：rank-$r$ simple spiked model $\Sigma_r=\Gamma_r\Lambda_r\Gamma_r^\top+\sigma_r^2(I_p-\Gamma_r\Gamma_r^\top)$，也就是尾端特徵值全部相等。MLE 為 $\hat\sigma_r^2=\frac1{p-r}\sum_{j>r}\hat\lambda_j$。
- AIC / BIC（式 7–9）：
  $$\hat r_{\rm AIC}=\arg\min_{r\le q}\Big\{\ln|\hat\Sigma_r|+\tfrac2n b_r\Big\},\quad \hat r_{\rm BIC}=\arg\min_{r\le q}\Big\{\ln|\hat\Sigma_r|+\tfrac{\ln n}{n}b_r\Big\},\quad b_r=pr-\tfrac{r(r+1)}2+r+1+p .$$
  兩者都用自由參數個數 $b_r$ 衡量複雜度；當尾端特徵值其實不相等（模型設定錯誤）時，$b_r$ 會低估複雜度。
- GIC（式 14–15）：把罰項換成依特徵值大小計算的 $\hat b_r^{\rm GIC}$：
  $$\hat b_r^{\rm GIC}=\binom r2+\sum_{j\le r}\sum_{\ell>r}\frac{\hat\lambda_\ell(\hat\lambda_j-\hat\sigma_r^2)}{\hat\sigma_r^2(\hat\lambda_j-\hat\lambda_\ell)}+r+\frac{\frac1{p-r}\sum_{j>r}\hat\lambda_j^2}{\big(\frac1{p-r}\sum_{j>r}\hat\lambda_j\big)^2}+p .$$
  分母中的 $(\hat\lambda_j-\hat\lambda_\ell)$ 會讓 GIC 避開「nearly multiple eigenvalues」的 rank。並且 $b_r^{\rm GIC}\ge b_r$（式 13）。
- 高維設定：條件 (C1)–(C4)，其中 (C2) 為 $p/n\to c\in(0,\infty)$；用 random matrix theory（generalized Marčenko–Pastur）定義 target rank $r_0$＝「distant spikes」的個數（Definition 1）。只有 $\psi'(\lambda_j)>0$ 的 spike 能與雜訊譜分開（Theorem 5）。
- **Theorem 7**：在 (C1)–(C4)、$q=o(p)$ 下，GIC 具 selection consistency 若且唯若 gap conditions (G1) $L^{\rm GIC}(\psi_{r_0}/\mu_H)<0$ 與 (G2) $L^{\rm GIC}(b/\mu_H)>0$ 成立，其中 $L^{\rm GIC}(u)=\ln u-(u-1)+2\kappa(u)$。
- Remark 3：$\lim P(\hat r_{\rm BIC}\le\hat r_{\rm GIC}\le\hat r_{\rm AIC})=1$，也就是 GIC 選出的大小介於 BIC 與 AIC 之間。
- 結論原句：「AIC requires the smallest size of $\psi_{r_0}/\mu_H$ … very sensitive to deviations in H」；「BIC … only identifies directions with strong signals」；「there is no definite choice among the three criteria GIC, AIC, and BIC.」
- simple spiked 情形（§3.3，Theorem 9 之前的正文）：在 (C5) 下 $\psi'(\lambda_j)>0$ 等價於 $\lambda_j>\sigma^2(1+\sqrt c)$，所以只有超過這個門檻的 spike 可辨識。（筆記者補充，未核對：這相當於文獻中常說的 BBP phase transition，論文此處沒有用這個名稱。）
- 資料例子（§4.3）：人體腸道菌與飲食資料，$n=91$、原始 301 個變數，先用 PCA 保留 99% 變異得到 $p=71$，再以 $q=20$ 選 rank：$\hat r_{\rm GIC}=7$、$\hat r_{\rm AIC}=12$、$\hat r_{\rm BIC}=4$。三個準則差很多。

## 對教學頁面有用的點
- 可以具體支持講義 p.22「高維時用資訊準則選維度很難」：(1) AIC/BIC 依賴「尾端特徵值相等」的假設，實務上常不成立；(2) 當 $p/n\to c>0$ 時，太弱的 spike（$\lambda\le\sigma^2(1+\sqrt c)$）在樣本特徵值中根本分不出來，所以「真正的 rank」本身要用 random matrix theory 重新定義；(3) 同一份資料上 AIC、GIC、BIC 分別選 12、7、4。
- 頁面可以用一句話總結：在高維情況下，BIC 偏保守（只抓強訊號）、AIC 偏寬鬆、GIC 介於兩者之間。作者自己的結論是「沒有絕對最佳」。這和 ISLP 12.2.4 節「no well-accepted objective way」的立場一致。
- 內容（random matrix theory、influence function）遠超出 ISLP 程度，頁面只宜放在收合區，用一兩句話帶過。
- 講義的「quite challenge」是英文文法錯誤（應為 quite challenging），頁面引述時不要照抄。
