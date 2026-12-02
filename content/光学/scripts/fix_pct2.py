import io
p='scripts/make_symcav2.py'
t=io.open(p,encoding='utf-8').read()
t=t.replace("束腰与镜面只差 16%","束腰与镜面只差 16%%")
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
