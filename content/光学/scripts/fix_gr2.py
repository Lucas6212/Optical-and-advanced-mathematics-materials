import io
p='scripts/make_gRcurve.py'
t=io.open(p,encoding='utf-8').read()
t=t.replace("W, H = 700, 462","W, H = 700, 470")
t=t.replace("Y0, Y1 = 386.0, 100.0","Y0, Y1 = 392.0, 108.0")
t=t.replace("上半支 R &gt; 0 全是凹面镜；下半支 R &lt; 0 全是凸面镜；g = 1 是竖直渐近线，对应 R = ∞ 的平面镜",
            "上半支 R &gt; 0 全是凹面镜，下半支 R &lt; 0 全是凸面镜；g = 1 处 R = ∞（平面镜）")
t=t.replace("(px(0) + 7, Y1 - 12, F))","(px(0) + 7, Y1 - 6, F))")
t=t.replace("y=\"440\"","y=\"450\"")
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
