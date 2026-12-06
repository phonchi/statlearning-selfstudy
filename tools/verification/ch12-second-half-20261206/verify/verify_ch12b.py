"""Numerical checks for the 2026-12-06 Chapter 12 second-half additions.

Run with the m524 env:  conda run -n m524 python verify_ch12b.py
Every claim or number added to the page from the student Q&A is checked here.
"""
import itertools
import numpy as np
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import pdist
from sklearn.cluster import KMeans, MiniBatchKMeans, HDBSCAN
from sklearn.datasets import make_blobs

results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


rng = np.random.default_rng(0)

# 1. W(C_k) = 2 * sum ||x - xbar||^2 = 2 (n_k - 1) * sum_j s_kj^2
X = rng.normal(size=(7, 3))
n = len(X)
W = sum(((X[i] - X[j]) ** 2).sum() for i in range(n) for j in range(n)) / n
wcss = ((X - X.mean(0)) ** 2).sum()
s2 = X.var(0, ddof=1).sum()
check("W(C) = 2*WCSS = 2(n-1)*sum s_j^2", np.allclose(W, 2 * wcss) and np.allclose(W, 2 * (n - 1) * s2),
      f"W={W:.4f}, 2WCSS={2*wcss:.4f}, 2(n-1)Σs²={2*(n-1)*s2:.4f}")


# 2. optimal inertia J*_K is non-increasing in K (exhaustive search, small n)
def best_inertia(X, K):
    best = np.inf
    for lab in itertools.product(range(K), repeat=len(X)):
        if len(set(lab)) < K:
            continue
        lab = np.array(lab)
        J = sum(((X[lab == k] - X[lab == k].mean(0)) ** 2).sum() for k in range(K))
        best = min(best, J)
    return best


X8 = rng.normal(size=(8, 2))
Js = [best_inertia(X8, K) for K in range(1, 6)]
check("J*_K non-increasing (n=8, K=1..5, exhaustive)", all(a >= b - 1e-12 for a, b in zip(Js, Js[1:])),
      ", ".join(f"{j:.3f}" for j in Js))
check("J*_n = 0", best_inertia(X8[:5], 5) == 0)

# 2b. a single K-means run can break monotonicity (five blobs; dataset seed 2)
r = np.random.default_rng(2)
C = r.uniform(-10, 10, size=(5, 2))
Xb, _ = make_blobs(n_samples=200, centers=C, cluster_std=r.uniform(0.3, 2, 5), random_state=2)
k2 = KMeans(2, n_init=30, random_state=0).fit(Xb).inertia_
k3 = KMeans(3, init="random", n_init=1, random_state=7).fit(Xb).inertia_
k3best = KMeans(3, n_init=30, random_state=0).fit(Xb).inertia_
check("one K=3 run (random init, seed 7) ends above the best K=2 run; best K=3 is below",
      k3 > k2 > k3best, f"K=2 best {k2:.1f}, K=3 seed7 {k3:.1f}, K=3 best {k3best:.1f}")

# 3. one-dimensional worked example {1,3,7,9}, centres 2 and 6
x = np.array([1., 3., 7., 9.])
J_before = ((x - np.array([2, 2, 2, 6])) ** 2).sum()  # 7 still assigned to centre 2
J_assign = sum(min((xi - 2) ** 2, (xi - 6) ** 2) for xi in x)
J_update = ((x[:2] - 2) ** 2).sum() + ((x[2:] - 8) ** 2).sum()
check("1-D example: 36 -> 12 -> 4", (J_before, J_assign, J_update) == (36, 12, 4),
      f"{J_before}, {J_assign}, {J_update}")


# 4. k-means++ D^2 sampling probabilities
def dsq_probs(X, centres):
    d2 = np.min(((X[:, None, :] - centres[None]) ** 2).sum(-1), axis=1)
    return d2 / d2.sum()


Xp = np.array([[0., 0.], [1., 0.], [10., 0.], [11., 0.]])
p = dsq_probs(Xp, Xp[[0]])
check("k-means++ second centre: P ∝ D^2", np.allclose(p, np.array([0, 1, 100, 121]) / 222),
      " ".join(f"{v:.3f}" for v in p))
check("sklearn KMeans default init is k-means++", KMeans().init == "k-means++")

# 5. per-centre learning rate 1/N_k is a running mean = SGD on 1/2||x-mu||^2
pts = rng.normal(size=(50, 2))
mu, N = np.zeros(2), 0
mu_sgd = np.zeros(2)
for t, xi in enumerate(pts, 1):
    N += 1
    eta = 1 / N
    mu = (1 - eta) * mu + eta * xi
    grad = mu_sgd - xi
    mu_sgd = mu_sgd - eta * grad
check("1/N_k update = running mean = SGD step", np.allclose(mu, pts.mean(0)) and np.allclose(mu, mu_sgd))
# sklearn's batch form: (N_old*mu + sum batch)/(N_old+b) equals sequential 1/N updates
mu0, N0 = np.array([1., 2.]), 7
batch = rng.normal(size=(5, 2))
seq, Nn = mu0.copy(), N0
for xi in batch:
    Nn += 1
    seq += (xi - seq) / Nn
check("batch-weighted update = sequential 1/N updates", np.allclose(seq, (N0 * mu0 + batch.sum(0)) / (N0 + 5)))
check("MiniBatchKMeans defaults", MiniBatchKMeans().init == "k-means++" and MiniBatchKMeans().batch_size == 1024)

# 6. centroid inversion: A=(-1,0), B=(1,0), C=(0,1.8)
P = np.array([[-1, 0], [1, 0], [0, 1.8]])
Z = linkage(P, "centroid")
check("centroid linkage heights 2 then 1.8 (inversion)", np.allclose(Z[:, 2], [2.0, 1.8]),
      f"heights {Z[:, 2]}")
for m in ["single", "complete", "average", "ward"]:
    h = linkage(P, m)[:, 2]
    check(f"{m}: heights non-decreasing on same points", h[1] >= h[0], f"{h}")
print(f"   d(A,C) = {np.hypot(1, 1.8):.4f}")

# 7. single vs complete: at cut height h, complete clusters have diameter <= h,
#    single clusters are connected components of the graph with edges <= h
x5 = np.arange(5.0)[:, None]
s = fcluster(linkage(x5, "single"), 1.5, "distance")
c = fcluster(linkage(x5, "complete"), 1.5, "distance")
check("{0..4} cut at 1.5: single 1 cluster, complete >1 cluster", len(set(s)) == 1 and len(set(c)) > 1,
      f"single {s}, complete {c}")
Xr = rng.normal(size=(60, 2))
ok = True
for h in [0.5, 1.0, 1.5, 2.5]:
    lab = fcluster(linkage(Xr, "complete"), h, "distance")
    for k in set(lab):
        pts_k = Xr[lab == k]
        if len(pts_k) > 1 and pdist(pts_k).max() > h + 1e-12:
            ok = False
check("complete: every cluster diameter <= cut height", ok)

# chaining: points spaced along a line plus one compact blob
line = np.c_[np.linspace(0, 10, 21), np.zeros(21)]
blob = rng.normal(loc=[5, 4], scale=0.3, size=(20, 2))
Xc = np.vstack([line, blob])
sz_s = np.bincount(fcluster(linkage(Xc, "single"), 3, "maxclust"))[1:]
sz_c = np.bincount(fcluster(linkage(Xc, "complete"), 3, "maxclust"))[1:]
print(f"   3 clusters on line+blob: single sizes {sorted(sz_s)}, complete sizes {sorted(sz_c)}")

# 8. HDBSCAN on the Lab's two-density data: min_samples defaults to min_cluster_size
X2, _ = make_blobs(n_samples=500, centers=[[0, 0], [5, 5]], cluster_std=[2.0, 0.5], random_state=0)
noise_default, noise_fixed = [], []
for mcs in [5, 10, 30, 50, 100]:
    a = HDBSCAN(min_cluster_size=mcs).fit(X2).labels_
    b = HDBSCAN(min_cluster_size=mcs, min_samples=5).fit(X2).labels_
    noise_default.append(((a == -1).sum(), len(set(a) - {-1})))
    noise_fixed.append(((b == -1).sum(), len(set(b) - {-1})))
print("   HDBSCAN (noise, clusters) default min_samples:", noise_default)
print("   HDBSCAN (noise, clusters) min_samples=5      :", noise_fixed)
check("noise grows with min_cluster_size when min_samples follows it",
      noise_default[-1][0] > noise_default[0][0])
check("sklearn HDBSCAN min_samples default None (-> min_cluster_size)", HDBSCAN().min_samples is None)

print(f"\n{sum(results)}/{len(results)} PASS")
