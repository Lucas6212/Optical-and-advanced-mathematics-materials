import io
p='scripts/make_gshapes.py'
t=io.open(p,encoding='utf-8').read()
t=t.replace("'0 < g < 1'","'0 &lt; g &lt; 1'")
t=t.replace("'−1 < g < 0'","'−1 &lt; g &lt; 0'")
t=t.replace("'g < −1'","'g &lt; −1'")
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
