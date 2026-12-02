# -*- utf-8 -*-
import io

P = r"E:\快速传输\839-波动光学与激光原理"

def patch(fname, pairs):
    p = P + "\\" + fname
    s = io.open(p, encoding="utf-8").read()
    for a, b in pairs:
        assert a in s, (fname, a[:40])
        s = s.replace(a, b)
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)

patch("17-光场与物质的相互作用-保姆级版.md", [
    ("频率宽度：谱线在峰值一半处的频率宽度", "频率宽度：谱线强度降到峰值一半时，两侧频率的整个跨度"),
    ("（频率频率宽度、线型函数", "（频率宽度、线型函数"),
    ("$\\Delta\\nu$ 的正式名字叫**频率宽度**（linewidth）：在峰值一半的高度上量出来的频率宽度",
     "$\\Delta\\nu$ 叫**频率宽度**（linewidth）：把强度降到峰值一半时，左右两侧频率之间的整个跨度"),
    ("这一章会用到：频率与频率宽度、线型函数", "这一章会用到：频率、频率宽度、线型函数"),
])

patch("00-目录.md", [
    ("（频率/频率宽度、线型归一化", "（频率、频率宽度、线型归一化"),
])
print("ok")
