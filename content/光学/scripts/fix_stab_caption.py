import io
p='16-光学谐振腔-保姆级版.md'
t=io.open(p,encoding='utf-8').read()
a='灰虚线只是作图截断（稳定区实际沿两轴无限延伸），不是边界。'
b='作图只取 $\\lvert g_1\\rvert\\approx3$、$\\lvert g_2\\rvert\\approx2$ 的范围，稳定区实际沿两轴无限延伸。'
assert t.count(a)==1, t.count(a)
io.open(p,'w',encoding='utf-8').write(t.replace(a,b))
print('caption ok')
