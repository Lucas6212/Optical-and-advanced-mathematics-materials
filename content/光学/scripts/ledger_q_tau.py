# -*- coding: utf-8 -*-
import io
P = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
lines = io.open(P, encoding="utf-8").read().split("\n")
assert lines[178] == "", repr(lines[178])
assert lines[179].startswith("## 三、定义 callout"), lines[179][:30]

entry = (
    "- **补定义：品质因数定义框；光子寿命符号改 $\\tau_p$（2026-11-25）**：用户两项指示。"
    "① 16.6.2 原先只用一段话\"定义为 $Q=2\\pi\\nu\\tau_R$\"带过，没有 `[!info]` 定义框，"
    "与本章\"一个术语一个定义框\"的体例不一致。现补「定义：品质因数（Q factor）」："
    "对象为腔\"存光本领\"，量法为\"腔内储存的光能与每弧度损失的能量之比\"，"
    "写成 $Q=2\\pi\\nu\\tau_p=\\frac{2\\pi L'}{\\lambda\\delta}$（$\\nu$ 频率、$\\tau_p$ 光子寿命、$\\delta$ 单程损耗率），"
    "并给等价判读 $Q=\\nu/\\Delta\\nu$（$Q$ 越高、谱线越窄）。原段落改为不再下定义、只讲读法"
    "（\"不问能存多久，问存得好不好\"），避免与定义框重复。定义块 183→**184**，"
    "`registry.json` 新增「品质因数」（共 203 条）。"
    "② 光子寿命符号按用户裁定由 $\\tau_R$ 改为 $\\tau_p$：16 章 23 处、19 章 5 处全部替换，"
    "两章的符号清单读法改为\"念 tau p\"；(16-13)、推导四步、易错点、数字例子、章末新词表、"
    "19 章公式速查两处一并更新。`figures/` 下无 $\\tau$ 字串，图不用改。"
    "早期台账条目仍写 $\\tau_R$，属历史记录，不回改。"
    "数学完整性 0 异常、定义块 184/184；备份 `scripts/_backup36_1.md`（16 章）、"
    "`scripts/_backup36_2.md`（19 章）；脚本 `scripts/add_q_definition.py`。"
)
lines.insert(179, entry)
out = "\n".join(lines)
io.open(P, "w", encoding="utf-8", newline="\n").write(out)
print("控制字符:", [i + 1 for i, ch in enumerate(out) if ord(ch) < 32 and ch not in "\n\t"])
print("行数:", len(out.split("\n")))
