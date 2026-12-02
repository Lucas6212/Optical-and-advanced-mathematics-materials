# -*- utf-8 -*-
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"
for n in ("14-激光概述与产生机理-保姆级版.md",
          "17-光场与物质的相互作用-保姆级版.md",
          "19-附录-公式速查与模拟卷.md"):
    s = io.open(os.path.join(P, n), encoding="utf-8").read()
    print("=== %s ===" % n)
    for pat in ("\\tau_{u}", "\\tau_{sp}", "\\tau_{l}", "\\tau_{n}", "\\tau$", "\\tau_c", "\\tau_R", "\\tau_2", "\\tau_1", "\\tau_10", "\\tau_32", "\\tau_nr", "\\tau_{eff}", "\\tau_{\\text{eff}}", "2\\pi\\rho"):
        c = s.count(pat)
        if c:
            print("  %-22s %d" % (pat, c))
