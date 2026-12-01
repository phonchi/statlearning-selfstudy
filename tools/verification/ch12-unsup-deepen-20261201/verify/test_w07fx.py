"""核對 w07fx 元件的 JS 更新與 numpy 依講義 p.47 的計算是否一致。

用法：python3 tools/verification/ch12-unsup-deepen-20261201/verify/test_w07fx.py
需要 node。從 tools/enrich/unsup_b.py 的 JS 抽出 PURE BEGIN…PURE END 區塊（不碰 DOM），
以 FRAMES_w07fx（tools/frames/gen_unsup.py）的 P 與 Y0 跑：
  1. 前 50 步 α=12、之後 α=1，逐步比對座標（h=5，共 80 步），最大誤差須 < 1e-9；
  2. 吸引＋排斥＝這一步的位移；
  3. 選單的 h ∈ {1,2,5} 各跑 300 步：安全截斷（單步位移 3）不得觸發、座標有限、KL 在一般階段下降；

  4. 暫停時改 α，只有吸引力改變；
  5. 共同比例尺：在多個時間點，α = 1…12 的吸引、斥力與合力長度都不超過
     元件用來定比例尺的 max(|A₁₂|, |R|, |N₁|, |N₁₂|)，所以整段滑桿都畫得下、不需逐支截長。
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "tools/enrich"), str(ROOT / "tools")]
import unsup_b  # noqa: E402

pure = re.search(r"/\* PURE BEGIN.*?\*/(.*?)/\* PURE END \*/", unsup_b.JS, re.S).group(1)
gen = subprocess.run(["conda", "run", "-n", "m524", "python", str(ROOT / "tools/frames/gen_unsup.py")], capture_output=True, text=True, check=True).stdout
frames = re.search(r"const FRAMES_w07fx = (\{.*?\});\n", gen + "\n", re.S).group(1)
F = json.loads(frames)
P = np.array(F["P"])
Y0 = np.array(F["Y0"])

node_src = pure + r"""
const F = %s;
const out = {};
function run(h, T, alphaEE) {
  let Y = F.Y0.map(p => p.slice()), traj = [], capped = false, kl = [];
  for (let t = 0; t < T; t++) {
    const a = t < 50 ? alphaEE : 1;
    const r = w07fxStepY(Y, F.P, a, h);
    capped = capped || r.capped; Y = r.Y; traj.push(Y); kl.push(w07fxKLof(Y, F.P));
  }
  return { traj: traj, capped: capped, kl: kl };
}
out.main = run(5, 80, 12).traj;
out.sweep = {};
for (const h of [1, 2, 5]) { const r = run(h, 300, 12); out.sweep[h] = { capped: r.capped, kl: r.kl, last: r.traj[r.traj.length - 1] }; }
const Ym = out.main[60];
const f12 = w07fxForces(Ym, F.P, 3, 12, 5), f1 = w07fxForces(Ym, F.P, 3, 1, 5);
const nxt = w07fxStepY(Ym, F.P, 12, 5).Y[3];
out.forces = { A12: f12.A, R12: f12.R, N12: f12.N, A1: f1.A, R1: f1.R, step: [nxt[0] - Ym[3][0], nxt[1] - Ym[3][1]] };
const nrm = v => Math.hypot(v[0], v[1]);
out.scale = [];
for (const t of [0, 10, 49, 60, 79]) {
  const Yt = t === 0 ? F.Y0 : out.main[t - 1];
  for (let i = 0; i < F.n; i += 5) {
    const a1 = w07fxForces(Yt, F.P, i, 1, 5), a12 = w07fxForces(Yt, F.P, i, 12, 5);
    const ref = Math.max(nrm(a12.A), nrm(a12.R), nrm(a1.N), nrm(a12.N));
    let worst = 0;
    for (let a = 1; a <= 12; a++) { const fa = w07fxForces(Yt, F.P, i, a, 5); worst = Math.max(worst, nrm(fa.A), nrm(fa.R), nrm(fa.N)); }
    out.scale.push(worst / ref);
  }
}
console.log(JSON.stringify(out));
""" % frames
res = json.loads(subprocess.run(["node", "-e", node_src], capture_output=True, text=True, check=True).stdout)


def np_step(Y, a, h):
    D = Y[:, None, :] - Y[None, :, :]
    W = 1 / (1 + (D ** 2).sum(-1))
    np.fill_diagonal(W, 0)
    Z = W.sum()
    C = (a * P - W / Z) * W
    return Y - h * (C[:, :, None] * D).sum(1)


ok = True
Y = Y0.copy()
err = 0.0
for t in range(80):
    Y = np_step(Y, 12 if t < 50 else 1, 5)
    err = max(err, float(np.abs(Y - np.array(res["main"][t])).max()))
print(f"1. JS 與 numpy（p.47）80 步最大誤差 {err:.3e}", "PASS" if err < 1e-9 else "FAIL")
ok &= err < 1e-9

f = res["forces"]
d = np.abs(np.array(f["A12"]) + np.array(f["R12"]) - np.array(f["step"])).max()
print(f"2. 吸引＋排斥－位移 = {d:.3e}", "PASS" if d < 1e-12 else "FAIL")
ok &= d < 1e-12

for h, r in res["sweep"].items():
    kl = r["kl"]
    fin = bool(np.isfinite(np.array(r["last"])).all())
    dec = kl[-1] < kl[50]
    good = (not r["capped"]) and fin and dec
    print(f"3. h={h}: 截斷={r['capped']}，有限={fin}，KL 第 51 步 {kl[50]:.4f} → 第 300 步 {kl[-1]:.4f}", "PASS" if good else "FAIL")
    ok &= good

same_r = np.allclose(f["R12"], f["R1"], rtol=0, atol=1e-15)
ratio = np.array(f["A12"]) / np.array(f["A1"])
only_attr = same_r and np.allclose(ratio, 12)
print(f"4. α 1→12：斥力不變={same_r}，吸引放大倍數={ratio.round(6).tolist()}", "PASS" if only_attr else "FAIL")
ok &= only_attr

mx = max(res["scale"])
print(f"5. 共同比例尺：α=1…12 的箭頭最長／比例尺基準 = {mx:.6f}（{len(res['scale'])} 個時間點×點）", "PASS" if mx <= 1 + 1e-12 else "FAIL")
ok &= mx <= 1 + 1e-12

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
