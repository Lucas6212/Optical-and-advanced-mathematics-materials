# -*- utf-8 -*-
import io, os, shutil
ROOT = r"E:\快速传输\839-波动光学与激光原理"
p = ROOT + "\\14-激光概述与产生机理-保姆级版.md"
s = io.open(p, encoding="utf-8").read()
old = u"*图 14-3　激光器三要素：泵浦源把能量送进增益介质、建立反转；谐振腔（两面镜子）提供反馈与选模，其中一面部分透射，把激光输出。*"
new = (u"*图 14-3　激光器三要素：泵浦源把能量送进增益介质、建立反转（$N_2/g_2>N_1/g_1$）；"
       u"谐振腔（两面镜子）提供正反馈与选模，其中 M₂ 部分透射，把激光输出。"
       u"右上角给出起振判据 $K=R_1R_2\\mathrm e^{2(g-\\alpha)L}>1$，等号处即阈值 $g_{\\text{th}}$。*")
assert s.count(old) == 1
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8").write(s)

# 备份旧图并替换
bak = ROOT + "\\scripts\\_backup14"
os.makedirs(bak, exist_ok=True)
shutil.copy2(ROOT + "\\figures\\fig-14-baby-cavity.svg", bak + "\\fig-14-baby-cavity.svg")
shutil.move(ROOT + "\\figures\\fig-14-baby-cavity-v3.svg", ROOT + "\\figures\\fig-14-baby-cavity.svg")
for f in ["fig-14-baby-cavity-v2.svg"]:
    fp = ROOT + "\\figures\\" + f
    if os.path.exists(fp):
        os.remove(fp)
print("替换完成")
print(os.path.getsize(ROOT + "\\figures\\fig-14-baby-cavity.svg"))
