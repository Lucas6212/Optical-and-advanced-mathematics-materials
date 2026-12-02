import io
p='scripts/make_symcav2.py'
t=io.open(p,encoding='utf-8').read()
reps=[("dim(XM1, XC, YC + 71, 'L/2 = 0.25 m')","dim(XM1, XC, YC + 92, 'L/2 = 0.25 m')"),
      ("dim(XC, XM2, YC + 71, 'L/2 = 0.25 m')","dim(XC, XM2, YC + 92, 'L/2 = 0.25 m')"),
      ("% (XC + 40, yd + 22, F))","% (XC + 34, yd + 20, F))")]
for a,b in reps:
    n=t.count(a); assert n==1,(a[:30],n); t=t.replace(a,b)
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
