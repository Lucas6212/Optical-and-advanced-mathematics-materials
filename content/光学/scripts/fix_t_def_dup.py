# -*- utf-8 -*-
import io

p = r"E:\快速传输\839-波动光学与激光原理\05-界面反射折射与吸收色散散射-保姆级版.md"
s = io.open(p, encoding="utf-8").read()
bad = "**为什么不能直接写 $T=|t|^2$**：光强是 $I=\\frac{1}{2}n\\varepsilon_0cE_0^{2}$，穿过界面时光强是 $I=\\frac{1}{2}n\\varepsilon_0cE_0^{2}$，穿过界面时不仅振幅变了"
good = "**为什么不能直接写 $T=|t|^2$**：光强是 $I=\\frac{1}{2}n\\varepsilon_0cE_0^{2}$，穿过界面时不仅振幅变了"
assert bad in s
io.open(p, "w", encoding="utf-8", newline="\n").write(s.replace(bad, good, 1))
print("ok")
