# -*- coding: utf-8 -*-
import io, re

p = '16-光学谐振腔-保姆级版.md'
M = io.open(p, encoding='utf-8').read().splitlines()
targets = ['镜子半径加倍，$N$ 变几倍', '远红外腔的 $N$ 竟然小于 1',
           '② $N$ 与 $a$ 成正比', '（由 $N$ 衡量）',
           '为什么 $N$ 与 $a$ 是平方关系', '若波长改成 $632.8',
           '直接代 $N=a^2/(\\lambda L)$']

for i, l in enumerate(M):
    if any(k in l for k in targets):
        nl = re.sub(r'\$N(?![_{])', lambda m: '$N_{\\mathrm F}', l)
        nl = re.sub(r'\$N_{\\mathrm F}=a^2/(\\lambda L)', lambda m: '$N_{\\mathrm F}=a^2/(\\lambda L)', nl)
        if nl != l:
            M[i] = nl
            print(i + 1, '|', nl.strip()[:115])

io.open(p, 'w', encoding='utf-8').write('\n'.join(M) + '\n')
