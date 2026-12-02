# -*- coding: utf-8 -*-
"""全局唯一定义：每个术语全书只插一次 [!info] 定义 callout。
registry.json 记录 术语 -> 文件，供后续批次去重。"""
import io, os, re, json, glob, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup")
REG = os.path.join(P, "scripts", "_defs", "registry.json")
os.makedirs(os.path.dirname(REG), exist_ok=True)
os.makedirs(BAK, exist_ok=True)

def key_of(term):
    t = re.sub(r"\s*\$[^$]*\$", "", term)
    t = t.split("/")[0].split("（")[0].strip()
    return t

def load_registry():
    if os.path.exists(REG):
        with io.open(REG, encoding="utf-8") as h:
            return json.load(h)
    return {}

def save_registry(reg):
    with io.open(REG, "w", encoding="utf-8", newline="\n") as h:
        json.dump(reg, h, ensure_ascii=False, indent=1, sort_keys=True)

def existing_terms():
    """扫描全书已有的『定义：X』标题，返回已定义术语集合。"""
    terms = set()
    for f in glob.glob(os.path.join(P, "*.md")):
        with io.open(f, encoding="utf-8") as h:
            for line in h:
                if "定义：" in line:
                    t = key_of(line.split("定义：", 1)[1])
                    if t:
                        terms.add(t)
    return terms

def insert(fn, items, reg):
    f = os.path.join(P, fn)
    with io.open(f, encoding="utf-8") as h:
        lines = h.read().split("\n")
    b = os.path.join(BAK, fn + ".bak")
    if not os.path.exists(b):
        shutil.copyfile(f, b)
    report = []
    for term, text in items:
        k = key_of(term)
        if k in reg:
            report.append("SKIP(全局已有→%s) %s" % (reg[k], k)); continue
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
            report.append("MISS %s" % k); continue
        j = idx
        while j + 1 < len(lines) and lines[j + 1].strip() != "":
            j += 1
        block = ["", "> [!info] 定义：%s" % k] + ["> " + x if x else ">" for x in text.split("\n")] + [""]
        lines[j + 1:j + 1] = block
        reg[k] = fn
        report.append("OK %s" % k)
    with io.open(f, "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(lines))
    print("==", fn)
    for r in report:
        print("   ", r)
    return reg

def run(batch):
    reg = load_registry()
    for t in existing_terms():
        reg.setdefault(t, "(已存在)")
    for fn, items in batch.items():
        reg = insert(fn, items, reg)
    save_registry(reg)
    print("registry size:", len(reg))
