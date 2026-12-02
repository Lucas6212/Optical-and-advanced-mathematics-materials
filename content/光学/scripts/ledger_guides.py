import io
p='术语与符号统一-修订说明.md'
t=io.open(p,encoding='utf-8').read()
a='并给两块填充都加上 `clipPath`（裁到作图框 $100\leq x\leq660$、$90\leq y\leq500$），此后蓝色不可能越出坐标区。'
b='并给两块填充都加上 `clipPath`（裁到作图框 $100\leq x\leq660$、$90\leq y\leq500$），此后蓝色不可能越出坐标区。四修（用户要求"把蓝点跟 g₁、g₂ 轴连起来"）：② $(1,1)$、③ $(-1,-1)$ 各画两条 `#9aa3b2` 细虚线，一条竖投到 $g_1$ 轴、一条横投到 $g_2$ 轴，坐标直接读出；① 在原点，两条轴本身就是投影线，故不画。图注补一句。'
assert t.count(a)==1, t.count(a)
io.open(p,'w',encoding='utf-8').write(t.replace(a,b))
print('ledger ok')
