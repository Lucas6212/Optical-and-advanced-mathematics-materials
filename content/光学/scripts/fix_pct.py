import io
p='scripts/make_symcav2.py'
t=io.open(p,encoding='utf-8').read()
t=t.replace("镜面光斑只比束腰大 15%（0.34 对 0.30 mm）","镜面光斑只比束腰大 15%%（0.34 对 0.30 mm）")
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
