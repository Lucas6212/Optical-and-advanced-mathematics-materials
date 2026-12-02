# -*- utf-8 -*-
import io

p = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
s = io.open(p, encoding="utf-8").read()
old = "全书定义数 160→161。"
new = ("两条 callout 同时厘清“功率比与光强比”的分界：$R$ 因反射波、入射波同介质、截面积相同，"
       "$R=P_r/P_i=I_r/I_i$ 两者等价；$T$ 因跨介质、斜入射截面积又按余弦投影，$T=P_t/P_i\\neq I_t/I_i$，"
       "斜入射 $T=\\frac{I_t}{I_i}\\cdot\\frac{\\cos\\theta_2}{\\cos\\theta_1}$，正入射才退化。全书定义数 160→161。")
assert s.count(old) == 1
io.open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
print("ok")
