# -*- utf-8 -*-
import io, os, re, collections

ROOT = r"E:\快速传输\839-波动光学与激光原理"
SKIP = {"术语与符号统一-修订说明.md", "_保姆级教材编写标准.md"}
files = [f for f in os.listdir(ROOT) if f.endswith(".md") and f not in SKIP]
left_macro = collections.Counter()

macro = re.compile(r"\\(mathrm|text|si|unit|textrm)\{((?:[^{}]|\{[^{}]*\})*)\}")
for f in files:
    s = io.open(os.path.join(ROOT, f), encoding="utf-8").read()
    for m in macro.finditer(s):
        if "/" in m.group(2):
            left_macro[(f, m.group(0))] += 1

print("数学宏里仍含 / :", sum(left_macro.values()))
for (f, tok), n in left_macro.most_common(30):
    print(n, "|", f, "|", tok)


def strip_math(s):
    s = re.sub(r"\$\$.*?\$\$", " ", s, flags=re.S)
    s = re.sub(r"\$[^$\n]*\$", " ", s)
    return s


UNIT = r"(?:kW|MW|GW|cm|mm|nm|µm|um|kg|mol|rad|Hz|Pa|sr|eV|m|s|g|J|W|V|A|C|F|H|N|S|K|T)"
pat = re.compile(r"(?<![A-Za-z0-9])" + UNIT + r"\s*/\s*" + UNIT)
left_text = collections.Counter()
for f in files:
    t = strip_math(io.open(os.path.join(ROOT, f), encoding="utf-8").read())
    for m in pat.finditer(t):
        left_text[(f, m.group(0))] += 1
print("\n文本里仍含 A/B 单位:", sum(left_text.values()))
for k, n in left_text.most_common(20):
    print(n, "|", k)
