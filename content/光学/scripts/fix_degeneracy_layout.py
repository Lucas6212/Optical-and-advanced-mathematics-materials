# -*- utf-8 -*-
import io, os

P = r"E:\快速传输\839-波动光学与激光原理"
f14 = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
s = io.open(f14, encoding="utf-8").read()

s = s.replace("就得到 $g_1B_{12}=g_2B_{21}$。\n> [!info] 定义：简并度",
              "就得到 $g_1B_{12}=g_2B_{21}$。\n\n> [!info] 定义：简并度")
s = s.replace("$g_1B_{12}=g_2B_{21}$。\n\n\n**若两个能级简并度相同**（$g_1=g_2$，简并度是什么见下框）",
              "$g_1B_{12}=g_2B_{21}$。\n\n**若两个能级简并度相同**（$g_1=g_2$，定义见上框）")
io.open(f14, "w", encoding="utf-8", newline="\n").write(s)

L = s.split("\n")
print(s.count("> [!info] 定义：简并度"))
for i in range(548, 562):
    print(i + 1, "|", L[i][:80])
