# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\17-光场与物质的相互作用-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

def sub(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, old[:40]
    s = s.replace(old, new)

sub(u"> (2) 求阈值泵浦功率密度和体积 $V=0.10\\ \\mathrm{cm^3}$ 时的阈值泵浦功率；",
    u"> (2) 求阈值泵浦功率密度和体积 $V=1.0\\times10^{-7}\\ \\mathrm{m^{3}}$ 时的阈值泵浦功率；")
sub(u"体积换算：$V=0.10\\ \\mathrm{cm^3}=0.10\\times10^{-6}\\ \\mathrm{m^3}=1.0\\times10^{-7}\\ \\mathrm{m^3}$。于是",
    u"体积 $V=1.0\\times10^{-7}\\ \\mathrm{m^{3}}$，于是")
io.open(p, "w", encoding="utf-8").write(s)
print("ok")
