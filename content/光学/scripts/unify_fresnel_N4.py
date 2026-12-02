# -*- coding: utf-8 -*-
import io, re

p = '16-光学谐振腔-保姆级版.md'
M = io.open(p, encoding='utf-8').read().splitlines()

# 菲涅耳数语境：行号（1 基），逐行把裸 $N / $$N 改为 $N_{\mathrm F}，但跳过 420 行往返次数
targets = [345, 355, 374, 1186, 1200, 1214, 1227, 1399, 1517, 1537, 1539, 1540]
for n in targets:
    l = M[n - 1]
    nl = re.sub(r'\$N(?![\w{_])', lambda m: '$N_{\\mathrm F}', l)
    nl = nl.replace('$N_{\\mathrm F_{\\mathrm F}', '$N_{\\mathrm F}')
    if nl != l:
        M[n - 1] = nl
        print(n, '|', nl.strip()[:120])

io.open(p, 'w', encoding='utf-8').write('\n'.join(M) + '\n')
