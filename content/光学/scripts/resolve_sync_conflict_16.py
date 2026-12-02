# -*- coding: utf-8 -*-
import io, os, shutil, hashlib

P = r"E:\快速传输\839-波动光学与激光原理"
main = os.path.join(P, "16-光学谐振腔-保姆级版.md")
conf = os.path.join(P, "16-光学谐振腔-保姆级版.sync-conflict-20261129-212245-C7YZZ2E.md")
arch = os.path.join(P, "旧版章节", "16-光学谐振腔-保姆级版-v1.0-1104.md")

# 0) 前置检查
assert os.path.exists(main) and os.path.exists(conf), "文件缺失"
assert not os.path.exists(arch), "归档目标已存在：" + arch
old_md5 = hashlib.md5(open(main, "rb").read()).hexdigest()
print("旧稿 md5:", old_md5[:10], "| 大小:", os.path.getsize(main))

# 1) 主文件挪进 旧版章节（改名标注版本与日期）
shutil.move(main, arch)
print("已归档 ->", os.path.relpath(arch, P), os.path.getsize(arch), "bytes")

# 2) 冲突文件内容写成主文件名
txt = io.open(conf, encoding="utf-8").read()
io.open(main, "w", encoding="utf-8", newline="\n").write(txt)
print("已写回主文件:", os.path.getsize(main), "bytes")

# 校验内容一致（归一化换行后比较）
assert io.open(main, encoding="utf-8").read() == txt, "写回内容不一致"

# 删除冲突文件
os.remove(conf)
print("已删除冲突文件")

# 3) 清理 .obsidian 的两个配置冲突副本
obs = os.path.join(P, ".obsidian")
for f in ("appearance.sync-conflict-20261118-212404-22KQP2W.json",
          "core-plugins.sync-conflict-20261110-181723-22KQP2W.json"):
    p = os.path.join(obs, f)
    if os.path.exists(p):
        os.remove(p)
        print("已删除 .obsidian/" + f)

print("\n=== 现状 ===")
for f in sorted(os.listdir(P)):
    if "16-光学谐振腔" in f:
        p = os.path.join(P, f)
        print(" ", f, os.path.getsize(p), "bytes")
print("  旧版章节/16-光学谐振腔-保姆级版-v1.0-1104.md", os.path.getsize(arch), "bytes")
print("  残留 sync-conflict：", [f for f in os.listdir(P) if "sync-conflict" in f])
