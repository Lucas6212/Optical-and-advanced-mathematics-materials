# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\18-连续激光器的运行特性-保姆级版.md"
s = io.open(p, encoding="utf-8").read()

def sub(old, new, cnt=1):
    global s
    c = s.count(old)
    assert c == cnt, (old[:45], c)
    s = s.replace(old, new)

sub(u"本章全部公式都长在\"每厘米涨多少\"\"每秒进出多少\"\"往返一趟\"这三件事上。",
    u"本章全部公式都长在\"每米涨多少\"\"每秒进出多少\"\"往返一趟\"这三件事上。")
sub(u"增益 $g$（每厘米涨多少）就越小", u"增益 $g$（每米涨多少）就越小")
sub(u"> [!danger] 误解二：把 $a_i$ 当成\"每厘米的损耗系数\"",
    u"> [!danger] 误解二：把 $a_i$ 当成\"按长度计的损耗系数\"")

io.open(p, "w", encoding="utf-8").write(s)
print("ok")
