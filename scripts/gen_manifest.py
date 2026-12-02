#!/usr/bin/env python3
"""扫描 problems/ 目录，生成网页用的 manifest.json 静态索引。"""
import json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = []
for root, _, fs in os.walk(os.path.join(ROOT, 'problems')):
    for f in fs:
        if f.endswith('.md'):
            p = os.path.relpath(os.path.join(root, f), ROOT).replace(os.sep, '/')
            files.append({'path': p})
files.sort(key=lambda x: x['path'], reverse=True)
data = {
    'generated': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),
    'files': files,
}
with open(os.path.join(ROOT, 'manifest.json'), 'w', encoding='utf-8') as fh:
    json.dump(data, fh, ensure_ascii=False, indent=2)
print('manifest.json: %d files' % len(files))
