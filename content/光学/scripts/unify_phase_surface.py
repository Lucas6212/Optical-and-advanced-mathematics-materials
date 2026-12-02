# -*- coding: utf-8 -*-
import io, glob, os, json

root = 'E:/快速传输/839-波动光学与激光原理'
skip = {'物理光学_全本术语与符号.md', '未命名.md', '术语与符号统一-修订说明.md'}

# 专名与行业惯例：不替换
KEEP = ['波前曲率半径', '分波面', '波前畸变']
# 需要整段保护（本身就是谈论这三个叫法的句子）
PROTECT = [
    '。“波面”“波前”是同义旧称，只在两个固定专名里保留：',
    '等相位面（旧称波面、波前）',
    '"波面""波前"是同义旧称，只在两个固定专名里保留：',
]

total = 0
report = []
for p in sorted(glob.glob(os.path.join(root, '*.md'))):
    name = os.path.basename(p)
    if name in skip:
        continue
    txt = io.open(p, encoding='utf-8').read()
    orig = txt
    ph = {}
    for i, s in enumerate(PROTECT + KEEP):
        if s in txt:
            key = '∮KEEP%d∮' % i
            ph[key] = s
            txt = txt.replace(s, key)
    n_a = txt.count('波前')
    n_b = txt.count('波面')
    txt = txt.replace('波前', '等相位面').replace('波面', '等相位面')
    for k, v in ph.items():
        txt = txt.replace(k, v)
    if txt != orig:
        io.open(p, 'w', encoding='utf-8').write(txt)
        report.append((name, n_a, n_b))
        total += n_a + n_b

for r in report:
    print('%-46s 波前 %3d →  波面 %3d' % r)
print('合计替换', total)

# 复核剩余
print('\n=== 复核：剩余出现')
for p in sorted(glob.glob(os.path.join(root, '*.md'))):
    name = os.path.basename(p)
    txt = io.open(p, encoding='utf-8').read()
    if '波前' in txt or '波面' in txt:
        c1 = txt.count('波前'); c2 = txt.count('波面')
        print('%-46s 波前 %3d  波面 %3d' % (name, c1, c2))
