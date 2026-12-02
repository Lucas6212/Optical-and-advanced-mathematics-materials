# -*- utf-8 -*-
import io, os, re
ROOT = r"E:\快速传输\839-波动光学与激光原理"
SKIP = {"术语与符号统一-修订说明.md", "_保姆级教材编写标准.md", "物理光学_全本术语与符号.md", "未命名.md"}
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md") or f in SKIP:
        continue
    L = io.open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n")
    for i, ln in enumerate(L):
        if u"符号清单" in ln or re.match(u"^#{2,4}\\s*本节符号\\s*$", ln.strip()):
            print("=" * 20, f[:3], i + 1)
            for k in range(i, min(i + 8, len(L))):
                print("   ", L[k][:170])
