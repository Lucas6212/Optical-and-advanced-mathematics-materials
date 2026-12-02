# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
M = io.open(p, encoding='utf-8').read().splitlines()

# 1) 撤掉上一轮插入的整段 note 框
start = next(i for i, l in enumerate(M) if l.strip().startswith('> [!note] 先分清两件事'))
end = start
while M[end].strip().startswith('>') and not M[end].strip().startswith('> [!note] 先分清两件事'):
    end += 1
# 连同其后空行
if M[end].strip() == '':
    end += 1
del M[start:end]
# 若前面留下的空行重复，压缩
while M[start - 1].strip() == '' and M[start].strip() == '':
    del M[start]

# 2)「一句话」句末标明这就是累积放大
anchor = '才能把"很小的放大"攒成"很大的放大"。'
i = next(i for i, l in enumerate(M) if anchor in l)
M[i] = M[i].replace(anchor, '才能把"很小的放大"攒成"很大的放大"。**——这就是累积放大**：每跑一趟乘一次增益，跑 $N$ 趟就乘 $N$ 次。')

# 3)「腔的第一个作用」之后补一行限定
j = next(i for i, l in enumerate(M) if '腔的第一个作用' in l)
M[j + 1:j + 1] = ['', '**但要说清**：累积放大的前提是**有反馈**——两面镜把光原路送回增益介质；若每趟的损耗大于增益，跑得越多反而越弱，腔只是个衰减器（阈值与稳态功率见第 18 章）。']

io.open(p, 'w', encoding='utf-8').write('\n'.join(M) + '\n')
print('ok', i, j)
