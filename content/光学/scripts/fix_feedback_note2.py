# -*- coding: utf-8 -*-
import io

p = '16-光学谐振腔-保姆级版.md'
M = io.open(p, encoding='utf-8').read().splitlines()

# 1) 撤掉整段 note 框（标题行起，到紧随其后的第一个非引用行为止）
s = next(i for i, l in enumerate(M) if l.strip().startswith('> [!note] 先分清两件事'))
e = s + 1
while e < len(M) and M[e].strip().startswith('>'):
    e += 1
if e < len(M) and M[e].strip() == '':
    e += 1
if s > 0 and M[s - 1].strip() == '':
    s -= 1
del M[s:e]

# 2) 措辞：**——这就是累积放大** → **这就是累积放大**——
i = next(i for i, l in enumerate(M) if '**——这就是累积放大**' in l)
M[i] = M[i].replace('**——这就是累积放大**', '**这就是累积放大**——')

io.open(p, 'w', encoding='utf-8').write('\n'.join(M) + '\n')
print('removed', s, e, 'fixed line', i + 1)
