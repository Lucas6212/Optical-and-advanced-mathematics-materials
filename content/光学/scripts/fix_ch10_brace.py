# -*- utf-8 -*-
import io, os

ROOT = r"E:\快速传输\839-波动光学与激光原理"
p = os.path.join(ROOT, "10-衍射的基本理论-保姆级版.md")
s = io.open(p, encoding="utf-8").read()
old = '$$\\text{透镜把"无穷远"折叠到了焦平面，在有限尺寸的实验台上也能做远场实验。$$'
new = '$$\\text{透镜把"无穷远"折叠到了焦平面，在有限尺寸的实验台上也能做远场实验。}$$'
assert s.count(old) == 1
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("fixed")
