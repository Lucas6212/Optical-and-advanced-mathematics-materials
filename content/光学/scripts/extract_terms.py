# -*- coding: utf-8 -*-
"""抽取各章候选术语：加粗的纯中文术语（不含公式），按首次出现排序，统计出现次数。"""
import io, os, re, json, glob

P = r"E:\快速传输\839-波动光学与激光原理"
OUT = os.path.join(P, "scripts", "_terms")
os.makedirs(OUT, exist_ok=True)

STOP = set("""一句话 注意 这里 结论 提示 例子 例题 口诀 记法 思路 点评 关键 核心 小步
易错 自检 本节 本章 全书 小结 复习 直觉 记号 提醒 误区 误解 难点 重点 补充 备注 说明
一句话记忆 一句话总纲 一句话定位 物理图像 数字算一遍 量级检验 答题模板 标准流程 必背
四个必背公式 三条 两条 第一步 第1步 第二步 第2步 第三步 第3步 第四步 第4步 第五步 第5步
小步1 小步2 小步3 小步4 小步5 小步6 小结 速记 结论先行 一句话版 本节符号清单 术语""".split())

def files():
    for f in sorted(glob.glob(os.path.join(P, "*.md"))):
        name = os.path.basename(f)
        if not re.match(r"^\d", name):
            continue
        if name.startswith(("00-目录", "物理光学_全本")):
            continue
        yield name, f

pat = re.compile(r"\*\*([^*$A-Za-z0-9\\{}()\[\]=+·\s]{2,14})\*\*")

summary = []
for name, path in files():
    with io.open(path, encoding="utf-8") as h:
        lines = h.read().split("\n")
    first, count = {}, {}
    for i, s in enumerate(lines, 1):
        for m in pat.findall(s):
            t = m.strip("　 ")
            if not t or t in STOP:
                continue
            if re.search(r"[，。、；：？！,.:;?!]", t):
                continue
            first.setdefault(t, i)
            count[t] = count.get(t, 0) + 1
    cand = [(t, first[t], count[t]) for t in first]
    cand.sort(key=lambda x: x[1])
    with io.open(os.path.join(OUT, name.replace(".md", ".tsv")), "w", encoding="utf-8", newline="\n") as h:
        for t, ln, c in cand:
            h.write("%s\t%d\t%d\n" % (t, ln, c))
    summary.append((name, len(cand), sum(1 for t, _, c in cand if c >= 3)))

print("章节\t候选\t出现>=3次")
for s in summary:
    print("%s\t%d\t%d" % s)
print("TOTAL", sum(s[1] for s in summary))
