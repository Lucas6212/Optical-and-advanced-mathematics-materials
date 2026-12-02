# -*- utf-8 -*-
import io, os, re
ROOT = r"E:\快速传输\839-波动光学与激光原理"
for f in ["17-光场与物质的相互作用-保姆级版.md", "18-连续激光器的运行特性-保姆级版.md", "19-附录-公式速查与模拟卷.md"]:
    L = io.open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n")
    n = 0
    print("=" * 10, f[:3])
    for i, ln in enumerate(L, 1):
        if re.search(r"\d[\d\.\s\\\*x×]*\s*\\?\??\s*(\\mathrm\{)?cm\^", ln) and not ln.strip().startswith("|"):
            n += 1
            print(i, "|", ln.strip()[:190])
    print("数字+cm 行数:", n)
