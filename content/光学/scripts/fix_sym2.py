import io
p='scripts/make_symcav2.py'
t=io.open(p,encoding='utf-8').read()
reps=[
 ("x = XM1\nwhile x <= XM2 + 0.1:", "x = XM1 + 7\nwhile x <= XM2 - 6.9:"),
 ("for xa, xb in ((80, XM1), (XM2, 640)):", "for xa, xb in ((80, XM1 + 7), (XM2 - 7, 640)):"),
 ("P.append('  <text x=\"%.0f\" y=\"%.0f\" font-family=\"%s\" font-size=\"11.5\" fill=\"#a8322b\">z_R = 0.433 m</text>' % ((XC + xr) / 2 - 40, yd + 16, F))",
  "P.append('  <text x=\"%.0f\" y=\"%.0f\" font-family=\"%s\" font-size=\"11.5\" fill=\"#a8322b\">z_R = 0.433 m</text>' % (XC + 62, yd - 6, F))"),
]
for a,b in reps:
    n=t.count(a); assert n>=1,(a[:40],n); t=t.replace(a,b,1)
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
