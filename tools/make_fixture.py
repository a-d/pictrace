#!/usr/bin/env python3
"""Build a file:// fixture from a Jekyll build: rewrite absolute URLs to relative
(per file depth) and inject a fetch stub serving the built location pages."""
import json, os, re, shutil, sys

SRC, DST = sys.argv[1], sys.argv[2]
ONLY_YEAR = sys.argv[3] if len(sys.argv) > 3 else None

if os.path.exists(DST):
    shutil.rmtree(DST)
shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns('images'))
if os.path.isdir(os.path.join(SRC, 'images')):
    os.symlink(os.path.join(SRC, 'images'), os.path.join(DST, 'images'))

# 1) rewrite absolute URLs -> relative
for root, dirs, files in os.walk(DST):
    for f in files:
        if not f.endswith('.html'):
            continue
        p = os.path.join(root, f)
        rel = os.path.relpath(root, DST)
        depth = 0 if rel == '.' else len(rel.split(os.sep))
        prefix = '../' * depth
        s = open(p, encoding='utf-8').read()
        s = re.sub(r'((?:href|src|srcset)=")/', lambda m: m.group(1) + prefix, s)
        # directory-style page URLs -> explicit index.html so file:// serves the page
        s = re.sub(r'(href="(?:\.\./)*)(\d{4})/(\d\d_[^"/]+)/"', r'\1\2/\3/index.html"', s)
        s = re.sub(r'(href="(?:\.\./)*)(\d{4})/"', r'\1\2/index.html"', s)
        open(p, 'w', encoding='utf-8', newline='').write(s)

# 2) fetch-stub map: year/locdir -> page text (read from the rewritten fixture)
pages = {}
for root, dirs, files in os.walk(DST):
    if 'index.html' not in files:
        continue
    rel = os.path.relpath(root, DST)
    if rel == '.':
        continue
    parts = rel.split(os.sep)
    if len(parts) == 2 and re.fullmatch(r'\d{4}', parts[0]):
        if ONLY_YEAR and parts[0] != ONLY_YEAR:
            continue
        key = parts[0] + '/' + parts[1]
        pages[key] = open(os.path.join(root, 'index.html'), encoding='utf-8').read()
print('stub pages:', sorted(pages))

stub = (
    '<script>window.__STUBPAGES=' + json.dumps(pages, ensure_ascii=False).replace('</', '<\\/') + ';'
    'window.fetch=function(u){var s=String(u),d=s;try{d=decodeURIComponent(s);}catch(e){}'
    'var m=/(\\d{4})\\/(\\d\\d_[^\\/]+)\\//.exec(d);'
    'if(m&&window.__STUBPAGES[m[1]+"/"+m[2]]){return Promise.resolve({ok:true,status:200,'
    'text:function(){return Promise.resolve(window.__STUBPAGES[m[1]+"/"+m[2]]);}});}'
    'return Promise.reject(new Error("stub: no page for "+u));};</script>'
)

for root, dirs, files in os.walk(DST):
    for f in files:
        if f.endswith('.html'):
            p = os.path.join(root, f)
            s = open(p, encoding='utf-8').read()
            s = s.replace('</head>', stub + '</head>', 1)
            open(p, 'w', encoding='utf-8', newline='').write(s)

print('fixture ready at', DST)
