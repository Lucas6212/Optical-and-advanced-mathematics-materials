import io
p = 'E:/快速传输/839-波动光学与激光原理/术语与符号统一-修订说明.md'
t = io.open(p, encoding='utf-8').read()
a = r'此后蓝色不可能越出坐标区。'
assert t.count(a) == 1, t.count(a)
b = (r'此后蓝色不可能越出坐标区。'
     r'四修（用户要求"把蓝点跟 g₁、g₂ 轴连起来"）：② $(1,1)$、③ $(-1,-1)$ 各画两条 `#9aa3b2` 细虚线，'
     r'一条竖投到 $g_1$ 轴、一条横投到 $g_2$ 轴，坐标直接读出；① 在原点，两条轴本身就是投影线，故不画。图注补一句说明。')
io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))
print('ledger ok')
