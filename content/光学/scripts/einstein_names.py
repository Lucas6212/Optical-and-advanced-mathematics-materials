# -*- utf-8 -*-
import io, os, shutil, json

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup8")
os.makedirs(BAK, exist_ok=True)

FILES = ["14-激光概述与产生机理-保姆级版.md",
         "17-光场与物质的相互作用-保姆级版.md",
         "19-附录-公式速查与模拟卷.md"]

for n in FILES:
    p = os.path.join(P, n)
    s = io.open(p, encoding="utf-8").read()
    s0 = s
    # 防重复前缀
    s = s.replace("爱因斯坦自发辐射系数", "@@A@@")
    s = s.replace("爱因斯坦受激吸收系数", "@@B12@@")
    s = s.replace("爱因斯坦受激辐射系数", "@@B21@@")
    s = s.replace("自发辐射系数", "爱因斯坦自发辐射系数")
    s = s.replace("受激吸收系数", "爱因斯坦受激吸收系数")
    s = s.replace("受激辐射系数", "爱因斯坦受激辐射系数")
    s = s.replace("@@A@@", "爱因斯坦自发辐射系数")
    s = s.replace("@@B12@@", "爱因斯坦受激吸收系数")
    s = s.replace("@@B21@@", "爱因斯坦受激辐射系数")
    # 两处“爱因斯坦系数”特指某一个
    s = s.replace("爱因斯坦系数 $A_{21}=1/\\tau_{sp}$", "爱因斯坦自发辐射系数 $A_{21}=1/\\tau_{sp}$")
    s = s.replace("爱因斯坦系数 $B_{21}$", "爱因斯坦受激辐射系数 $B_{21}$")
    # 17 章符号表压缩写法
    s = s.replace("| 受激辐射、受激吸收系数 |",
                  "| 爱因斯坦受激辐射系数、爱因斯坦受激吸收系数 |")
    if s != s0:
        shutil.copyfile(p, os.path.join(BAK, n + ".bak8d"))
        io.open(p, "w", encoding="utf-8", newline="\n").write(s)
        print("改", n)

# registry：补三个名称（若已存在则不覆盖）
rp = os.path.join(P, "scripts", "_defs", "registry.json")
d = json.load(io.open(rp, encoding="utf-8"))
changed = False
for k in ("爱因斯坦自发辐射系数", "爱因斯坦受激吸收系数", "爱因斯坦受激辐射系数"):
    if k not in d:
        d[k] = "14-激光概述与产生机理-保姆级版.md"
        changed = True
if changed:
    shutil.copyfile(rp, rp + ".bak8d")
    io.open(rp, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1))
print("registry", changed)
