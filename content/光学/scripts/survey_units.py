# -*- utf-8 -*-
import io, os, re, collections

P = r"E:\快速传输\839-波动光学与激光原理"
files = [f for f in os.listdir(P) if f.endswith(".md") and "未命名" not in f]

macro = re.compile(r"\\(mathrm|text|si|unit|textrm)\{([^{}]*)\}")
cnt = collections.Counter()
plain = collections.Counter()
for f in files:
    s = io.open(os.path.join(P, f), encoding="utf-8").read()
    for m in macro.finditer(s):
        body = m.group(2)
        if "/" in body:
            cnt[body] += 1
    # 纯文本单位：含 / 的拉丁字母单位串（不在 $...$ 内也先全部扫，人工筛）
    for m in re.finditer(r"([A-Za-z\u00b5\u03a9][A-Za-z0-9\u00b5\u03a9\u00b7\u00b2\u00b3\u2070-\u207f\.\-\^]*/[A-Za-z0-9\u00b5\u03a9\u00b7\u00b2\u00b3\u2070-\u207f\.\-\^]+)", s):
        tok = m.group(1)
        if len(tok) <= 12:
            plain[tok] += 1

print("== 单位宏内含 / 的不同写法:", len(cnt), "总次数:", sum(cnt.values()))
for k, v in cnt.most_common(200):
    print(v, "|", k)
print("== 纯文本候选:", len(plain))
for k, v in plain.most_common(60):
    print(v, "|", k)
