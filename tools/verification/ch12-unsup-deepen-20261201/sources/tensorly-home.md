# TensorLy: Tensor Learning in Python（官方首頁）
- URL: http://tensorly.org/stable/index.html
- 講義頁: p.96（錨文字：投影片上印出的 URL，在「Additional topics → Tensor decomposition」下）
- 抓取狀態: OK（`curl`，HTTP 200；首頁全讀。另讀 User Guide「4. Tensor decomposition」頁 http://tensorly.org/stable/user_guide/tensor_decomposition.html（非講義連結，HTTP 200，© 2016–2024）的文字部分）
- 讀取日期: 2026-12-01

## 重點（中文撰寫，術語保留原文）
- 首頁：open source（BSD）、pure Python；backend 可切換 NumPy、PyTorch、TensorFlow、JAX、CuPy、PaddlePaddle；涵蓋 tensor algebra、tensor decomposition、tensor regression；另有 TensorLy-Torch（tensorized deep learning）。引用 Kossaifi, Panagakis, Anandkumar, Pantic (2019), JMLR 20(26):1–6。
- User Guide 的 tensor decomposition：
  - CP（CANDECOMP-PARAFAC）：「express the tensor as a sum of rank one tensors. That is, a sum of outer products of vectors.」rank-$r$ 的 `parafac` 回傳一組 factor matrices。
  - Tucker：「decomposes the tensor into a small core tensor and factor matrices. CP can be seen as a Tucker decomposition with a super-diagonal core.」
  - Tensor-train／MPS：$A[i_1,\dots,i_d]\approx\sum_{\alpha}G_1(i_1,\alpha_1)G_2(\alpha_1,i_2,\alpha_2)\cdots G_d(\alpha_{d-1},i_d)$，儲存與計算量對維度數為線性；矩陣情形等同 SVD。
  - 參考 Kolda & Bader (2009), SIAM Review 51(3):455–500。

## 對教學頁面有用的點
- 講義只列連結，沒有內容。若頁面要在收合區提一句：tensor decomposition 是 PCA／SVD 推廣到多維陣列（CP＝rank-1 張量之和；Tucker＝core tensor＋各 mode 的投影矩陣；TT 在矩陣情形退化成 SVD），可引用上方文字。
- 屬延伸主題，不在 ISLP 第 12 章範圍。
