#!/usr/bin/env python3
# 產生 manifest.json（圖檔／音樂資料包清單）
# 用法：在遊戲資料夾執行  python3 make-manifest.py
# 每次「新增、刪除、替換」image/ 或 music/ 內的檔案後都要重新執行一次，再把 manifest.json 一起上傳。
# 玩家連線時，遊戲會抓 manifest.json 與本機比對：有新增／更動／移除就必須先下載完資料包才能進入遊戲。
import hashlib, json, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DIRS = ['image', 'music']
EXT = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg', '.mp4', '.webm',
       '.mp3', '.ogg', '.wav', '.m4a', '.aac', '.flac'}

files = {}
for d in DIRS:
    base = os.path.join(ROOT, d)
    if not os.path.isdir(base):
        continue
    for dp, dn, fn in os.walk(base):
        dn.sort()
        for f in sorted(fn):
            if os.path.splitext(f)[1].lower() not in EXT:
                continue
            full = os.path.join(dp, f)
            rel = os.path.relpath(full, ROOT).replace(os.sep, '/')
            with open(full, 'rb') as fh:
                data = fh.read()
            files[rel] = {'s': len(data), 'h': hashlib.sha1(data).hexdigest()[:12]}

# 版本號 = 全部檔案路徑＋內容雜湊的摘要：內容沒變，版本就不變
ver = hashlib.sha1(json.dumps(files, sort_keys=True).encode()).hexdigest()[:10]
total = sum(v['s'] for v in files.values())

lines = ['{', '"v":%s,' % json.dumps(ver), '"n":%d,' % len(files), '"size":%d,' % total, '"files":{']
items = sorted(files.items())
for i, (k, v) in enumerate(items):
    lines.append('%s:{"s":%d,"h":%s}%s' % (json.dumps(k, ensure_ascii=False), v['s'], json.dumps(v['h']),
                                           ',' if i < len(items) - 1 else ''))
lines += ['}', '}']
with open(os.path.join(ROOT, 'manifest.json'), 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(lines) + '\n')

n_music = sum(1 for k in files if k.startswith('music/'))
print('manifest.json 已更新：版本 %s，共 %d 個檔案（圖 %d、音樂 %d），%.1f MB' %
      (ver, len(files), len(files) - n_music, n_music, total / 1048576))
if n_music == 0:
    print('提醒：music/ 資料夾內目前沒有音樂檔（town.mp3、battle.mp3…），清單裡也就不會有音樂。', file=sys.stderr)
