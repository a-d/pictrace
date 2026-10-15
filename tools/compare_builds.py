#!/usr/bin/env python3
"""Compare mini-old (pre-change) vs mini-new (post-change) builds."""
import os, re, sys

OLD = sys.argv[1]
NEW = sys.argv[2]

def read(p):
    return open(p, encoding='utf-8').read()

def pages(root):
    out = {}
    for r, d, fs in os.walk(root):
        for f in fs:
            if f.endswith('.html'):
                out[os.path.relpath(os.path.join(r, f), root)] = read(os.path.join(r, f))
    return out

def spot(html):
    m = re.search(r'<nav id="spot".*?</nav>', html, re.S)
    return m.group(0) if m else ''

def links(block):
    return re.findall(r'<a href="([^"]*)"(?: data-page="([^"]*)")?>(.*?)</a>', block, re.S)

def nav(html):
    m = re.search(r'<nav class="location-links".*?</nav>', html, re.S)
    return m.group(0) if m else ''

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

old, new = pages(OLD), pages(NEW)
print('== page sets ==')
print('added:  ', sorted(set(new) - set(old)))
print('removed:', sorted(set(old) - set(new)))

print('\n== popover equivalence on shared pages (NEW href must equal OLD data-page) ==')
bad = 0
for rel in sorted(set(old) & set(new)):
    ol, nl = links(spot(old[rel])), links(spot(new[rel]))
    mm = [(ot, oh, odp, nh) for (oh, odp, ot), (nh, ndp, nt) in zip(ol, nl) if ot != nt or nh != odp]
    if len(ol) != len(nl) or mm:
        bad += 1
        print(f'  {rel}: old={len(ol)} new={len(nl)} MISMATCHES={len(mm)}')
        for m in mm[:6]:
            print('     text=%r old_href=%r old_data_page=%r new_href=%r' % m)
    else:
        print(f'  {rel}: {len(ol)} links OK')
print('popover mismatch pages:', bad)

print('\n== data-page leftovers in new build ==')
left = [rel for rel, h in new.items() if 'data-page' in h]
print('  none' if not left else left)

print('\n== rest-of-page comparison (spot block replaced by marker) ==')
for rel in sorted(set(old) & set(new)):
    o2 = old[rel].replace(spot(old[rel]), 'SPOT')
    n2 = new[rel].replace(spot(new[rel]), 'SPOT')
    if o2 != n2:
        i = next((k for k in range(min(len(o2), len(n2))) if o2[k] != n2[k]), min(len(o2), len(n2)))
        print(f'  {rel}: DIFFERS at {i} (old {len(o2)}B, new {len(n2)}B)')
        print('    old: ...%r' % o2[max(0, i-60):i+80])
        print('    new: ...%r' % n2[max(0, i-60):i+80])
    else:
        print(f'  {rel}: identical')

print('\n== new year pages ==')
for rel in sorted(set(new) - set(old)):
    h = new[rel]
    title = re.search(r'<title>(.*?)</title>', h)
    year_sections = re.findall(r'<section class="year"[^>]*year="(\d+)"[^>]*id="(p-\d+)"', h)
    loc_sections = re.findall(r'<section class="location"[^>]*id="(p-\d+-\d+)"', h)
    nav_links = re.findall(r'<a href="([^"]*)" data-year="([^"]*)" data-loc="([^"]*)">([^<]*)</a>', nav(h))
    spot_links = links(spot(h))
    preloads = re.findall(r'<link rel="preload" as="image"[^>]*href="([^"]*)"', h)
    print(f'  {rel}: title={title.group(1) if title else None!r}')
    print(f'    year sections: {year_sections}')
    print(f'    prerendered locations: {loc_sections}')
    print(f'    nav links ({len(nav_links)}): {[l[0] for l in nav_links]}')
    print(f'    spot links: {len(spot_links)}; first 3: {[(l[0], l[2]) for l in spot_links[:3]]}')
    print(f'    preloads ({len(preloads)}): {preloads[:3]}')
    print(f'    nav h2: {re.search(r"<h2>(.*?)</h2>", nav(h)).group(1)!r}')
