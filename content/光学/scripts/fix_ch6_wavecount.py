# -*- utf-8 -*-
import io
p = r"E:\快速传输\839-波动光学与激光原理\06-干涉的基本原理-保姆级版.md"
s = io.open(p, encoding="utf-8").read()
rep = [
    ("**第二小步：另一种算法——数波数（互相验证）**", "**第二小步：另一种算法——数波长（互相验证）**"),
    ("把光程差折成波数、再乘", "把光程差折成波长数、再乘"),
    ("| 含波数 |", "| 含波长数 |"),
    ('光程差的"数波数"算例', '光程差的"数波长"算例'),
]
for a, b in rep:
    assert a in s, a
    s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
