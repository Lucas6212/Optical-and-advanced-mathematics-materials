# -*- utf-8 -*-
import io, re
for name in ["17-光场与物质的相互作用-保姆级版.md"]:
    L = io.open(r"E:\快速传输\839-波动光学与激光原理\%s" % name, encoding="utf-8").read().split("\n")
    for i, ln in enumerate(L, 1):
        if re.search(r"\$?G(\(|_|=|\\propto|\\text|\\sim)", ln):
            print(i, ln)
