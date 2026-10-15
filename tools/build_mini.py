#!/usr/bin/env python3
"""Build a mini pictrace source tree (synthetic tiny images) for fast Jekyll builds.

Usage: python3 build_mini.py <repo_dir> <mini_src_dir>
Copies templates/config from the repo, creates a small synthetic images/ tree
(with adversarial cases: multi-year same-name locations with different locnums,
non-ASCII names, tilde sort keys, an AVIF pair, a >5-location year).
"""
import base64, os, shutil, subprocess, sys

repo, mini = sys.argv[1], sys.argv[2]

JPEG = base64.b64decode(
    "/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAgGBgcGBQgHBwcJCQgKDBQNDAsLDBkSEw8UHRofHh0a"
    "HBwgJC4nICIsIxwcKDcpLDAxNDQ0Hyc5PTgyPC4zNDL/wAALCAABAAEBAREA/8QAFAABAAAAAAAA"
    "AAAAAAAAAAAACf/EABQQAQAAAAAAAAAAAAAAAAAAAAD/2gAIAQEAAD8AVN//2Q==")

if os.path.exists(mini):
    shutil.rmtree(mini)
os.makedirs(mini)

# 1) copy build inputs
for item in ["_config.yml", "_data", "_includes", "_layouts", "assets", "index.html",
             "mklocations.sh"]:
    src = os.path.join(repo, item)
    dst = os.path.join(mini, item)
    if os.path.isdir(src):
        shutil.copytree(src, dst)
    else:
        shutil.copy2(src, dst)

# 2) synthetic image inventory: (year, locdir, [basenames])
inventory = [
    ("2024", "01_Berlin", ["DSCF0001", "DSCF0002"]),
    ("2025", "01_Berlin", ["DSCF0101"]),
    ("2025", "02_Oberwiesenthal", ["~01_DSCF0401", "DSCF0402"]),
    ("2025", "07_Wiesbaden", ["DSCF0201"]),
    ("2025", "10_Osnabr\u00fcck", ["DSCF0301"]),
    ("2026", "01_London", ["DSCF0501"]),
    ("2026", "02_Morocco", ["DSCF0601", "DSCF0602"]),
    ("2026", "10_Thessaloniki", ["DSCF0701"]),
    ("2026", "11_Utrecht", ["DSCF0801"]),
    ("2026", "12_Wiesbaden", ["DSCF0901"]),
    ("2026", "15_Rocktreff", ["DSCF1001", "DSCF1002", "DSCF1003"]),
    ("2026", "16_Paris", ["DSCF1101"]),
    ("2026", "17_Athens", ["DSCF1201"]),
]
for year, loc, basenames in inventory:
    for sub in ("fulls", "thumbs"):
        d = os.path.join(mini, "images", year, loc, sub)
        os.makedirs(d, exist_ok=True)
        for b in basenames:
            with open(os.path.join(d, b + ".jpg"), "wb") as f:
                f.write(JPEG)
# one AVIF pair (DSCF1003 in Rocktreff fulls+thumbs)
for sub in ("fulls", "thumbs"):
    with open(os.path.join(mini, "images", "2026", "15_Rocktreff", sub, "DSCF1003.avif"), "wb") as f:
        f.write(b"\x00\x00\x00 ftypavif\x00\x00\x00\x00avifmif1")  # dummy bytes (build-only)

# 3) generate location stubs with the repo's generator
r = subprocess.run(["bash", os.path.join(mini, "mklocations.sh")], capture_output=True, text=True)
print("mklocations.sh:", r.stdout.strip(), r.stderr.strip())

print("mini source ready at", mini)
