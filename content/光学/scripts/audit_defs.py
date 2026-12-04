# -*- coding: utf-8 -*-
import io, os, glob, re, collections, sys

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows, dup = [], []
seen = {}
for f in sorted(glob.glob(os.path.join(P, "*.md"))):
    name = os.path.basename(f)
    if not re.match(r"^(0[0-9][A-Z]?|1[0-9])-", name) or name.startswith("00-目录"):
        continue
    ch = name.split("-")[0]
    with io.open(f, encoding="utf-8") as h:
        for i, line in enumerate(h, 1):
            m = re.search(r"\[!info\] [^：]*定义[^：]*：(.+)$", line.strip())
            if not m:
                continue
            t = m.group(1).strip()
            key = re.sub(r"（.*?）|\(.*?\)|和.*$|与.*$|及.*$", "", t).strip()
            rows.append((ch, t))
            if key in seen:
                dup.append((key, seen[key], "%s:%d" % (name, i)))
            else:
                seen[key] = "%s:%d" % (name, i)

print("定义块总数:", len(rows))
print("按规范键去重后:", len(seen))
for d in dup:
    print("  重复:", d)

by = collections.OrderedDict()
for ch, t in rows:
    by.setdefault(ch, []).append(t)

out = ["", "## 六、全书术语定义覆盖清单（%d 条）" % len(rows), "",
       "每章只列本处首次给出定义的术语；全书同名只此一处。", "",
       "| 章 | 条数 | 定义覆盖的术语 |", "|---|---|---|"]
for ch, ts in by.items():
    out.append("| %s | %d | %s |" % (ch, len(ts), "、".join(ts)))
out.append("")

fm = os.path.join(P, "术语与符号统一-修订说明.md")
with io.open(fm, encoding="utf-8") as h:
    txt = h.read()
txt = re.sub(r"\n## 六、全书术语定义覆盖清单.*$", "", txt, flags=re.S).rstrip("\n")
with io.open(fm, "w", encoding="utf-8", newline="\n") as h:
    h.write(txt + "\n" + "\n".join(out) + "\n")

for ch, ts in by.items():
    print(ch, len(ts))
