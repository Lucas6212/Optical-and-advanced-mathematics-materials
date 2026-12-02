# -*- coding: utf-8 -*-
import io

p = '15-光线矩阵与高斯光束-保姆级版.md'
t = io.open(p, encoding='utf-8').read()

subs = [
    # ① 腰的位置 z0 里的 q' -> q2
    ('过系统后令 $\\operatorname{Re}q\'=0$', '过系统后令 $\\operatorname{Re}q_2=0$'),
    # ② 图注
    ('右：光束过系统时 $q$ 按 $q\'=(Aq+B)/(Cq+D)$ 变换',
     '右：光束过系统时 $q$ 按 $q_2=(Aq_1+B)/(Cq_1+D)$ 变换'),
    # ③ 速查表
    ('| ABCD 定律 | $q\'=(Aq+B)/(Cq+D)$：同一个矩阵，两种用法 |',
     '| ABCD 定律 | $q_2=(Aq_1+B)/(Cq_1+D)$：同一个矩阵，两种用法 |'),
    # ④ 本章小结
    ('光束过系统时按 $q\'=(Aq+B)/(Cq+D)$ 变换（用的还是那张矩阵）',
     '光束过系统时按 $q_2=(Aq_1+B)/(Cq_1+D)$ 变换（用的还是那张矩阵）'),
    # ⑤ 自检回顾
    ('打包成一个复数后只需算一次 $q\'=(Aq+B)/(Cq+D)$',
     '打包成一个复数后只需算一次 $q_2=(Aq_1+B)/(Cq_1+D)$'),
    # ⑥ 习题
    ('并说明自由空间变换为什么是 $q\'=q+d$', '并说明自由空间变换为什么是 $q_2=q_1+d$'),
    # ⑦ 习题答案
    ('代入 $q\'=\\dfrac{Aq+B}{Cq+D}=\\dfrac{q+d}{1}=q+d$',
     '代入 $q_2=\\dfrac{Aq_1+B}{Cq_1+D}=\\dfrac{q_1+d}{1}=q_1+d$'),
    # ⑧ 下一章接口
    ('$q$ 参数则给出"自洽条件" $q=q\'$', '$q$ 参数则给出"自洽条件" $q_2=q_1$'),
]

for a, b in subs:
    n = t.count(a)
    print(n, '|', a[:50])
    t = t.replace(a, b)

io.open(p, 'w', encoding='utf-8').write(t)
print('left q-prime:', t.count("q'"))
