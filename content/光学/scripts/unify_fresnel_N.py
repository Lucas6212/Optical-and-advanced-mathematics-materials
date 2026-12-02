# -*- coding: utf-8 -*-
import io, re

P16 = '16-光学谐振腔-保姆级版.md'

# ---------- 1) 在 16.1.1 仪器档案之后补「定义：光学谐振腔」 ----------
t = io.open(P16, encoding='utf-8').read()
anchor = '> **注意**：失调、热透镜会改变 $g$ 参数，导致不稳定。\n'
if '定义：光学谐振腔' not in t:
    assert t.count(anchor) == 1
    box = (anchor + '\n'
           '> [!info] 定义：光学谐振腔（optical resonator，简称谐振腔、腔）\n'
           '> 两面（或多面）反射镜按确定的几何关系围成的空间，光在其中往返传播、反复经过同一段增益介质；侧面不封闭，横向只靠镜面（或光阑）的有限尺寸限制，所以又叫**开腔**。\n'
           '> 判据与量法：由 $L,R_1,R_2$ 算 $g_i=1-L/R_i$，稳定条件 $0\\le g_1g_2\\le1$；纵模间隔 $\\Delta\\nu=c/(2nL)$；衍射损耗用菲涅耳数 $N_F=a^2/(\\lambda L)$ 衡量。\n')
    t = t.replace(anchor, box)
    io.open(P16, 'w', encoding='utf-8').write(t)
    print('定义：光学谐振腔 inserted')
else:
    print('定义：光学谐振腔 already present')

# ---------- 2) 菲涅耳数符号统一为 N_{mathrm F} ----------
def fix(line):
    line = line.replace('N_F', 'N_{\\mathrm F}')
    line = line.replace('1/N$', '1/N_{\\mathrm F}$')
    line = re.sub(r'\$N(?![_\\{])', lambda m: '$N_{\\mathrm F}', line)
    return line

def want(line):
    if '往返次数' in line or ('往返' in line and 'N=1000' in line):
        return False
    keys = ['菲涅', '半波带', 'N_F', '$N\\gg', '$N\\ll', '$N\\sim', '$N\\propto', '$1/N$']
    return any(k in line for k in keys)

files = ['10-衍射的基本理论-保姆级版.md',
         '12-衍射光栅与泰伯效应-保姆级版.md',
         P16,
         '19-附录-公式速查与模拟卷.md']

for f in files:
    M = io.open(f, encoding='utf-8').read().splitlines()
    changed = 0
    out = []
    for i, l in enumerate(M):
        if want(l):
            nl = fix(l)
            if nl != l:
                changed += 1
        else:
            nl = l
        out.append(nl)
    io.open(f, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(f, 'changed lines:', changed)

# 3) 符号表里的念法
t = io.open(P16, encoding='utf-8').read()
M = t.splitlines()
for i, l in enumerate(M):
    if '念"N"' in l and 'N_{\\mathrm F}' in l:
        M[i] = l.replace('念"N"', '念"N 下 F"')
t = '\n'.join(M) + '\n'
io.open(P16, 'w', encoding='utf-8').write(t)

# 打印 16 章结果供核对
M = t.splitlines()
for i, l in enumerate(M):
    if 'N_{\\mathrm F}' in l:
        print('16:', i + 1, '|', l.strip()[:110])
