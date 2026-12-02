# -*- coding: utf-8 -*-
import io, json, shutil

p = 'E:/快速传输/839-波动光学与激光原理/scripts/_defs/registry.json'
shutil.copy(p, p + '.bak9')
d = json.load(io.open(p, encoding='utf-8'))
before = len(d)
d['基态'] = '14-激光概述与产生机理-保姆级版.md'
d['激光下能级'] = '14-激光概述与产生机理-保姆级版.md'
d = {k: d[k] for k in sorted(d)}
io.open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
print('registry', before, '->', len(d))
