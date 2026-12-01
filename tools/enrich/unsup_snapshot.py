"""把上游各層跑完、尚未經 unsup_deepen 的 BODIES 與 PAGEJS 存成 JSON（只供開發與預覽）。

用法：python3 tools/enrich/unsup_snapshot.py  → tools/verification/ch12-unsup-deepen-20261201/consult/old_bodies.json（不入 repo）
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
os.environ["UNSUP_SKIP"] = "1"
import enrich_unsup as U  # noqa: E402  （import 只跑各層，不寫 HTML）

OUT = HERE.parent / "verification/ch12-unsup-deepen-20261201/consult/old_bodies.json"
OUT.write_text(json.dumps({"BODIES": U.BODIES, "PAGEJS": U.PAGEJS, "FRAMES": U.frames()},
                          ensure_ascii=False), encoding="utf-8")
print(OUT, len(U.BODIES), "節")
