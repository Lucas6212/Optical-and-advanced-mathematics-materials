# -*- coding: utf-8 -*-
"""补漏：把未加章号的零散引用、符号表「首次出现」列、路线图「对应原文小节」列一并改到 14.x.y 形式。"""
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理"
NUM = r"\d{1,2}\.\d{1,2}"

def fn_of(ch):
    return [f for f in os.listdir(P) if f.startswith("%d-" % ch) and f.endswith(".md")][0]

def load(ch):
    return io.open(os.path.join(P, fn_of(ch)), encoding="utf-8").read().split("\n")

def save(ch, L):
    io.open(os.path.join(P, fn_of(ch)), "w", encoding="utf-8", newline="\n").write("\n".join(L))

def part_counts(L, ch):
    d = {}
    for s in L:
        m = re.match(r"^## %d\.(\d+)\.(\d+)" % ch, s)
        if m:
            p, sec = int(m.group(1)), int(m.group(2))
            d[p] = max(d.get(p, 0), sec)
    return d

for ch in range(14, 19):
    L = load(ch)
    cnt = part_counts(L, ch)
    changes = []

    def pref(n):
        return n if n.split(".")[0] == str(ch) else "%d.%s" % (ch, n)

    header = ""
    for i, s in enumerate(L):
        if s.startswith("|"):
            if i == 0 or not L[i - 1].startswith("|"):
                header = s
        if s.startswith("#"):
            header = ""

        # A. 零散引用：见 X.Y / 跳过：X.Y 的 / 回看 列表
        if "节" not in s and not s.startswith("#"):
            new = s
            new = re.sub(r"(见\s*)(" + NUM + r")(?![\d.])", lambda m: m.group(1) + pref(m.group(2)), new)
            new = re.sub(r"(跳过\*\*：)(" + NUM + r")(\s*的)", lambda m: m.group(1) + pref(m.group(2)) + m.group(3), new)
            if "回看" in s:
                new = re.sub(r"(?<![\d.])(" + NUM + r")(?![\d.])", lambda m: pref(m.group(1)), new)
            if new != s:
                L[i] = new
                changes.append("引用: " + new.strip()[:70])
                s = new

        # B. 符号表：表头含 首次出现/回看/出处，最后一格是裸编号
        if s.startswith("|") and any(k in header for k in ("首次出现", "回看", "出处")):
            cells = s.strip().strip("|").split("|")
            if len(cells) >= 3 and re.fullmatch(r"\s*" + NUM + r"\s*", cells[-1]):
                cells[-1] = " " + pref(cells[-1].strip()) + " "
                L[i] = "|" + "|".join(cells) + "|"
                changes.append("符号表: " + L[i][:60])

        # C. 路线图：含「对应」的表，编号格换成该部分的节区间
        if s.startswith("|") and "对应" in header:
            cells = s.strip().strip("|").split("|")
            m = re.match(r"\s*(?:第\s*)?(\d+)\s*部分", cells[0])
            if m:
                k = int(m.group(1))
                n = cnt.get(k)
                for j, c in enumerate(cells[1:], 1):
                    if re.fullmatch(r"\s*\d{2}\.\d+(?:[、～,]\s*\d{2}\.\d+)*\s*", c) and n:
                        rng = "%d.%d.1～%d.%d.%d" % (ch, k, ch, k, n)
                        cells[j] = " " + rng + " "
                        L[i] = "|" + "|".join(cells) + "|"
                        changes.append("路线图: " + L[i][:70])
                        break

    save(ch, L)
    print("== %s  改动 %d" % (fn_of(ch), len(changes)))
    for c in changes[:10]:
        print("   ", c)
