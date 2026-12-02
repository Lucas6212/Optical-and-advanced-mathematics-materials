# -*- coding: utf-8 -*-
import io, glob, os, collections, json

root = 'E:/快速传输/839-波动光学与激光原理'
skip = {'物理光学_全本术语与符号.md', '未命名.md'}

ctx = collections.Counter()
detail = []
for p in sorted(glob.glob(os.path.join(root, '*.md'))):
    name = os.path.basename(p)
    if name in skip:
        continue
    txt = io.open(p, encoding='utf-8').read()
    for i, ch in enumerate(txt):
        for w in ('波前', '波面'):
            if txt[i:i+2] == w:
                a = max(0, i-7); b = min(len(txt), i+9)
                s = txt[a:b].replace('\n', '⏎')
                ctx[s] += 1
                detail.append((name, w, s))
print('总出现次数', sum(ctx.values()), '唯一上下文', len(ctx))
print()
for s, c in ctx.most_common():
    print('%3d  %s' % (c, s))
