import io
p='scripts/redraw_stability2.py'
t=io.open(p,encoding='utf-8').read()
a="badge(0, 0, '①', 8, -8)"
b='''# 蓝点到 g1、g2 轴的投影虚线
def guides(gx, gy):
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#9aa3b2" stroke-width="1.2" stroke-dasharray="5 4"/>' % (X(gx), Y(gy), X(gx), Y0))
    P.append('  <line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#9aa3b2" stroke-width="1.2" stroke-dasharray="5 4"/>' % (X(gx), Y(gy), X0, Y(gy)))

guides(1, 1)
guides(-1, -1)

badge(0, 0, '①', 8, -8)'''
assert t.count(a)==1, t.count(a)
io.open(p,'w',encoding='utf-8').write(t.replace(a,b))
print('ok')
