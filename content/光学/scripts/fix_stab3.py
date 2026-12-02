import io
p='scripts/redraw_stability2.py'
t=io.open(p,encoding='utf-8').read()
reps=[
 ('for g in (-2, -1, 1, 2):\n    y = Y(g)','for g in (-2, -1, 1):\n    y = Y(g)'),
 ("'  <text x=\"424\" y=\"180\" font-family=\"%s\" font-size=\"12.5\" font-weight=\"bold\" fill=\"#1f3c88\">稳定区</text>' % F",
  "'  <text x=\"378\" y=\"215\" font-family=\"%s\" font-size=\"12.5\" font-weight=\"bold\" fill=\"#1f3c88\">稳定区</text>' % F"),
 ("badge(1, 1, '②', -20, -12)","badge(1, 1, '②', 10, -14)"),
]
for a,b in reps:
    n=t.count(a); assert n==1,(a[:30],n); t=t.replace(a,b)
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
