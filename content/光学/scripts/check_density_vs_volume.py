# -*- utf-8 -*-
import io, os, re
ROOT = r"E:\快速传输\839-波动光学与激光原理"
SKIP = {"术语与符号统一-修订说明.md", "_保姆级教材编写标准.md", "物理光学_全本术语与符号.md", "未命名.md"}
r1 = re.compile(u"粒子数密度[^。\\n]{0,30}(V|体积|总体积)")
r2 = re.compile(u"(V|体积)[^。\\n]{0,30}粒子数密度")
r3 = re.compile(u"总粒子数密度[^。\\n]{0,15}(个|个数)")
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md") or f in SKIP:
        continue
    for i, ln in enumerate(io.open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n"), 1):
        for r in (r1, r2, r3):
            if r.search(ln):
                print(f[:3], i, "|", ln.strip()[:160])
                break
