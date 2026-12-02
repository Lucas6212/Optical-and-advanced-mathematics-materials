# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\17-光场与物质的相互作用-保姆级版.md"
s = io.open(p, encoding="utf-8").read()
old = u"增益 $G\\propto\\sigma$——不知道 $g$ 就没有增益。"
new = u"增益 $g\\propto\\sigma(\\nu)$——不知道 $g(\\nu)$ 就没有增益。"
assert s.count(old) == 1
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8").write(s)
print("ok")
