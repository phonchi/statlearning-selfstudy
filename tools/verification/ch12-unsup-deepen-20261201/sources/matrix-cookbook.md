# The Matrix Cookbook（Petersen & Pedersen；University of Waterloo 鏡像）
- URL: https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf
- 講義頁: p.26（錨文字：「matrix cookbook)」，出現在「By setting the derivative with respect to $v_1$ equal to zero, we see that this quantity will have a stationary point when (c.f. matrix cookbook) $Sv_1=\lambda_1v_1$」）
- 抓取狀態: OK（`curl -sL` HTTP 200，692,685 bytes，72 頁；封面與頁尾「Version: November 15, 2012」，PDF CreationDate 2012-11-16。依指示只讀相關部分：§1.1 Trace（式 11–17）、§2.4 向量／純量形式的導數（式 69–98）、§2.5 trace 的導數（式 99–123）、§2.3 特徵值導數（式 67–68）、§5.2–5.3 特徵分解與 SVD（式 276–296）。式 (94)–(98) 另外把第 12 頁轉成圖片核對過，因為 `pdftotext` 的版面會亂掉）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
與講義 p.26 推導直接相關的式子（式號為 2012-11-15 版）：
- **(81)** $\dfrac{\partial\,\mathbf x^\top\mathbf B\mathbf x}{\partial\mathbf x}=(\mathbf B+\mathbf B^\top)\mathbf x$。當 $\mathbf B=S$ 對稱時，結果為 $2S\mathbf x$。
- **(69)** $\dfrac{\partial\,\mathbf x^\top\mathbf a}{\partial\mathbf x}=\dfrac{\partial\,\mathbf a^\top\mathbf x}{\partial\mathbf x}=\mathbf a$。
- **(96)–(98)** Gradient 與 Hessian：$f=\mathbf x^\top\mathbf A\mathbf x+\mathbf b^\top\mathbf x$，$\nabla_{\mathbf x}f=(\mathbf A+\mathbf A^\top)\mathbf x+\mathbf b$，$\dfrac{\partial^2f}{\partial\mathbf x\partial\mathbf x^\top}=\mathbf A+\mathbf A^\top$。
- **(94)–(95)** 比值的導數，也就是廣義 Rayleigh quotient：
  $$\frac{\partial}{\partial\mathbf x}\frac{(\mathbf A\mathbf x)^\top(\mathbf A\mathbf x)}{(\mathbf B\mathbf x)^\top(\mathbf B\mathbf x)}=2\frac{\mathbf A^\top\mathbf A\mathbf x}{\mathbf x^\top\mathbf B^\top\mathbf B\mathbf x}-2\frac{\mathbf x^\top\mathbf A^\top\mathbf A\mathbf x\,\mathbf B^\top\mathbf B\mathbf x}{(\mathbf x^\top\mathbf B^\top\mathbf B\mathbf x)^2}.$$
  **注意：原 PDF (95) 第一項的分母印成 $\mathbf x^\top\mathbf B\mathbf B\mathbf x$（看圖確認），應為 $\mathbf x^\top\mathbf B^\top\mathbf B\mathbf x$，屬於印刷筆誤。** 上式是更正後的寫法。
- Trace 恆等式：(12) $\mathrm{Tr}(\mathbf A)=\sum_i\lambda_i$；(14) $\mathrm{Tr}(\mathbf A\mathbf B)=\mathrm{Tr}(\mathbf B\mathbf A)$；(16) $\mathrm{Tr}(\mathbf A\mathbf B\mathbf C)=\mathrm{Tr}(\mathbf B\mathbf C\mathbf A)=\mathrm{Tr}(\mathbf C\mathbf A\mathbf B)$；(17) $\mathbf a^\top\mathbf a=\mathrm{Tr}(\mathbf a\mathbf a^\top)$。
- Trace 的導數：(108) $\dfrac{\partial}{\partial\mathbf X}\mathrm{Tr}(\mathbf X^\top\mathbf B\mathbf X)=\mathbf B\mathbf X+\mathbf B^\top\mathbf X$；(115) $\dfrac{\partial}{\partial\mathbf X}\mathrm{Tr}(\mathbf X^\top\mathbf X)=2\mathbf X$；(119) $\dfrac{\partial}{\partial\mathbf X}\mathrm{Tr}\big[(\mathbf A\mathbf X\mathbf B+\mathbf C)(\mathbf A\mathbf X\mathbf B+\mathbf C)^\top\big]=2\mathbf A^\top(\mathbf A\mathbf X\mathbf B+\mathbf C)\mathbf B^\top$。
- 特徵值的導數 (67)：$\mathbf A$ 實對稱、特徵值相異、$\mathbf v_i^\top\mathbf v_i=1$ 時，$\partial\lambda_i=\mathbf v_i^\top\partial(\mathbf A)\mathbf v_i$。
- §5.2–5.3：(281) $\mathrm{rank}(\mathbf A)=r\Rightarrow$ 至多 $r$ 個非零特徵值；(282) 對稱矩陣的特徵向量矩陣正交；(291)–(292) $\mathbf A=\mathbf U\mathbf D\mathbf V^\top$，$\mathbf U$＝$\mathbf A\mathbf A^\top$ 的特徵向量，$\mathbf D=\sqrt{\mathrm{diag}(\mathrm{eig}(\mathbf A\mathbf A^\top))}$，$\mathbf V$＝$\mathbf A^\top\mathbf A$ 的特徵向量。
- **Cookbook 沒有一條標名為「Rayleigh quotient」或「$\max_{\|x\|=1}x^\top Ax=\lambda_{\max}$」的條目**（在全文搜尋「Rayleigh」無結果）。

## 對教學頁面有用的點
- 講義 p.26 的推導用 (81) 就夠了（筆記者推導）：
  $$\frac{\partial}{\partial v}\big[v^\top Sv+\lambda(1-v^\top v)\big]=2Sv-2\lambda v=0\;\Rightarrow\;Sv=\lambda v .$$
  第二項用 (81) 取 $\mathbf B=\mathbf I$。
- Rayleigh quotient 路線（筆記者推導）：在 (94)–(95) 取 $\mathbf B=\mathbf I$，並令 $\mathbf A^\top\mathbf A=S$（$S$ 半正定，可寫成 $S=X^\top X/n$，即 $\mathbf A=X/\sqrt n$），則
  $$\nabla_v\frac{v^\top Sv}{v^\top v}=\frac{2}{v^\top v}\Big(Sv-\frac{v^\top Sv}{v^\top v}v\Big)=0\;\Rightarrow\;Sv=R(v)\,v ,$$
  也就是駐點必為特徵向量，值為對應的特徵值。這可以支持講義 p.26「or maximize the Rayleigh quotient」那一句。
- 多個方向一起做時，trace 形式 $\max_{W^\top W=I}\mathrm{Tr}(W^\top SW)$ 的梯度可用 (108)：$2SW$。配上 Lagrange 乘數矩陣得到 $SW=W\Lambda$。這和 SE 32174 的 trace 推導相通。
- 引用式號時要寫版本「2012-11-15」；網路上其他版本的式號可能不同。
- (95) 的筆誤若要寫進頁面，應改用更正後的式子並加註。
- Cookbook 在 §5.3.2–5.3.4 的記號和 (291) 不一致：那幾小節把 $\mathbf A\mathbf A^\top$ 的特徵向量叫 $\mathbf V$、寫成 $\mathbf A=\mathbf V\mathbf D\mathbf U^\top$。頁面引用時只用 (291)–(292)。
