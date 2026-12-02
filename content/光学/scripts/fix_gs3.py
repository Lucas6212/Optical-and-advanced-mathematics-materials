import io
p='scripts/make_gshapes2.py'
t=io.open(p,encoding='utf-8').read()
old="腔长 L 固定，每格只改右镜的曲率半径；左镜一律画成平面镜作参照。镜面弯曲程度为可视化已缩放，真实数值看每格下面的 R/L"
new="腔长 L 固定，每格只改右镜的曲率半径，左镜一律是平面镜。镜面弯曲已缩放，真实数值见每格下面的 R/L"
assert old in t
t=t.replace(old,new)
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
