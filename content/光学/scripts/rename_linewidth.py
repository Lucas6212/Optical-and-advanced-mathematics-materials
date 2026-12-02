# -*- utf-8 -*-
"""全书「线宽」→「频率宽度」：
- 跳过 X线宽度（几何宽度）与谱线宽度；
- 跳过专名复合：自然/碰撞/多普勒/均匀/非均匀/原子/无源腔/腔/有效/增益/总/窄线宽；
- 其余（作通用术语的裸「线宽」）一律替换，并记录每一行供复核。
"""
import io, os, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup5")
os.makedirs(BAK, exist_ok=True)

PROT = ["多普勒", "无源腔", "非均匀", "均匀", "自然", "碰撞", "原子", "有效", "增益", "腔", "窄", "总", "谱"]
LOG = []

for f in sorted(os.listdir(P)):
    if not f.endswith(".md") or f.startswith("物理光学_全本") or f == "未命名.md":
        continue
    p = os.path.join(P, f)
    L = io.open(p, encoding="utf-8").read().split("\n")
    n = 0
    out = []
    for idx, s in enumerate(L):
        if "线宽" not in s:
            out.append(s)
            continue
        buf = []
        i = 0
        while i < len(s):
            if s.startswith("线宽", i):
                nxt = s[i + 2:i + 3]
                pre = s[max(0, i - 4):i]
                if nxt == "度" or any(pre.endswith(w) for w in PROT):
                    buf.append("线宽")
                else:
                    buf.append("频率宽度")
                    n += 1
                i += 2
            else:
                buf.append(s[i])
                i += 1
        s2 = "".join(buf)
        if s2 != s:
            LOG.append((f, idx + 1, s2))
        out.append(s2)
    if n:
        shutil.copyfile(p, os.path.join(BAK, f + ".bak5"))
        io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out))
        print("%s 改 %d" % (f, n))

io.open(os.path.join(P, "scripts", "_linewidth_log.txt"), "w", encoding="utf-8").write(
    "\n".join("%s:%d\t%s" % (a, b, c[:160]) for a, b, c in LOG)
)
print("共 %d 行被改，日志 scripts/_linewidth_log.txt" % len(LOG))
