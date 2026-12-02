# -*- coding: utf-8 -*-
import io, os, re, collections, glob

BASE = r"E:\快速传输\839-波动光学与激光原理"
files = sorted(glob.glob(os.path.join(BASE, "*.md")))

tok = re.compile(r"\$([^$]{1,40})\$")


def toks(line):
    return tok.findall(line)


def main():
    for f in files:
        name = os.path.basename(f)
        if name.startswith("未命名") or name.startswith("物理光学_全本"):
            continue
        lines = io.open(f, encoding="utf-8").read().split("\n")
        stats = collections.Counter()
        samples = collections.defaultdict(list)
        for i, ln in enumerate(lines, 1):
            # 光程差所在行出现的符号
            if "光程差" in ln:
                for t in toks(ln):
                    if re.fullmatch(r"(\\mathcal\{D\}|\\Delta|\\delta|D|\\mathit\{D\}|\\mathscr\{D\}|\\Delta L|L)", t.strip()):
                        stats["光程差:" + t.strip()] += 1
                        if len(samples["光程差:" + t.strip()]) < 3:
                            samples["光程差:" + t.strip()].append((i, ln.strip()[:110]))
            # 级次
            if "级次" in ln:
                for t in toks(ln):
                    if re.fullmatch(r"(k|m|N|j|q)", t.strip()):
                        stats["级次:" + t.strip()] += 1
                        if len(samples["级次:" + t.strip()]) < 3:
                            samples["级次:" + t.strip()].append((i, ln.strip()[:110]))
        if stats:
            print("### " + name)
            for k, v in stats.items():
                print("  %s  x%d" % (k, v))
                for i, s in samples[k]:
                    print("     L%d %s" % (i, s))


if __name__ == "__main__":
    main()
