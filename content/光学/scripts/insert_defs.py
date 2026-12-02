# -*- coding: utf-8 -*-
"""在每章术语首次出现处插入 [!info] 定义 callout。批量数据放 _defs/batchN.json。"""
import io, os, re, json, sys, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup"); os.makedirs(BAK, exist_ok=True)

def key_of(term):
    t = re.sub(r"\s*\$[^$]*\$", "", term)          # 去掉 $...$
    t = t.split("/")[0].split("（")[0].strip()
    return t

def insert(fn, items):
    f = os.path.join(P, fn)
    with io.open(f, encoding="utf-8") as h:
        lines = h.read().split("\n")
    b = os.path.join(BAK, fn + ".bak")
    if not os.path.exists(b):
        shutil.copyfile(f, b)
    report = []
    for term, text in items:
        k = key_of(term)
        if any(("定义：" in s and k in s) for s in lines):
            report.append("SKIP(已有定义) " + k); continue
        idx = None
        for i, s in enumerate(lines):
            if s.startswith(("#", "|", ">")):
                continue
            if ("**%s**" % k) in s:
                idx = i; break
        if idx is None:
            for i, s in enumerate(lines):
                if s.startswith(("#", "|", ">")):
                    continue
                if k in s:
                    idx = i; break
        if idx is None:
            report.append("MISS " + k); continue
        j = idx
        while j + 1 < len(lines) and lines[j + 1].strip() != "":
            j += 1
        block = ["", "> [!info] 定义：%s" % k] + ["> " + x if x else ">" for x in text.split("\n")] + [""]
        lines[j + 1:j + 1] = block
        report.append("OK line~%d %s" % (idx + 1, k))
    with io.open(f, "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(lines))
    print("==", fn); [print("  ", r) for r in report]

if __name__ == "__main__":
    path = sys.argv[1]
    with io.open(path, encoding="utf-8") as h:
        data = json.load(h)
    for fn, items in data.items():
        insert(fn, items)
