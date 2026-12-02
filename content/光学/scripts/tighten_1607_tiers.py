# -*- coding: utf-8 -*-
import io
P = r"E:\快速传输\839-波动光学与激光原理\16-光学谐振腔-保姆级版.md"
lines = io.open(P, encoding="utf-8").read().split("\n")

idx = [i for i, ln in enumerate(lines) if ln.startswith("**三个档位长什么样**")]
assert len(idx) == 1, idx
i = idx[0]

new = ('**三个档位长什么样**：本节数字例子给出 $N_{\\mathrm F}\\approx3.2$，正落在**中档**——'
       '教学腔常落在这个"衍射不能忽略"的区间，正是为了让人看见衍射的厉害。'
       '要把它推进**大档**，只需把镜面做大（$N_{\\mathrm F}\\propto a^{2}$，半径翻一倍 $N_{\\mathrm F}$ 就变四倍）；'
       '要体验**小档**，把波长换到红外：$10.6\\ \\mathrm{\\mu m}$ 的红外光让同一台腔跌到 $N_{\\mathrm F}\\approx0.19$。'
       '三档的对照数值与损耗表见 16.6.3——本节先给全景，那一节用勾股定理再推一遍、把这张表复述一次。')

lines[i] = new
out = "\n".join(lines)
io.open(P, "w", encoding="utf-8", newline="\n").write(out)
print("替换完成，第", i + 1, "行")
print("控制字符:", [k + 1 for k, ch in enumerate(out) if ord(ch) < 32 and ch not in "\n\t"])
