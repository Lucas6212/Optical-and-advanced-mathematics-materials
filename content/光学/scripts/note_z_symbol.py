# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
s = io.open(p, encoding="utf-8").read()
anchor = u"- **第 2 章**：2.3.2 节六量表改为"
assert anchor in s
bullet = (u"- **补符号 $z$（2026-11-22）**：14 章此前符号表与 14.5.1 逐个符号都没有 $z$，"
          u"公式 $\\mathrm dI/\\mathrm dz=gI$ 里的 $z$ 只能靠上下文猜。现在补两处："
          u"① 14.5.1 逐个符号加“$z$：沿传播方向的坐标，单位 $\\mathrm m$；光沿 $+z$ 走时就是走过的距离”；"
          u"② 符号表“其余符号”表加一行 `$z$`（读法念“贼”／沿传播方向的坐标，均匀介质里就是走过的距离／$\\mathrm m$／14.5.1）。\n")
s = s.replace(anchor, bullet + anchor, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("ok")
