"""第 12 章整節重寫（2026-12-01，HANDOFF §33）。

依講義 12（2026-12-01 版）、ISLP 第 12 章、課程中文 Lab 為正文來源；講義內嵌連結與其他補充一律放收合。
稽核、三方意見與定案見 tools/verification/ch12-unsup-deepen-20261201/consult/（audit.md、synthesis.md）。
上游各層照常執行，這裡在最後整節覆寫；可重用的元件、Lab 卡、quiz 與收合從上游輸出取出，id 不變。
內容分在三個模組：
  unsup_a：prologue、pca、biplot、lowrank、pve、scaling
  unsup_b：completion、manifold（含新元件 w07fx：t-SNE 的吸引力與斥力）
  unsup_c：kmeans、hclust、density（新節，含新元件 w07db：DBSCAN）、practical、reference
每個模組提供 build(old) -> {節 id: HTML}，以及模組層級字串 JS（新元件的函式與初始化，會接在 PAGEJS 最後）。
"""
import unsup_a
import unsup_b
import unsup_c
from ensemble_deepen import _drop_deck_pages

SECS = ["prologue", "pca", "biplot", "lowrank", "pve", "scaling", "completion", "manifold",
        "kmeans", "hclust", "density", "practical", "reference"]

# 舊版留下、這次決定移除或更正的字串；任何一節還出現就報錯。
STALE = [
    "P01–P06", "P07–P09", "P02 那個", "P03 那一節", "下一節 P06", "lab 範例 與 51",
    "紙上相鄰的兩點在三維空間裡可能隔得很遠",
    "t-SNE 會把稀疏的團擴張、密的團壓縮",
    "剩下八位全部被擠進另一群",
    "用 components_.T 讀負荷量",
    "講義也使用每欄一筆觀察的排列",
    "第四個不到一半的一半",
    "曲線壓平就是收斂了",
    "對回講義的演算法，避免三個記號陷阱",
    "不能再多乘一次",
    "隨機丟掉 10–20%",
    "LAPACK",
    "四個互相獨立的變數",
]


# 不在 SECS 裡、但需要更正的上游段落：(節, 舊, 新)，每個舊字串必須恰好出現一次。
FIXES = [
    ("exercises", "原始次數 → 由襪子決定；標準化 → 變成「有買電腦 / 沒買電腦」；",
     "原始次數 → 由襪子決定；標準化 → 兩個變數的影響變得相當（本頁的示意資料剛好分成「有買電腦 / 沒買電腦」）；"),
    ("exercises", "本頁 P09 的元件把三種尺度都跑給你看了。",
     "本頁「分群的實務問題」一節的元件把三種尺度都跑給你看了。"),
]


# 整節組好之後再改的字串（沿用上游的收合）：(節, 舊, 新)，每個舊字串必須恰好出現一次。
POST_FIXES = [
    ("kmeans", r"展開兩兩平方距離，$\sum_{i,j\in C}\|x_i-x_j\|^2=2m\sum_i\|x_i\|^2-2\|\sum_ix_i\|^2=2m\sum_i\|x_i-\bar x_C\|^2$。",
     r"展開兩兩平方距離：</p>$$\sum_{i,j\in C}\|x_i-x_j\|^2=2m\sum_i\|x_i\|^2-2\Big\|\sum_ix_i\Big\|^2=2m\sum_i\|x_i-\bar x_C\|^2.$$<p>"),
    # 全章潤稿（speak-human-tw）：沿用的上游測驗回饋裡的破折號
    ("pve", "兩者是零和的——PVE 高就等於近似誤差小", "兩者是零和的：PVE 高就等於近似誤差小"),
    ("scaling", "平方和的約束沒被違反——", "平方和的約束沒被違反，"),
    ("practical", "這件事沒有幫助——60 雙襪子", "這件事沒有幫助：60 雙襪子"),
]


# 上游 PAGEJS 需要更正的片段：(舊, 新)，每個舊字串必須恰好出現一次。
JS_FIXES = [
    # 襪子元件加入離群值後的旁白：依當前分群結果產生（原始次數是 1 對 8，標準化與金額尺度是 4 對 5）。
    ("""  setStatus('w07practStatus', msg
    + (w07practOut ? ' <strong>離群值已加入：</strong>那位買 60 雙襪子的顧客自己吃掉一整群，'
                     + '剩下八位被擠進另一群——K-means 強迫每一點都要有群，這是代價。' : ''));""",
     """  let outMsg = '';
  if (w07practOut) {
    const outLab = R.lab[M.n - 1];
    const outSize = R.lab.filter(l => l === outLab).length;
    outMsg = outSize === 1
      ? ' <strong>離群值已加入：</strong>那位買 60 雙襪子的顧客自己成一群，剩下八位被擠進另一群。K-means 強迫每一點都要有群，這是代價。'
      : ' <strong>離群值已加入：</strong>這個尺度下它和另外 ' + (outSize - 1) + ' 位顧客同群（' + outSize + ' 對 '
        + (M.n - outSize) + '），沒有獨占一群，但仍會把所在群的群心拉向自己。';
  }
  setStatus('w07practStatus', msg + outMsg);"""),
    # 全章潤稿（speak-human-tw）：上游元件旁白裡的破折號
    ("<strong>這就是第一主成分</strong>——再轉一點點", "<strong>這就是第一主成分</strong>，再轉一點點"),
    ("'——其他三個變數等於沒參與", "'，其他三個變數等於沒參與"),
    ("'——鏈狀效應就是這樣長出來的。'", "'，鏈狀效應就是這樣長出來的。'"),
    ("「買比較少襪子」——電腦有沒有買", "「買比較少襪子」，電腦有沒有買"),
    ("現在換成電腦主宰距離——分群還是", "現在換成電腦主宰距離，分群還是"),
    ("十個數字大量重疊——'", "十個數字大量重疊，'"),
    ("+ '。換句話說，用 ' + M", "+ '。用 ' + M"),
]


def augment(BODIES, PAGEJS):
    for old_s, new_s in JS_FIXES:
        if PAGEJS.count(old_s) != 1:
            raise ValueError(f"PAGEJS 找不到（或不只一次）要更正的片段：{old_s[:40]}")
        PAGEJS = PAGEJS.replace(old_s, new_s)
    for sid, old_s, new_s in FIXES:
        if BODIES[sid].count(old_s) != 1:
            raise ValueError(f"{sid} 找不到（或不只一次）要更正的字串：{old_s[:30]}")
        BODIES[sid] = BODIES[sid].replace(old_s, new_s)
    old = dict(BODIES)
    new = {}
    js = []
    for mod in (unsup_a, unsup_b, unsup_c):
        part = mod.build(dict(old))
        dup = set(part) & set(new)
        if dup:
            raise ValueError(f"{mod.__name__} 重複產生：{dup}")
        new.update(part)
        js.append(getattr(mod, "JS", ""))
    if set(new) != set(SECS):
        raise ValueError(f"第 12 章各節不齊：多 {set(new) - set(SECS)}，少 {set(SECS) - set(new)}")
    for sid, old_s, new_s in POST_FIXES:
        if new[sid].count(old_s) != 1:
            raise ValueError(f"{sid} 找不到（或不只一次）要更正的字串：{old_s[:30]}")
        new[sid] = new[sid].replace(old_s, new_s)
    BODIES.update({k: _drop_deck_pages(v) for k, v in new.items()})
    for sid in SECS:
        for s in STALE:
            if s in BODIES[sid]:
                raise ValueError(f"{sid} 殘留舊句：{s}")
    return PAGEJS + "\n\n" + "\n\n".join(j for j in js if j.strip())
