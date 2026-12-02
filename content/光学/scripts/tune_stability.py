import io
p = 'E:/快速传输/839-波动光学与激光原理/figures/fig-16-baby-01.svg'
t = io.open(p, encoding='utf-8').read()

reps = [
 # 横轴刻度改到轴上方，避免压在蓝色填充上
 ('<line x1="210" y1="285" x2="210" y2="292"', '<line x1="210" y1="285" x2="210" y2="278"'),
 ('<line x1="510" y1="285" x2="510" y2="292"', '<line x1="510" y1="285" x2="510" y2="278"'),
 ('<text x="210" y="306" text-anchor="middle"', '<text x="210" y="271" text-anchor="middle"'),
 ('<text x="510" y="306" text-anchor="middle"', '<text x="510" y="271" text-anchor="middle"'),
 # 纵轴 −1 刻度标签移到右侧
 ('<text x="348" y="439" text-anchor="end"', '<text x="372" y="439"'),
 # 第三象限"稳定区"上移、左移，避开刻度
 ('<text x="295" y="442"', '<text x="268" y="410"'),
 # ② 编号移到稳定区一侧
 ('<text x="517" y="130"', '<text x="494" y="152"'),
]
for a, b in reps:
    n = t.count(a)
    assert n == 1, (a[:34], n)
    t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)
print('tuned')
