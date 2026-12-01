"""核對 w07db 元件的 DBSCAN 實作（tools/enrich/unsup_c.py 的 JS 函式 w07dbRun）與 scikit-learn DBSCAN。

跑法：conda run -n m524 python tools/verification/ch12-unsup-deepen-20261201/verify/verify_dbscan_widget.py
- 直接取出 unsup_c.JS 裡的 w07dbRun 原文，用 node 執行，不另寫一份 Python 版本。
- 資料用 tools/frames/gen_unsup.py 同一套構造（重跑產生器取 FRAMES_w07db）。
- 比對：核心點遮罩完全相同；由小到大走訪時，整個分割（含邊界點與雜訊）與 sklearn 相同（sklearn 依索引順序擴張）；
  反轉走訪時，核心點分割與雜訊集合不變，只有「可歸兩群的邊界點」可能換群。
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from sklearn.cluster import DBSCAN

ROOT = Path(__file__).resolve().parents[4]
SRC = (ROOT / "tools/enrich/unsup_c.py").read_text(encoding="utf-8")   # 讀原始碼，不 import（m524 沒有 pygments）
js_fn = re.search(r"function w07dbRun\(.*?/\* end w07dbRun \*/", SRC, re.S).group(0)
gen = subprocess.run([sys.executable, str(ROOT / "tools/frames/gen_unsup.py")], capture_output=True, text=True, check=True)
F = json.loads(re.search(r"const FRAMES_w07db = (\{.*?\});\n", gen.stdout + "\n", re.S).group(1))
P = np.array(F["pts"])

grid = [(round(e, 2), m) for e in np.arange(0.2, 1.61, 0.05) for m in range(2, 11)]
node_src = js_fn + "\nconst P = " + json.dumps(F["pts"]) + ";\nconst G = " + json.dumps(grid) + ";\n" + \
    "const out = G.map(([e, m]) => [w07dbRun(P, e, m, false), w07dbRun(P, e, m, true)].map(r => ({core: r.core, lab: r.lab, shared: r.shared})));\n" + \
    "console.log(JSON.stringify(out));\n"
with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as fh:
    fh.write(node_src)
res = json.loads(subprocess.run(["node", fh.name], capture_output=True, text=True, check=True).stdout)


def partition(lab, idx):
    groups = {}
    for i in idx:
        if lab[i] >= 0:
            groups.setdefault(lab[i], set()).add(i)
    return sorted(map(frozenset, groups.values()), key=min)


fails, n_shared_cases, n_swapped = [], 0, 0
for (e, m), (fw, rv) in zip(grid, res):
    sk = DBSCAN(eps=e, min_samples=m).fit(P)
    core_sk = np.zeros(len(P), bool)
    core_sk[sk.core_sample_indices_] = True
    allidx = range(len(P))
    coreidx = [i for i in allidx if core_sk[i]]
    if list(core_sk) != fw["core"] or list(core_sk) != rv["core"]:
        fails.append((e, m, "核心點遮罩不同"))
        continue
    if partition(sk.labels_, allidx) != partition(fw["lab"], allidx):
        fails.append((e, m, "由小到大走訪的分割與 sklearn 不同"))
    if partition(sk.labels_, coreidx) != partition(rv["lab"], coreidx):
        fails.append((e, m, "反轉後核心點分割改變"))
    noise_sk = {i for i in allidx if sk.labels_[i] == -1}
    if noise_sk != {i for i in allidx if fw["lab"][i] == -1} or noise_sk != {i for i in allidx if rv["lab"][i] == -1}:
        fails.append((e, m, "雜訊集合不同"))
    # 反轉後會換群的點必須是 shared 邊界點
    pf = {i: frozenset(j for j in allidx if fw["lab"][j] == fw["lab"][i]) for i in allidx if fw["lab"][i] >= 0}
    pr = {i: frozenset(j for j in allidx if rv["lab"][j] == rv["lab"][i]) for i in allidx if rv["lab"][i] >= 0}
    cf = {i: frozenset(j for j in pf[i] if core_sk[j]) for i in pf}
    cr = {i: frozenset(j for j in pr[i] if core_sk[j]) for i in pr}
    moved = [i for i in cf if cf[i] != cr.get(i)]
    if any(i not in fw["shared"] for i in moved):
        fails.append((e, m, "非共享邊界點換群"))
    if fw["shared"]:
        n_shared_cases += 1
    n_swapped += bool(moved)

d = {tuple(k): v for k, v in zip(grid, res)}
fw, rv = d[(1.0, 4)]
assert fw["shared"] == [26] and not fw["core"][26], "預設參數下原點應是唯一的共享邊界點"
assert fw["lab"][26] != rv["lab"][26], "反轉走訪順序後原點應換群"
fw3 = d[(1.0, 3)][0]
assert fw3["core"][26] and fw3["lab"][24] == fw3["lab"][25], "minPts=3 時原點應為核心點、兩群合併"
print(f"{len(grid)} 組 (ε, minPts) × 2 種走訪順序；失敗 {len(fails)}；有共享邊界點的組數 {n_shared_cases}；反轉後有點換群的組數 {n_swapped}")
for f in fails[:20]:
    print("FAIL", f)
sys.exit(1 if fails else 0)
