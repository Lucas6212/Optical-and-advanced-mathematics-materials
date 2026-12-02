# -*- coding: utf-8 -*-
import io
P = r"E:\快速传输\839-波动光学与激光原理\术语与符号统一-修订说明.md"
lines = io.open(P, encoding="utf-8").read().split("\n")
j = [i for i, ln in enumerate(lines) if ln.startswith("## 三、定义 callout")]
assert len(j) == 1
j = j[0]
last = j - 1
while lines[last] == "":
    last -= 1
assert lines[last].startswith("- **")

entry = (
    "- **修复：16 章的同步冲突（2026-12-01）**：目录里出现 `16-光学谐振腔-保姆级版.sync-conflict-20261129-212245-C7YZZ2E.md`，"
    "用户问哪份新。核对内容：冲突副本 120 KB／1705 行，含 11-25、11-26 的全部改动"
    "（$\\tau_p$ 24 处、品质因数定义框、三档表两处、逐档细说、图 16-1～16-17、节号 16.x）；"
    "同名主文件只有 89 KB／1503 行，是\"保姆级 v1.0（2026-11-04）\"那一代（节号 0.x／6.x、`[!info]` 仅 1 处、"
    "$\\tau_R$ 10 处、无三档表、插图仅 4 处），**内容更旧但 mtime 更晚**（同步工具保留mtime，时间戳不可作为判据）。"
    "按用户指示处理：① 旧稿移入 `旧版章节/16-光学谐振腔-保姆级版-v1.0-1104.md`；"
    "② 冲突副本内容写回主文件名（123309 B）；③ 删除冲突副本；"
    "④ 顺带删掉 `.obsidian/` 下两个 `sync-conflict-*.json`（appearance、core-plugins）。"
    "复核：数学完整性 0 异常、定义块 184/184、16 章标题与引用 0 异常、图号 16-1～16-17 连续、"
    "目录下已无 `sync-conflict` 残留；脚本 `scripts/resolve_sync_conflict_16.py`。"
)
lines.insert(last + 1, entry)
out = "\n".join(lines)
io.open(P, "w", encoding="utf-8", newline="\n").write(out)
print("控制字符:", [k + 1 for k, ch in enumerate(out) if ord(ch) < 32 and ch not in "\n\t"])
