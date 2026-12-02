# -*- utf-8 -*-
import io, os, re
ROOT = r"E:\快速传输\839-波动光学与激光原理"
SKIP = {"术语与符号统一-修订说明.md", "_保姆级教材编写标准.md", "物理光学_全本术语与符号.md", "未命名.md"}
pat = re.compile(u"反?粒子数(?![密反])")
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md") or f in SKIP:
        continue
    t = io.open(os.path.join(ROOT, f), encoding="utf-8").read()
    hits = [m.group(0) for m in pat.finditer(t)]
    if hits:
        print(f, len(hits), hits[:5])
print("扫描完毕")
