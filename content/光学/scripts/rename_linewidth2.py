# -*- utf-8 -*-
"""第二遍：把带限定词的「X线宽」也统一为「X频率宽度」。
保留：线宽度（几何）、谱线宽度/谱线宽（波长域或泛指）、窄线宽（行业固定说法）。
"""
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup5b")
os.makedirs(BAK, exist_ok=True)

MAP = [
    ("均匀总线宽", "均匀总频率宽度"),
    ("无源腔线宽", "无源腔频率宽度"),
    ("非均匀线宽", "非均匀频率宽度"),
    ("多普勒线宽", "多普勒频率宽度"),
    ("自然线宽", "自然频率宽度"),
    ("碰撞线宽", "碰撞频率宽度"),
    ("均匀线宽", "均匀频率宽度"),
    ("总谱线宽", "总谱线宽度"),
    ("总线宽", "总频率宽度"),
    ("腔线宽", "腔频率宽度"),
    ("有效线宽", "有效频率宽度"),
    ("原子线宽", "原子频率宽度"),
]

for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本") or f == "未命名.md":
        continue
    p = os.path.join(P, f)
    s = io.open(p, encoding="utf-8").read()
    s2 = s
    for a, b in MAP:
        s2 = s2.replace(a, b)
    if s2 != s:
        shutil.copyfile(p, os.path.join(BAK, f + ".bak5b"))
        io.open(p, "w", encoding="utf-8", newline="\n").write(s2)
        print("改", f)
print("done")
