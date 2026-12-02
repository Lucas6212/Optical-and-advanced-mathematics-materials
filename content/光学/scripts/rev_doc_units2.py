# -*- utf-8 -*-
import io, os

ROOT = r"E:\快速传输\839-波动光学与激光原理"
p = os.path.join(ROOT, "术语与符号统一-修订说明.md")
s = io.open(p, encoding="utf-8").read()

old = "比值不是单位，原样保留斜杠（`$v=c/n$`、`$\\lambda/2$`、`$2\\pi m/N$`、`$g/g_0$`）。"
new = ("示意图内的轴标签与说明文字同步改（`m/s`、`rad/s`、`rad/m`、`W/m²` 共 9 张图 11 处）。"
       "比值不是单位，原样保留斜杠（`$v=c/n$`、`$\\lambda/2$`、`$2\\pi m/N$`、`$g/g_0$`、图中 `g/g₀`）。")
assert s.count(old) == 1
s = s.replace(old, new)

old2 = "- **顺手修掉一处坏公式（2026-11-22）**：第 10 章有一处 `$$\\text{…``$$` 少一个右花括号，导致 KaTeX 报错，已补全。"
new2 = "- **顺手修掉一处坏公式（2026-11-22）**：第 10 章有一处 `\\text{…` 包在 `$$…$$` 里却少了右花括号，KaTeX 会报错，已补全。"
assert s.count(old2) == 1
s = s.replace(old2, new2)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("doc fixed")
