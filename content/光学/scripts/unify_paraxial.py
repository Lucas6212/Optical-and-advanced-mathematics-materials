# -*- coding: utf-8 -*-
import io, glob, os, shutil

root = 'E:/快速传输/839-波动光学与激光原理'
skip = {'物理光学_全本术语与符号.md', '未命名.md', '术语与符号统一-修订说明.md'}
bak = os.path.join(root, 'scripts', '_backup18')

total = 0
for p in sorted(glob.glob(os.path.join(root, '*.md'))):
    name = os.path.basename(p)
    if name in skip:
        continue
    txt = io.open(p, encoding='utf-8').read()
    n1, n2 = txt.count('傍轴'), txt.count('旁轴')
    if not (n1 or n2):
        continue
    bp = os.path.join(bak, name)
    if not os.path.exists(bp):
        shutil.copy(p, bp)
    txt = txt.replace('傍轴', '近轴').replace('旁轴', '近轴')
    io.open(p, 'w', encoding='utf-8').write(txt)
    print('%-46s 傍轴 %2d → 旁轴 %2d' % (name, n1, n2))
    total += n1 + n2

print('合计', total)
print('\n=== 复核：剩余旧写法（仅应出现在原书提取件与本修订说明）')
for p in sorted(glob.glob(os.path.join(root, '*.md'))):
    txt = io.open(p, encoding='utf-8').read()
    if '傍轴' in txt or '旁轴' in txt:
        print('%-46s 傍轴 %2d 旁轴 %2d' % (os.path.basename(p), txt.count('傍轴'), txt.count('旁轴')))
