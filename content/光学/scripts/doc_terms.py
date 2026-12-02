# -*- coding: utf-8 -*-
import io, os, glob, re, collections

P = r"E:\快速传输\839-波动光学与激光原理"
rows, counts = [], collections.OrderedDict()
for f in sorted(glob.glob(os.path.join(P, "*.md"))):
    name = os.path.basename(f)
    if not re.match(r"^\d", name) or name.startswith("00-目录"):
        continue
    ch = name.split("-")[0]
    with io.open(f, encoding="utf-8") as h:
        for line in h:
            m = re.search(r"\[!info\] 定义：(.+)$", line.strip())
            if m:
                rows.append((ch, name, m.group(1).strip()))
                counts[ch] = counts.get(ch, 0) + 1

out = ["", "## 六、全书术语定义覆盖清单（%d 条）" % len(rows), "",
       "每章只列本处首次给出定义的术语；全书同名只此一处。", "",
       "| 章 | 条数 | 定义覆盖的术语 |", "|---|---|---|"]
by = collections.OrderedDict()
for ch, name, t in rows:
    by.setdefault(ch, []).append(t)
for ch, ts in by.items():
    out.append("| %s | %d | %s |" % (ch, len(ts), "、".join(ts)))
out.append("")
fm = os.path.join(P, "术语与符号统一-修订说明.md")
with io.open(fm, encoding="utf-8") as h:
    txt = h.read()
txt = re.sub(r"\n## 六、全书术语定义覆盖清单.*$", "", txt, flags=re.S)
txt = txt.rstrip("\n") + "\n" + "\n".join(out) + "\n"
with io.open(fm, "w", encoding="utf-8", newline="\n") as h:
    h.write(txt)
print("total", len(rows))
for ch, t in by.items():
    print(ch, len(t))
