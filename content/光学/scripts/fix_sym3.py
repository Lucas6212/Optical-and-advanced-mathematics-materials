import io
p='scripts/make_symcav2.py'
t=io.open(p,encoding='utf-8').read()
reps=[
 ("P.append('  <text x=\"%.0f\" y=\"%.0f\" font-family=\"%s\" font-size=\"11.5\" fill=\"#0f766e\">束腰 w₀ = 0.30 mm</text>' % (XC + 8, YC + 22, F))",
  "P.append('  <text x=\"%.0f\" y=\"%.0f\" font-family=\"%s\" font-size=\"11.5\" fill=\"#0f766e\">束腰 w₀ = 0.30 mm</text>' % (XC + 8, YC - 16, F))"),
 ("（图中横向尺寸已放大，z_R 与 L 的比例是真实的）",
  "（图中横向尺寸已放大；束腰与镜面只差 16%，“几乎一样粗”正是本例的真实情形）"),
]
for a,b in reps:
    n=t.count(a); assert n==1,(a[:40],n); t=t.replace(a,b)
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
