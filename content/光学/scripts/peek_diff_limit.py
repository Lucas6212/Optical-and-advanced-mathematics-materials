# -*- utf-8 -*-
import io

P = r"E:\快速传输\839-波动光学与激光原理"


def secs(fname, key, span=40):
    f = P + "\\" + fname
    L = io.open(f, encoding="utf-8").read().split("\n")
    for i, s in enumerate(L):
        if key in s:
            lo = max(0, i - span)
            print("---- %s @%d ----" % (fname, i + 1))
            for j in range(lo, i + 3):
                if L[j].startswith("#") or j == i:
                    print(j + 1, "|", L[j][:180])


secs("11-夫琅禾费衍射-保姆级版.md", "不能突破衍射极限")
secs("14-激光概述与产生机理-保姆级版.md", "受**衍射极限**限制")
secs("15-光线矩阵与高斯光束-保姆级版.md", "是衍射极限。")
