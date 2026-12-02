# -*- utf-8 -*-
import io, os, re
ROOT = r"E:\快速传输\839-波动光学与激光原理"
files = ["14-激光概述与产生机理-保姆级版.md", "17-光场与物质的相互作用-保姆级版.md",
         "18-连续激光器的运行特性-保姆级版.md", "19-附录-公式速查与模拟卷.md"]
tot = {}
for f in files:
    s = io.open(os.path.join(ROOT, f), encoding="utf-8").read()
    c1 = len(re.findall(r"cm\^\{-1\}|cm\^\{-2\}|cm\^\{-3\}|\\mathrm\{cm", s))
    c2 = len(re.findall(r"\\mathrm\{cm\^\{-?[123]\}\}", s))
    tot[f] = (c1, c2)
    print(f[:3], "cm 上标出现:", c1, " \\mathrm{cm^-x} 形式:", c2)
# 分单位细分
for f in files:
    s = io.open(os.path.join(ROOT, f), encoding="utf-8").read()
    print(f[:3], "cm^-1:", len(re.findall(r"cm\^\{-1\}", s)),
          "cm^-2:", len(re.findall(r"cm\^\{-2\}", s)),
          "cm^-3:", len(re.findall(r"cm\^\{-3\}", s)),
          "cm^2:", len(re.findall(r"cm\^\{2\}", s)),
          "cm^3:", len(re.findall(r"cm\^\{3\}", s)))
