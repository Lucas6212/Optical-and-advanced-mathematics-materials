# -*- utf-8 -*-
import io, os
ROOT = r"E:\快速传输\839-波动光学与激光原理"
SKIP = {"术语与符号统一-修订说明.md", "_保姆级教材编写标准.md", "物理光学_全本术语与符号.md", "未命名.md"}
bad = 0
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md") or f in SKIP:
        continue
    L = io.open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n")
    for i, ln in enumerate(L):
        if u"符号清单" in ln and not ln.strip().startswith(u"-"):
            # 看紧随其后到空行为止的内容是否表格
            j = i + 1
            block = []
            while j < len(L) and L[j].strip() != "":
                block.append(L[j])
                j += 1
            if not block:
                continue
            if any(u"|" in b for b in block):
                continue
            print("非表格:", f[:3], i + 1, "|", " / ".join(b.strip()[:60] for b in block)[:150])
            bad += 1
print("非表格清单数:", bad)
