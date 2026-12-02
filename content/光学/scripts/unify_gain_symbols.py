# -*- utf-8 -*-
import io, os, re
ROOT = r"E:\快速传输\839-波动光学与激光原理"

# 19 章：g_t -> g_th，ΔN_t -> ΔN_th
p19 = ROOT + "\\19-附录-公式速查与模拟卷.md"
s = io.open(p19, encoding="utf-8").read()
n1 = len(re.findall(r"g_t(?![a-zA-Z])", s))
n2 = len(re.findall(r"\\Delta N_t(?![a-zA-Z])", s))
s = re.sub(r"g_t(?![a-zA-Z])", r"g_{\\text{th}}", s)
s = re.sub(r"\\Delta N_t(?![a-zA-Z])", r"\\Delta N_{\\text{th}}", s)
io.open(p19, "w", encoding="utf-8").write(s)
print("19 章 g_t ->", n1, " ΔN_t ->", n2)

# 18 章：g_{\text{阈}} -> g_{\text{th}}，ΔN_{\text{阈}} -> ΔN_{\text{th}}
p18 = ROOT + "\\18-连续激光器的运行特性-保姆级版.md"
t = io.open(p18, encoding="utf-8").read()
m1 = t.count(r"g_{\text{阈}}")
m2 = t.count(r"\Delta N_{\text{阈}}")
t = t.replace(r"g_{\text{阈}}", r"g_{\text{th}}").replace(r"\Delta N_{\text{阈}}", r"\Delta N_{\text{th}}")
io.open(p18, "w", encoding="utf-8").write(t)
print("18 章 g_阈 ->", m1, " ΔN_阈 ->", m2)

# 复核：全书残留
SKIP = {"术语与符号统一-修订说明.md", "_保姆级教材编写标准.md", "物理光学_全本术语与符号.md", "未命名.md"}
pats = [r"g_t(?![a-zA-Z])", r"g_\{\\text\{阈\}\}", r"G_\{\\text\{th\}\}", r"G_0", r"g_\{th\}", r"g_\{\\mathrm\{th\}\}"]
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".md") or f in SKIP:
        continue
    for i, ln in enumerate(io.open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n"), 1):
        for p in pats:
            if re.search(p, ln):
                print(f[:3], i, p, "|", ln.strip()[:120])
                break
