import io

p = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

pairs = [('图 16-11　', '图 16-12　'), ('图 16-10　', '图 16-11　'),
         ('图 16-9　', '图 16-10　'), ('图 16-8　', '图 16-9　'),
         ('图 16-7　', '图 16-8　')]
for a, b in pairs:
    n = t.count(a)
    assert n == 1, (a, n)
    t = t.replace(a, b)
    print('renumber', a.strip(), '->', b.strip())

anchor = '**平面腔留不住斜光，就是这 0.05 mm 一趟一趟累积出来的。**'
i = t.find(anchor)
assert i > 0
j = t.find('\n', i)
block = ('\n\n![[fig-16-baby-bowl.svg|700]]\n\n'
         '*图 16-7　球面腔的三种"碗深"。上：两面平面镜——光线每撞一次往同侧多走一点，几趟之后就错过镜面、直接跑掉；'
         '中：凹度合适——两面镜像两只碗把光拢住，束腰留在腔内，光始终不越镜缘；'
         '下：凹得太狠——光在腔内就交叉成焦点，过了焦点反过来发散，越过镜缘漏出去。*')
t = t[:j] + block + t[j:]

io.open(p, 'w', encoding='utf-8').write(t)
print('inserted; captions =', t.count('*图 16-'))
