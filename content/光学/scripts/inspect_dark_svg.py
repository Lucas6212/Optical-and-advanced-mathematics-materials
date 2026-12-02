# -*- utf-8 -*-
import io, os, re

P = r"E:\快速传输\839-波动光学与激光原理\figures"
for f in sorted(os.listdir(P)):
    if not f.endswith(".svg"):
        continue
    s = io.open(os.path.join(P, f), encoding="utf-8").read()
    if "#15233b" in s.lower():
        print("FILE", f, len(s))
        print(s[:1500])
        print("...")
        print("style blocks:", len(re.findall(r"<style", s)))
        print("stroke colors:", re.findall(r'stroke="#([0-9a-fA-F]{3,8})"', s)[:12])
        break
