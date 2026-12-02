# -*- utf-8 -*-
import io

f = r"E:\快速传输\839-波动光学与激光原理\09-多光束干涉与F-P干涉仪-保姆级版.md"
s = io.open(f, encoding="utf-8").read()
old = "> - **有吸收时**，峰高不再是 $1$（峰值透射率记作 $T_{\\max}$）；严格说要把吸收计入各束振幅，不能简单乘一个常数。"
new = "> - **有吸收时**，$T_{\\max}<1$；严格说要把吸收计入各束振幅，不能简单乘一个常数。"
assert s.count(old) == 1
io.open(f, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
print("ok")
