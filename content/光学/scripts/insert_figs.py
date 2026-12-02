# -*- coding: utf-8 -*-
import io

ROOT = 'E:/快速传输/839-波动光学与激光原理/'
F14 = ROOT + '14-激光概述与产生机理-保姆级版.md'
F15 = ROOT + '15-光线矩阵与高斯光束-保姆级版.md'
F16 = ROOT + '16-光学谐振腔-保姆级版.md'
F18 = ROOT + '18-连续激光器的运行特性-保姆级版.md'


def rd(p):
    return io.open(p, encoding='utf-8').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8').write(s)


def sub(s, old, new, cnt=1):
    n = s.count(old)
    assert n == cnt, (n, old[:50])
    return s.replace(old, new)


def insert_after_line(lines, needle, block):
    idx = [i for i, l in enumerate(lines) if needle in l]
    assert len(idx) == 1, (len(idx), needle)
    i = idx[0]
    lines[i + 1:i + 1] = [''] + block
    return lines


def insert_before_line(lines, head, block):
    idx = [i for i, l in enumerate(lines) if l.startswith(head)]
    assert len(idx) == 1, (len(idx), head)
    i = idx[0]
    lines[i:i] = block + ['']
    return lines


# ---------- 16 章：图注号统一为“图 16-n”，按出现顺序重排
s = rd(F16)
for old, new in [('*图 16-baby-02　', '*图 16-1　'), ('*图 16-baby-01　', '*图 16-2　'),
                 ('*图 16-baby-03　', '*图 16-3　'), ('*图 16-baby-04　', '*图 16-5　')]:
    s = sub(s, old, new)
L = s.split('\n')

L = insert_after_line(L, '表示单程，往返就是', [
    '![[fig-16-baby-loss.svg|700]]',
    '',
    '*图 16-4　四类损耗。几何偏折与衍射是"没留住"，吸收散射是"白扔的"，只有透射（输出镜的 $T$）是故意留出来给激光输出的。*',
])
L = insert_after_line(L, '**量级关系**：$V\\propto', [
    '![[fig-16-baby-volume.svg|700]]',
    '',
    '*图 16-6　模式体积。两面镜之间真正有光的只有腰斑附近那根细管，截面远小于镜面面积；$V_{\\text{eff}}$ 就是把 $\\pi w^2(z)$ 沿轴积起来。*',
])
wr(F16, '\n'.join(L))

# ---------- 14 章：先给既有图号腾位置（14-3→14-5、14-4→14-7）
s = rd(F14)
s = sub(s, '*图 14-3　', '*图 14-5　')
s = sub(s, '*图 14-4　', '*图 14-7　')
L = s.split('\n')
L = insert_before_line(L, '## 14.5.3　', [
    '![[fig-14-baby-exp.svg|700]]',
    '',
    '*图 14-3　增益的"滚雪球"。左：光强随距离指数上升，走 $1/g$ 就涨 $e\\approx2.72$ 倍；右：纵轴换成对数，同一条曲线变成斜率 $g$ 的直线——判断"是否指数增长"最省事的办法。*',
])
L = insert_before_line(L, '## 14.5.5　', [
    '![[fig-14-baby-roundtrip.svg|700]]',
    '',
    '*图 14-4　往返一趟的收支：去程放大、$M_2$ 反射损失、回程再放大、$M_1$ 再损失。总因子 $K=R_1R_2e^{2(g-\\alpha)L}$；$K=1$ 对应的 $g$ 就是阈值增益系数 $g_{\\text{th}}$。*',
])
L = insert_before_line(L, '> [!check] 自检 6', [
    '![[fig-14-baby-filter.svg|700]]',
    '',
    '*图 14-6　两条路。左：普通光源靠"筛"——滤光片扔掉绝大部分波长、透镜再把方向收一点，光只走一趟、不能累积；右：激光靠"生"——腔只留满足 $2L=q\\lambda$ 的波长，每趟都被增益介质放大。*',
])
wr(F14, '\n'.join(L))

# ---------- 15 章：焦深
s = rd(F15)
L = s.split('\n')
L = insert_before_line(L, '## 15.9.3　', [
    '![[fig-15-baby-focus.svg|700]]',
    '',
    "*图 15-5　焦深。腰斑 $w_0'$ 在 $\\pm z_R'$ 之内基本不变，这段长度 $2z_R'$ 就是焦深；焦距缩小让光斑变小的同时，焦深按平方缩短。*",
])
wr(F15, '\n'.join(L))

# ---------- 18 章：频率牵引
s = rd(F18)
L = s.split('\n')
L = insert_before_line(L, '## 18.8.2　', [
    '![[fig-18-baby-pulling.svg|700]]',
    '',
    '*图 18-6　频率牵引。梳齿是腔允许的纵模 $\\nu_q$，金线是原子增益谱（中心 $\\nu_0$）；实际频率 $\\nu$ 落在两者之间，偏向增益更大的一侧。图中牵引量已放大。*',
])
wr(F18, '\n'.join(L))

print('inserted ok')
