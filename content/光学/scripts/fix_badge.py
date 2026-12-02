import io
p='scripts/redraw_stability2.py'
t=io.open(p,encoding='utf-8').read()
t=t.replace("def badge(gx, gy, num_label, dx, dy, dsx, dsy):","def badge(gx, gy, num_label, dx, dy):")
io.open(p,'w',encoding='utf-8').write(t)
