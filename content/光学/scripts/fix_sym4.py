import io
p='scripts/make_symcav2.py'
t=io.open(p,encoding='utf-8').read()
a="% (XC + 62, yd - 6, F))"
b="% (XC + 40, yd + 20, F))"
assert t.count(a)==1; t=t.replace(a,b)
a2="镜面光斑仅零点几毫米，所以小型氦氖激光器的镜片做 2～3 mm 就够（图中横向尺寸已放大；束腰与镜面只差 16%，“几乎一样粗”正是本例的真实情形）"
b2="镜面光斑只有零点几毫米，所以小型氦氖激光器镜片做 2～3 mm 就够（横向已放大，束腰与镜面只差 16%）"
assert t.count(a2)==1, t.count(a2); t=t.replace(a2,b2)
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
