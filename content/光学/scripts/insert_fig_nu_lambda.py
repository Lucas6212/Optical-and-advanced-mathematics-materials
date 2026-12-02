import io

p = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

# 1) 图号顺延（降序，各应命中 1 次）
pairs = [('图 16-8　', '图 16-9　'), ('图 16-7　', '图 16-8　'),
         ('图 16-6　', '图 16-7　'), ('图 16-5　', '图 16-6　'),
         ('图 16-4　', '图 16-5　')]
for a, b in pairs:
    n = t.count(a)
    assert n == 1, (a, n)
    t = t.replace(a, b)
    print('renumber', a.strip(), '->', b.strip(), n)

# 2) 在 图 16-3 图注之后插入新图
anchor = '*图 16-3　'
i = t.find(anchor)
assert i > 0
j = t.find('\n', i)
assert j > 0
block = ('\n\n![[fig-16-baby-nu-lambda.svg|700]]\n\n'
         '*图 16-4　同一个横模的各个纵模：频率严格等间隔（$\\Delta\\nu=c/2L$，$L=0.50\\ \\mathrm{m}$ 时是 300 MHz），'
         '波长却一个比一个短、相邻只差 $\\Delta\\lambda\\approx\\lambda^{2}/(2nL)\\approx0.4\\ \\mathrm{pm}$；'
         '换纵模只换 $q$，光斑的形状与尺寸完全不变。*')
t = t[:j] + block + t[j:]

io.open(p, 'w', encoding='utf-8').write(t)
print('inserted, total 图 16- captions =', t.count('*图 16-'))
