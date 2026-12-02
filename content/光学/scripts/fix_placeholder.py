# -*- utf-8 -*-
import io, glob, os
d = r"E:\快速传输\839-波动光学与激光原理"
for f in sorted(glob.glob(os.path.join(d, "*.md"))):
    s = io.open(f, encoding="utf-8").read()
    if "@@K" in s:
        print(os.path.basename(f), s.count("@@K"))
        s = s.replace(u"\u9608\u503c\u589e\u76ca\u7cfb\u6570@@K", u"\u9608\u503c\u589e\u76ca\u7cfb\u6570")
        s = s.replace(u"\u9608\u503c\u589e\u76ca@@K", u"\u9608\u503c\u589e\u76ca\u7cfb\u6570")
        s = s.replace("@@K", "")
        io.open(f, "w", encoding="utf-8").write(s)
        print("  修完剩余", s.count("@@K"))
