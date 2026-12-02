# -*- utf-8 -*-
import io, os

P = r"E:\快速传输\839-波动光学与激光原理"
f = os.path.join(P, "14-激光概述与产生机理-保姆级版.md")
L = io.open(f, encoding="utf-8").read().split("\n")
k = next(i for i, s in enumerate(L) if s.startswith("- 激光上能级往往是**亚稳态**"))
assert L[k - 1].startswith("- 普通允许跃迁的寿命") and L[k + 1] == ""
L[k + 2:k + 2] = ["- **和 $\\tau_{sp}$ 的关系**：这一节只算自发辐射一条通道，所以 $\\tau_u$ 就等于 $\\tau_{sp}=1/A_{21}$；若上能级另有不发光、只发热的无辐射跃迁（第 17 章），实际 $\\tau_u$ 会短于 $\\tau_{sp}$。", ""]
io.open(f, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("ok")
