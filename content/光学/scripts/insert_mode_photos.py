import io

p = 'E:/快速传输/839-波动光学与激光原理/16-光学谐振腔-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

# 1) 图号顺延（降序）
pairs = [('图 16-9　', '图 16-10　'), ('图 16-8　', '图 16-9　'),
         ('图 16-7　', '图 16-8　'), ('图 16-6　', '图 16-7　'),
         ('图 16-5　', '图 16-6　')]
for a, b in pairs:
    n = t.count(a)
    assert n == 1, (a, n)
    t = t.replace(a, b)
    print('renumber', a.strip(), '->', b.strip())

# 2) 在 16.2.3 的四条 bullet 之后插入三张照片
anchor = '- $\\mathrm{TEM}_{11}$：一竖一横两条节线，四个亮瓣。'
i = t.find(anchor)
assert i > 0, 'anchor missing'
j = t.find('\n', i)
block = ('\n\n![[fig-16-photo-tem00.jpg|210]] ![[fig-16-photo-tem-grid.jpg|214]] ![[fig-16-photo-tem11.jpg|150]]\n\n'
         '*图 16-5　横模花样。左：基模 $\\mathrm{TEM}_{00}$ 打在屏上的样子——一个圆亮斑，中心最亮，向边缘按高斯曲线平滑变暗；'
         '中：低阶模一览（同一尺度），瓣数随 $(m,n)$ 增大而增多；'
         '右：$\\mathrm{TEM}_{11}$ 的四瓣——一竖一横两条暗节线把光斑切成四块。*')
t = t[:j] + block + t[j:]

io.open(p, 'w', encoding='utf-8').write(t)
print('inserted; 图 16- captions =', t.count('*图 16-'))
