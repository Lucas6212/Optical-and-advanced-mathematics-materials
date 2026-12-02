# -*- utf-8 -*-
import io, os, re, collections

ROOT = r"E:\快速传输\839-波动光学与激光原理"
FILES = [f for f in os.listdir(ROOT) if f.endswith(".md")]

UNIT = r"(?:kW|MW|GW|cm|mm|nm|µm|um|kg|mol|rad|Hz|Pa|sr|eV|m|s|g|J|W|V|A|C|F|H|N|S|K|T|lm|lx|dB)"
SUP = r"(?:\^?[-−]?\d+|[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?"
u = UNIT + SUP + r"(?:[\u00b7\.](?:" + UNIT + SUP + r"))*"
pat = re.compile(r"(" + u + r"/" + u + r")")

# 去掉数学段
def strip_math(s):
    s = re.sub(r"\$\$.*?\$\$", " ", s, flags=re.S)
    s = re.sub(r"\$[^$\n]*\$", " ", s)
    return s

cnt = collections.Counter()
for f in FILES:
    s = io.open(os.path.join(ROOT, f), encoding="utf-8").read()
    t = strip_math(s)
    for m in pat.finditer(t):
        cnt[(f, m.group(1))] += 1

print("纯文本（数学段外）单位商式:", sum(cnt.values()), "种")
for (f, tok), n in cnt.most_common(80):
    print(n, "|", f, "|", tok)

# 数学段里 \mathrm{X}/\mathrm{Y} 或 \mathrm{X/Y} 之外的形式
s_all = "\n".join(io.open(os.path.join(ROOT, f), encoding="utf-8").read() for f in FILES)
print("\n==== \\mathrm{..}/\\mathrm{..} 形式 ====")
for m in re.finditer(r"\\mathrm\{[^{}]*\}/\\mathrm\{[^{}]*\}", s_all):
    print(m.group(0))
print("==== 其它斜杠在数学段（含单位词，非 \mathrm） ====")
for m in re.finditer(r"\\text\{[^{}]*/[^{}]*\}", s_all):
    print(m.group(0))
