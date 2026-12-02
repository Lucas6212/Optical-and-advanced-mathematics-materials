# -*- utf-8 -*-
import io

P = r"E:\快速传输\839-波动光学与激光原理"

# 1) 修订说明里那条被 \n 转义撕成三行的记录，合并回一行
pdoc = P + r"\术语与符号统一-修订说明.md"
L = io.open(pdoc, encoding="utf-8").read().split("\n")
out = []
i = 0
fixed = False
while i < len(L):
    if L[i].startswith("- **定义框迁移：频率宽度"):
        entry = (r'- **定义框迁移：频率宽度（2026-11-21）**：“频率宽度（linewidth，$\Delta\nu$）”的定义 callout '
                 r'由 17.1.1 移到 **6.6.1**（全书第一次真正用到 $\Delta\nu$ 的地方），并配白底图 '
                 r'`figures/fig-06-04b.svg`（图 6-4b）；17.1.1 改为“见 6.6.1 定义”的复述，符号表出处列同步改。'
                 r'全书定义仍为 160 条、每条只出现一次。')
        out.append(entry)
        i += 3  # 跳过原来的三行碎片
        fixed = True
        continue
    out.append(L[i])
    i += 1
assert fixed
io.open(pdoc, "w", encoding="utf-8", newline="\n").write("\n".join(out))

# 2) 第 17 章删掉定义框后留下的连续空行压成一个
p17 = P + r"\17-光场与物质的相互作用-保姆级版.md"
s = io.open(p17, encoding="utf-8").read()
s = s.replace("（FWHM 只是它的**测量口径**，不是本书的术语）。为什么用\"一半高度\"而不用\"到零\"？因为谱线的尾巴拖得很长，从峰量到\"零\"根本量不出一个确定的数；而\"半高\"位置清楚、可重复。\n\n\n**波长与频率的关系**",
              "（FWHM 只是它的**测量口径**，不是本书的术语）。为什么用\"一半高度\"而不用\"到零\"？因为谱线的尾巴拖得很长，从峰量到\"零\"根本量不出一个确定的数；而\"半高\"位置清楚、可重复。\n\n**波长与频率的关系**")
io.open(p17, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
