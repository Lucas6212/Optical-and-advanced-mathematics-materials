# -*- utf-8 -*-
import io, re
files = ["14-激光概述与产生机理-保姆级版.md",
         "17-光场与物质的相互作用-保姆级版.md",
         "18-连续激光器的运行特性-保姆级版.md",
         "19-附录-公式速查与模拟卷.md"]
pat_g = re.compile(r"(?<![A-Za-z])g(?:_\{(?:\\text\{洛伦兹\}|D|\\mathrm\{[^}]*\})\})?\(?(?:\\nu|\{?\\nu)")
pat_G = re.compile(r"(?<![A-Za-z\\])G(?![A-Za-z])")
for f in files:
    s = io.open(f, encoding="utf-8").read()
    n1 = len(re.findall(r"g\(", s))
    n2 = len(re.findall(r"g_\{?\\?text\{洛伦兹", s))
    n3 = len(re.findall(r"g_D", s))
    n4 = len(re.findall(r"(?<![A-Za-z])G(?:_\{?\\?(?:text|mathrm|0|th)|\(|\\text|\s|$)", s))
    print(f[:3], "g( 出现:", n1, " g_洛伦兹:", n2, " g_D:", n3, " G 系:", n4)
