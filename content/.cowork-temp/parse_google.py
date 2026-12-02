# -*- coding: utf-8 -*-
import re, html, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

with open(r'E:\知识库\.cowork-temp\g_rose.html', 'r', encoding='utf-8', errors='replace') as f:
    raw = f.read()

# Google 结果块: <a href="URL">标题</a> + 附近摘要文本
# 简单粗暴: 找所有 <a> 里的 href 与文字，再取每段 text
blocks = re.findall(r'<a href="/url\?q=([^&"]+)[^"]*"[^>]*>(.*?)</a>', raw, re.S)
seen = set()
out = []
for url, title in blocks:
    if url in seen:
        continue
    seen.add(url)
    t = html.unescape(re.sub(r'<[^>]+>', '', title)).strip()
    if t:
        out.append(f'URL: {url}\nTITLE: {t}\n')

text = html.unescape(re.sub(r'<script.*?</script>', ' ', raw, flags=re.S))
text = re.sub(r'<style.*?</style>', ' ', text, flags=re.S)
text = re.sub(r'<[^>]+>', '\n', text)
text = re.sub(r'\n{2,}', '\n', text)
text = re.sub(r'[ \t]+', ' ', text)

print('===== LINKS =====')
print('\n'.join(out[:20]))
print('===== TEXT SNIPPET (rose context) =====')
idx = 0
count = 0
for m in re.finditer(r'[Rr]ose', text):
    s = max(0, m.start() - 300)
    e = min(len(text), m.end() + 300)
    print('---')
    print(text[s:e].strip())
    count += 1
    if count >= 10:
        break
print(f'\n===== total rose mentions scanned: {count} =====')
