# -*- coding: utf-8 -*-
"""C 方案：章.部分.节 三级编号。
- 标题 ## x.y -> ## <ch>.x.y；### x.y.z -> ### <ch>.x.y.z
- 正文「x.y 节」「第 x.y 节」「x.y～x.y」「x.y、x.y 节」同步加章号前缀
19 附录用 A/B/C 编号，不动。
"""
import io, os, re, shutil

P = r"E:\快速传输\839-波动光学与激光原理"
BAK = os.path.join(P, "scripts", "_backup3")
os.makedirs(BAK, exist_ok=True)

NUM = r"\d{1,2}\.\d{1,2}(?:\.\d{1,2})?"

for ch in range(14, 19):
    fn = [f for f in os.listdir(P) if f.startswith("%d-" % ch) and f.endswith(".md")][0]
    p = os.path.join(P, fn)
    shutil.copyfile(p, os.path.join(BAK, fn + ".bak3"))
    t = io.open(p, encoding="utf-8").read()
    lines = t.split("\n")
    cnt_h = cnt_r = 0

    def pref(num):
        first = num.split(".")[0]
        return num if first == str(ch) else "%d.%s" % (ch, num)

    for i, s in enumerate(lines):
        if s.startswith("#"):
            m = re.match(r"^(##+) (" + NUM + r")", s)
            if m:
                old = m.group(2)
                if old.split(".")[0] != str(ch):
                    lines[i] = s[:m.start(2)] + pref(old) + s[m.end(2):]
                    cnt_h += 1
            continue
        if "节" not in s:
            continue
        orig = s
        # 列表：x.y、x.y 节
        s = re.sub(r"(" + NUM + r")((?:、|，|,)\s*)(" + NUM + r")(\s*节)",
                   lambda m: pref(m.group(1)) + m.group(2) + pref(m.group(3)) + m.group(4), s)
        # 区间：x.y～x.y
        s = re.sub(r"(" + NUM + r")(～|~|—)((?:" + NUM + r"))(\s*节)",
                   lambda m: pref(m.group(1)) + m.group(2) + pref(m.group(3)) + m.group(4), s)
        # 单点：x.y 节（含「第 x.y 节」）
        s = re.sub(r"(" + NUM + r")(\s*节)",
                   lambda m: pref(m.group(1)) + m.group(2), s)
        if s != orig:
            lines[i] = s
            cnt_r += 1

    io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    print("%s  标题 %d  引用 %d" % (fn, cnt_h, cnt_r))
