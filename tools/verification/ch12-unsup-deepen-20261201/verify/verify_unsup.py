"""第 12 章改寫的數學核驗（2026-12-01）。用法：
  conda run -n m524 python tools/verification/ch12-unsup-deepen-20261201/verify/verify_unsup.py | tee …/verify_unsup.log
每一項印 PASS／FAIL；有 FAIL 時結束碼為 1。資料一律固定種子。
"""
import itertools
import math
import sys

import numpy as np
from scipy.cluster.hierarchy import linkage
from scipy.special import comb
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from statsmodels.datasets import get_rdataset

R = []


def check(name, ok, detail=""):
    R.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


rng = np.random.default_rng(20261201)

# ── PCA ─────────────────────────────────────────────────────────────
US = get_rdataset("USArrests").data.values.astype(float)
X = StandardScaler().fit_transform(US)          # 置中＋標準化（Lab 的做法）
n, p = X.shape
S = X.T @ X / n                                 # 講義 p.25 的 1/n
lam, V = np.linalg.eigh(S)
lam, V = lam[::-1], V[:, ::-1]
Z = X @ V
check("得分平均為 0（置中後）", np.allclose(Z.mean(0), 0, atol=1e-12))
check("Var(Z_m)=λ_m（1/n 慣例）", np.allclose((Z ** 2).mean(0), lam))
check("得分兩兩不相關", np.allclose(np.cov(Z.T, bias=True) - np.diag(lam), 0, atol=1e-12))
for M in range(1, p + 1):
    Xh = Z[:, :M] @ V[:, :M].T
    lhs = (X ** 2).sum() / n
    rhs = (Z[:, :M] ** 2).sum() / n + ((X - Xh) ** 2).sum() / n
    check(f"式 12.11 變異分解 M={M}", abs(lhs - rhs) < 1e-12, f"{lhs:.6f} = {rhs:.6f}")
pve = lam / lam.sum()
check("PVE 與 lab 儲存格 39 相同", np.allclose(pve, [0.62006039, 0.24744129, 0.0891408, 0.04335752], atol=1e-7))
check("前兩個累積 PVE = 1 − RSS/TSS", abs(pve[:2].sum() - (1 - ((X - Z[:, :2] @ V[:, :2].T) ** 2).sum() / (X ** 2).sum())) < 1e-12)
check("第四個 PVE 不到第三個的一半", pve[3] < pve[2] / 2, f"{pve[3]:.4f} vs {pve[2]:.4f}")
# sklearn 用 n−1
sk = PCA().fit(X)
check("sklearn explained_variance_ = λ·n/(n−1)", np.allclose(sk.explained_variance_, lam * n / (n - 1)))
check("sklearn explained_variance_ratio_ 不受分母影響", np.allclose(sk.explained_variance_ratio_, pve))
# SVD
U, d, Vt = np.linalg.svd(X, full_matrices=False)
check("得分 XV = UD", np.allclose(np.abs(X @ Vt.T), np.abs(U * d)))
check("S = V D²/n Vᵀ", np.allclose(S, Vt.T @ np.diag(d ** 2 / n) @ Vt))
# Rayleigh quotient
vs = rng.normal(size=(20000, p))
rq = np.einsum("ij,jk,ik->i", vs, S, vs) / (vs ** 2).sum(1)
check("Rayleigh quotient 的最大值 ≤ λ₁ 且在 v₁ 達到", rq.max() <= lam[0] + 1e-12 and abs(V[:, 0] @ S @ V[:, 0] - lam[0]) < 1e-12)
check("Rayleigh quotient 對縮放不變", abs((3 * V[:, 0]) @ S @ (3 * V[:, 0]) / 9 - lam[0]) < 1e-12)
# 第二主成分：加正交限制後 Lagrange 乘數 γ = 0
v2 = V[:, 1]
grad = 2 * S @ v2 - 2 * lam[1] * v2           # 若 γ=0，駐點條件應為 0
check("第二主成分的正交乘數為 0（Sv₂=λ₂v₂）", np.allclose(grad, 0, atol=1e-12))
# 秩上限 min(n−1, p)：n=5, p=10
Xs = rng.normal(size=(5, 10)); Xs -= Xs.mean(0)
check("置中後秩 ≤ n−1（n=5, p=10）", np.linalg.matrix_rank(Xs) == 4)
# 主成分直線通過中心：固定方向，最佳截距為平均
Y = rng.normal(size=(40, 3)) @ np.diag([3, 1, .5]) + np.array([5., -2, 1])
v = np.linalg.eigh(np.cov(Y.T))[1][:, -1]
P_ = np.eye(3) - np.outer(v, v)
loss = lambda a: (((Y - a) @ P_) ** 2).sum()
check("固定方向時最佳直線通過 x̄", all(loss(Y.mean(0)) <= loss(Y.mean(0) + rng.normal(size=3)) for _ in range(200)))
# Eckart–Young：截斷 SVD 不輸給隨機 rank-2 近似
Xr = U[:, :2] * d[:2] @ Vt[:2]
best = ((X - Xr) ** 2).sum()
rand = min(((X - (X @ Q @ Q.T)) ** 2).sum() for Q in (np.linalg.qr(rng.normal(size=(p, 2)))[0] for _ in range(500)))
check("截斷 SVD 是最佳 rank-2 近似", best <= rand + 1e-12 and abs(best - (d[2:] ** 2).sum()) < 1e-10)
# 因子不唯一：AR、BR^{-T}
A, B = U[:, :2] * d[:2], Vt[:2].T
Rm = rng.normal(size=(2, 2))
check("(AR)(BR^{-T})ᵀ = ABᵀ", np.allclose((A @ Rm) @ (B @ np.linalg.inv(Rm).T).T, A @ B.T))
# randomized SVD（Halko 式）
Big = rng.normal(size=(400, 8)) @ rng.normal(size=(8, 300)) + 0.01 * rng.normal(size=(400, 300))
Om = rng.normal(size=(300, 8 + 10))
Qb, _ = np.linalg.qr(Big @ Om)
Ub, db, Vbt = np.linalg.svd(Qb.T @ Big, full_matrices=False)
d_true = np.linalg.svd(Big, compute_uv=False)
check("randomized SVD 的前 8 個奇異值相對誤差 < 1e-3", np.max(np.abs(db[:8] - d_true[:8]) / d_true[:8]) < 1e-3)

# ── 矩陣補全（演算法 12.1）：觀測格目標不增 ─────────────────────────────
Xc = X.copy()
miss = np.zeros_like(Xc, bool)
rows = rng.choice(n, 20, replace=False)
miss[rows, rng.integers(0, p, 20)] = True
Xh = Xc.copy(); Xh[miss] = np.nanmean(np.where(miss, np.nan, Xc), 0)[np.where(miss)[1]]
obj = []
for _ in range(30):
    Uu, dd, VV = np.linalg.svd(Xh, full_matrices=False)
    L = Uu[:, :1] * dd[:1] @ VV[:1]
    Xh[miss] = L[miss]
    obj.append(((Xc - L)[~miss] ** 2).mean())
check("演算法 12.1 觀測格目標單調不增", all(b <= a + 1e-12 for a, b in zip(obj, obj[1:])))

# ── t-SNE ──────────────────────────────────────────────────────────
check("SNE 單項 0.8·ln(0.8/0.2) = 1.11", abs(0.8 * math.log(4) - 1.109) < 1e-3)
check("SNE 單項 0.2·ln(0.2/0.8) = −0.277", abs(0.2 * math.log(0.25) + 0.277) < 1e-3)
pr = np.array([0.8, 0.2]); qr = np.array([0.2, 0.8])
check("同一列兩項合計（整個 KL）> 0", (pr * np.log(pr / qr)).sum() > 0)
check("perplexity：均勻分在 8 點時 2^H = 8", abs(2 ** (-(np.full(8, 1 / 8) * np.log2(1 / 8)).sum()) - 8) < 1e-12)

m = 7
Yt = rng.normal(size=(m, 2))
Pm = rng.random((m, m)); np.fill_diagonal(Pm, 0); Pm = (Pm + Pm.T); Pm /= Pm.sum()


def kl(Y):
    W = 1 / (1 + ((Y[:, None] - Y[None]) ** 2).sum(-1)); np.fill_diagonal(W, 0)
    Q = W / W.sum()
    mask = ~np.eye(m, dtype=bool)
    return (Pm[mask] * np.log(Pm[mask] / Q[mask])).sum()


def grad_correct(Y):
    diff = Y[:, None] - Y[None]
    W = 1 / (1 + (diff ** 2).sum(-1)); np.fill_diagonal(W, 0)
    Q = W / W.sum()
    return 4 * (((Pm - Q) * W)[:, :, None] * diff).sum(1), Q, W


def grad_extra_q(Y):            # 多乘一個 q_ij 的寫法
    g, Q, W = grad_correct(Y)
    diff = Y[:, None] - Y[None]
    return 4 * (((Pm - Q) * Q * W)[:, :, None] * diff).sum(1)


fd = np.zeros_like(Yt); eps = 1e-6
for i in range(m):
    for k in range(2):
        E = np.zeros_like(Yt); E[i, k] = eps
        fd[i, k] = (kl(Yt + E) - kl(Yt - E)) / (2 * eps)
gC, Q, W = grad_correct(Yt)
check("梯度 4Σ(p−q)(y_i−y_j)(1+d²)⁻¹ 與中央差分一致", np.abs(gC - fd).max() < 1e-7, f"max diff {np.abs(gC - fd).max():.2e}")
check("多乘一個 q_ij 的寫法與中央差分不一致", np.abs(grad_extra_q(Yt) - fd).max() > 1e-3)
Zg = W.sum()
diff = Yt[:, None] - Yt[None]
attr = 4 * ((Pm * Q * Zg)[:, :, None] * diff).sum(1)
rep = 4 * ((Q ** 2 * Zg)[:, :, None] * diff).sum(1)
check("梯度 = 4[Σ p q Z (y_i−y_j) − Σ q² Z (y_i−y_j)]（Z 全域）", np.allclose(gC, attr - rep))
Zrow = W.sum(1)
check("Z 若改成每列總和，吸引／斥力分解不再等於梯度",
      not np.allclose(gC, 4 * ((Pm * Q * Zrow[:, None])[:, :, None] * diff).sum(1) - 4 * ((Q ** 2 * Zrow[:, None])[:, :, None] * diff).sum(1)))
Qrow = W / W.sum(1, keepdims=True)
check("每列正規化的 q 總和為 n，不是 1", abs(Qrow.sum() - m) < 1e-12)
Y1 = Yt - 0.5 * ((Pm - Q) * Q * Zg)[:, :, None].__mul__(diff).sum(1)   # p.47：−h，α=1
check("p.47 的 −h 更新（小步）使 KL 下降", kl(Y1) < kl(Yt))
Y2 = Yt + 0.5 * ((Pm - Q) * Q * Zg)[:, :, None].__mul__(diff).sum(1)
check("改成 +h 則 KL 上升", kl(Y2) > kl(Yt))
a12 = 4 * ((12 * Pm * Q * Zg)[:, :, None] * diff).sum(1)
check("α 只放大吸引項：α=12 時吸引向量恰為 12 倍、斥力不變", np.allclose(a12, 12 * attr))

# ── K-means ────────────────────────────────────────────────────────
C = rng.normal(size=(9, 3))
lhs = sum(((C[i] - C[j]) ** 2).sum() for i in range(9) for j in range(9)) / 9
rhs = 2 * ((C - C.mean(0)) ** 2).sum()
check("式 12.18：群內兩兩距離／|C| = 2 × 到群心距離", abs(lhs - rhs) < 1e-10)
rk = np.random.default_rng(1)                  # 獨立種子；演算法 12.2 假設各群非空
Xk = np.vstack([rk.normal(c, .6, (30, 2)) for c in ((0, 0), (3, 0), (0, 3))])
lab_ = rk.integers(0, 3, len(Xk)); hist = []
for _ in range(20):
    assert all((lab_ == k).any() for k in range(3)), "出現空群"
    cen = np.array([Xk[lab_ == k].mean(0) for k in range(3)])
    hist.append(sum(((Xk[lab_ == k] - cen[k]) ** 2).sum() for k in range(3)))
    lab_ = ((Xk[:, None] - cen[None]) ** 2).sum(-1).argmin(1)
    hist.append(sum(((Xk[lab_ == k] - cen[k]) ** 2).sum() for k in range(3)))
check("K-means 目標單調不增", all(b <= a + 1e-9 for a, b in zip(hist, hist[1:])))


def stirling2(nn, k):
    return sum((-1) ** j * comb(k, j, exact=True) * (k - j) ** nn for j in range(k + 1)) // math.factorial(k)


check("n=10、K=3：非空、不計編號的分割數 S(10,3)=9330，而 Kⁿ=59049", stirling2(10, 3) == 9330)
check("S(n,K)·K! ≤ Kⁿ（Kⁿ 是允許空群的有標號指派數）", stirling2(10, 3) * 6 <= 3 ** 10)

# ── Ward 增量 ──────────────────────────────────────────────────────
Aa, Bb = rng.normal(size=(5, 2)), rng.normal(2, 1, size=(7, 2))
ss = lambda G: ((G - G.mean(0)) ** 2).sum()
inc = ss(np.vstack([Aa, Bb])) - ss(Aa) - ss(Bb)
form = 5 * 7 / 12 * ((Aa.mean(0) - Bb.mean(0)) ** 2).sum()
check("Ward：合併後平方和增量 = |A||B|/(|A|+|B|)·‖x̄_A−x̄_B‖²", abs(inc - form) < 1e-10)
two = np.vstack([Aa.mean(0, keepdims=True), Bb.mean(0, keepdims=True)])
# scipy 的 Ward 高度 = sqrt(2·增量)；只有兩個單點群時可直接比對
pts2 = rng.normal(size=(2, 2))
check("scipy ward 的高度 = sqrt(2·增量)（兩個單點群）",
      abs(linkage(pts2, "ward")[0, 2] - math.sqrt(2 * (0.5 * ((pts2[0] - pts2[1]) ** 2).sum()))) < 1e-12)

# ── 襪子與電腦（元件資料）：加入離群值後的 2-means 全域最佳 ─────────────
socks = [8, 11, 7, 6, 5, 6, 7, 8, 60]; comp = [0, 0, 0, 0, 1, 1, 1, 1, 0]


def best2(a, b):
    nn = len(a); best = None
    for mask in range(1, 2 ** (nn - 1)):
        G = [[i for i in range(nn) if (mask >> i) & 1], [i for i in range(nn) if not (mask >> i) & 1]]
        w = 0
        for g in G:
            ca = sum(a[i] for i in g) / len(g); cb = sum(b[i] for i in g) / len(g)
            w += sum((a[i] - ca) ** 2 + (b[i] - cb) ** 2 for i in g)
        if best is None or w < best[0]:
            best = (w, sorted(len(g) for g in G))
    return best[1]


sa, sb = np.std(socks, ddof=1), np.std(comp, ddof=1)
check("襪子例＋離群值：原始次數是 1 對 8", best2(socks, comp) == [1, 8])
check("襪子例＋離群值：標準化是 4 對 5", best2([(v - np.mean(socks)) / sa for v in socks], [(v - np.mean(comp)) / sb for v in comp]) == [4, 5])
check("襪子例＋離群值：金額尺度是 4 對 5", best2([2 * v for v in socks], [1400 * v for v in comp]) == [4, 5])

print(f"\n{sum(R)}/{len(R)} PASS")
sys.exit(0 if all(R) else 1)
