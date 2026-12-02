import io
p='scripts/make_gshapes.py'
t=io.open(p,encoding='utf-8').read()
t=t.replace("'R < 0，曲率中心在镜后（腔外）'","'R &lt; 0，曲率中心在镜后（腔外）'")
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
