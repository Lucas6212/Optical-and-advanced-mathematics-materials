import io
p='scripts/redraw_stability2.py'
t=io.open(p,encoding='utf-8').read()
a="""poly1 = [(X(0), Y(0)), (RIGHT, Y(0)), (RIGHT, Y(1.0 / 3.0))]
poly1 += curve_pos(3.0, 0.5)[::-1]
poly1 += [(X(0.5), TOP), (X(0), TOP)]"""
b="""poly1 = [(X(0), Y(0)), (RIGHT, Y(0))]
poly1 += curve_pos(3.0, 0.5)
poly1 += [(X(0), TOP)]"""
assert t.count(a)==1, t.count(a)
io.open(p,'w',encoding='utf-8').write(t.replace(a,b))
print('patched')
