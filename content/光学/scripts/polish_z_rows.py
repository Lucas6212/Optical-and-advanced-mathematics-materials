# -*- coding: utf-8 -*-
"""把 w(z)/z 的符号行统一为"纵向坐标 / 光束半径"口径。"""
import io, os

base = 'E:/快速传输/839-波动光学与激光原理'
pairs = [
    ('| $w(z)$ | 同上 | 距离束腰 $z$ 处的光束半径 |', '| $w(z)$ | 同上 | 纵向坐标 $z$ 处的光束半径 |'),
    ('| $w(z)$ | w 括号 z | 离束腰 $z$ 处的光束半径 |', '| $w(z)$ | w 括号 z | 纵向坐标 $z$ 处的光束半径 |'),
    ('离束腰的距离（束腰处为 0）', '纵向坐标（束腰处为 0）'),
    ('是距离束腰 $z$ 处的光斑**半径**', '是纵向坐标 $z$ 处的光束**半径**'),
]
for p in [os.path.join(base, '15-光线矩阵与高斯光束-保姆级版.md'),
          os.path.join(base, '16-光学谐振腔-保姆级版.md'),
          os.path.join(base, '19-附录-公式速查与模拟卷.md')]:
    s = io.open(p, encoding='utf-8').read()
    for a, b in pairs:
        if a in s:
            s = s.replace(a, b)
            print(os.path.basename(p), '替换:', a[:24])
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('done')
