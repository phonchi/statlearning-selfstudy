# 4.2 PCA: a formal description with proofs（Richard Wilkinson, MATH3030 Multivariate Analysis 線上講義，GitHub Pages）
- URL: https://rich-d-wilkinson.github.io/MATH3030/4.2-pca-a-formal-description-with-proofs.html
- 講義頁: p.27（deck12_links.tsv 中錨文字為空；連結附在「$v_1$ must be an eigenvector … additional principal components in an incremental fashion」那一頁）
- 抓取狀態: OK（`curl -sL` HTTP 200，82 KB；bookdown 頁面沒有版本號或更新日期；整頁讀完：開頭定義、Proposition 4.1–4.3 及證明、§4.2.1–4.2.5 含足球例子、R vs S、Population PCA、變數變換）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 記號：$\mathbf S=\frac1n\mathbf X^\top\mathbf H\mathbf X$（$\mathbf H$ 為 centering matrix，**分母為 $n$**），譜分解 $\mathbf S=\mathbf V\boldsymbol\Lambda\mathbf V^\top=\sum_j\lambda_j\mathbf v_j\mathbf v_j^\top$。若 $\mathrm{rank}(\mathbf S)=r<p$，則 $\lambda_{r+1}=\dots=\lambda_p=0$。
- 依序定義第 $j$ 個 PC（式 4.3–4.4）：
  $$\max_{\|\mathbf u\|=1}\mathbf u^\top\mathbf S\mathbf u\quad\text{s.t.}\quad\mathbf v_k^\top\mathbf u=0,\;k=1,\dots,j-1 .$$
- **Proposition 4.1**：最大值為 $\lambda_j$，在 $\mathbf u=\mathbf v_j$ 時達到。證明：$j=1$ 時 Lagrangian $\mathbf u^\top\mathbf S\mathbf u+\lambda(1-\mathbf u^\top\mathbf u)$，微分得 $\mathbf S\mathbf u=\lambda\mathbf u$。第 $j$ 步用
  $$\mathcal L=\mathbf u^\top\mathbf S\mathbf u+\lambda(1-\mathbf u^\top\mathbf u)+\sum_{k<j}\mu_k(0-\mathbf u^\top\mathbf v_k),$$
  微分得 $2\mathbf S\mathbf u-2\lambda\mathbf u-\sum_k\mu_k\mathbf v_k=0$。左乘 $\mathbf v_l^\top$，利用 $\mathbf v_l^\top\mathbf S\mathbf u=\lambda_l\mathbf v_l^\top\mathbf u=0$ 與 $\mathbf v_l^\top\mathbf v_k=\delta_{lk}$，推得 $\mu_l=0$。所以仍有 $\mathbf S\mathbf u=\lambda\mathbf u$，且 $\mathbf u$ 必須與前面的方向正交，因此取 $\mathbf v_j$。
- 得分 $y_{ij}=\mathbf v_j^\top(\mathbf x_i-\bar{\mathbf x})$；矩陣形式 $\mathbf Y=\mathbf H\mathbf X\mathbf V$；若 $\tilde{\mathbf X}=\mathbf H\mathbf X=\mathbf U\boldsymbol\Sigma\mathbf V^\top$，則 $\mathbf Y=\tilde{\mathbf X}\mathbf V=\mathbf U\boldsymbol\Sigma$。
- **Proposition 4.2**：
  1. 得分的樣本平均為 $\mathbf 0$。證明：$\bar{\mathbf y}=\frac1n\mathbf V^\top\sum_i(\mathbf x_i-\bar{\mathbf x})=\mathbf 0$。
  2. 得分的樣本共變異數為 $\boldsymbol\Lambda=\mathrm{diag}(\lambda_1,\dots,\lambda_p)$：第 $j$ 個得分的變異為 $\lambda_j$，不同得分不相關。證明：$\frac1n\sum_i\mathbf y_i\mathbf y_i^\top=\mathbf V^\top\mathbf S\mathbf V=\boldsymbol\Lambda$。
  3. 變異遞減：$\mathbf v_1^\top\mathbf S\mathbf v_1\ge\dots\ge\mathbf v_p^\top\mathbf S\mathbf v_p\ge0$。
  4. 變異總和＝$\mathrm{tr}(\mathbf S)=\sum\lambda_j$。
  5. 變異乘積＝$|\mathbf S|$。
- PVE：$\lambda_j/(\lambda_1+\dots+\lambda_p)$。選數目的經驗法則：累積解釋 90%，或保留特徵值高於平均者（「retaining PCs where the eigenvalue is above the average」）。
- 足球例子（2019–20 英超，W、D、L、G、GA、GD 共 6 個變數）：$\mathbf S$ 有兩個（數值上）為 0 的特徵值，因為 $W+D+L=38$、$GD=G-GA$。PVE 為 0.939、0.052、0.00583、0.00334、≈0、≈0。改用相關矩陣 $\mathbf R$ 後 $\Lambda=(4.51,1.25,0.156,0.0863,\approx0,\approx0)$，PC1 的 loadings 較平均。
- R vs S：「PCA based on $\mathbf R$ (but not $\mathbf S$) is scale invariant, whereas PCA based on $\mathbf S$ is invariant under orthogonal rotation.」並說明 R 的 `prcomp` 用 $n-1$。
- **Population PCA（Proposition 4.3）**：$Y_j=\check{\mathbf v}_j^\top(\mathbf x-\boldsymbol\mu)$，$E(Y_j)=0$，$\mathrm{Var}(Y_j)=\check\lambda_j$，$\mathrm{Cov}(Y_j,Y_k)=0$。
- 變換：加常數，PC 不變；尺度變換 $\mathbf z=\mathbf D\mathbf x$，$\mathbf S\to\mathbf D\mathbf S\mathbf D$，PC 會改變；正交變換 $\mathbf z=\mathbf A\mathbf x$，特徵值與得分不變，方向變成 $\mathbf A\mathbf v_j$（equivariant）。

## 對教學頁面有用的點
- **第二主成分的正交限制**：Proposition 4.1 的歸納證明把「加上正交限制後，Lagrange 乘數 $\mu_l$ 全為 0，所以解仍是特徵向量」寫得很清楚，可以直接支持講義 p.27「amongst all possible directions orthogonal to those already considered」。
- 但證明最後一步「we must choose $\mathbf u=\mathbf v_j$」只是點到為止：嚴格來說，要說明在與 $\mathbf v_1,\dots,\mathbf v_{j-1}$ 正交的單位特徵向量中，$\mathbf u^\top\mathbf S\mathbf u=\lambda$ 最大者為 $\lambda_j$；若有重根，解不唯一。頁面若要嚴謹，需補這一句。
- **為何得分平均為 0、為何不相關**：Proposition 4.2 的第 1、2 點正是這兩個問題的完整答案，而且分母用 $1/n$，和講義、ISLP 一致，可以直接引用。
- 「$\mathbf Y=\mathbf U\boldsymbol\Sigma$」與講義 p.28「Scores are $XV=UD$」一致。
- R vs S 的段落與足球例子可以支持講義 p.23「Scaling of the variables matters」。
- 頁面本身的小錯誤（引用時要避開）：
  - 足球例子說「reducing the dimension of our data set from $p=5$ to $p=2$」，但變數有 6 個（W、D、L、G、GA、GD）。
  - Proposition 4.2 證明中寫成 $(\mathbf x_i-\mathbf x)^\top$，少了 bar。
  - 開頭寫「$\lambda_1\ge\lambda_2\ge\lambda_p\ge0$」，少了省略號。
  - 「Proof. For i.」之後第 3、4 項的條列編號在 HTML 轉文字後遺失，不影響內容。
