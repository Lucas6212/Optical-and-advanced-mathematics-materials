# -*- utf-8 -*-
import io, os, re
ROOT = r"E:\快速传输\839-波动光学与激光原理"
SKIP = {"术语与符号统一-修订说明.md", "_保姆级教材编写标准.md", "物理光学_全本术语与符号.md", "未命名.md"}
pats = [r"G_\{\\text\{th\}\}", r"G_\{\\mathrm\{th\}\}", r"G_\{th\}", r"G_\{\\text\{阈\}\}", r"g_\{\\text\{阈\}\}", r"g_\{\\mathrm\{th\}\}", r"g_\{th\}", r"g_t\b", r"G_0", r"G_\{0\}", r"阈值增益"]
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md") or f in SKIP:
        continue
    for i, ln in enumerate(io.open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n"), 1):
        for p in pats:
            if re.search(p, ln):
                print(f[:3], i, p, "|", ln.strip()[:150])
                break
