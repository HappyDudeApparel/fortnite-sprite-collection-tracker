#!/usr/bin/env python3
"""Sprite Collection Locker v2.0.66 non-destructive source QA."""
from pathlib import Path
import json
import re
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
html = (root / "index.html").read_text(encoding="utf-8")
pattern = r'const SPRITES=(\[.*?\]);\s*const BACKGROUNDS='
match = re.search(pattern, html, re.S)
assert match, "inline SPRITES JSON missing"
records = json.loads(match.group(1))
assert len(records) == 340
assert len({r["id"] for r in records}) == 340
by_id = {r["id"]: r for r in records}

def collectible(r):
    return (r.get("releaseState") == "released" and r.get("countsTowardCollection", True) is not False
            and not r.get("preview", False) and r.get("status") != "Vaulted"
            and r.get("family") not in ("Dash", "Superman"))

def c(season):
    return sum(collectible(r) for r in records if r.get("season") == season)

assert (c("C7S3"), c("C7S4"), c("C7S5")) == (117, 162, 59)
assert sum(map(c, ("C7S3", "C7S4", "C7S5"))) == 338
c7 = [r for r in records if r.get("season") == "C7S5"]
assert len(c7) == 59 and all(collectible(r) for r in c7)
assert len({r["family"] for r in c7 if collectible(r)}) == 17
assert len([r for r in c7 if r["variantKey"] == "Gold"]) == 14
assert all(collectible(r) and not r["preview"] for r in c7 if r["variantKey"] == "Gold")
assert len([r for r in c7 if r["family"] == "Sir Oscar the Second"]) == 4
assert all(collectible(r) for r in c7 if r["family"] == "Sir Oscar the Second")
assert collectible(by_id[527]) and by_id[527]["family"] == "Kelper"
assert by_id[544]["secretRare"] and collectible(by_id[544])
assert by_id[511]["rarity"] == "Mythic" and by_id[511]["variantKey"] == "Base"
assert len([r for r in c7 if r["family"] == "Sweet Dreams"]) == 1
assert by_id[511]["artworkSourcePage"] == "https://fortnite.gg/sprites/301-sweet-dreams"
assert [by_id[i]["variantKey"] for i in (538, 539, 540, 541, 542, 543, 544)] == ["Base", "Fortune", "Cursed", "Base", "Fortune", "Cursed", "Base"]
for i in range(538, 562):
    r = by_id[i]
    img = root / r["image"]
    assert img.is_file(), str(img)
    b = img.read_bytes()
    assert len(b) > 5000 and b[:4] == b"RIFF" and b[8:12] == b"WEBP", str(img)
    assert r["artworkSourcePage"].startswith("https://fortnite.gg/sprites/")
    print("PORTRAIT VERIFIED", i, img.relative_to(root), len(b))

for r in records:
    if r.get("season") == "C7S5" and collectible(r):
        assert r["image"] and (root / r["image"]).is_file(), (r["id"], r["image"])
    if r["id"] >= 538:
        assert r["variantKey"] in ("Base","Fortune","Cursed","Gold")
for token in ("function isSecretHidden(s)", "c7s5SecretCell", "function isSecretHidden(s){return false}", "59 released portraits", "const APP_VERSION='2.0.66'"):
    assert token in html, token
for key in ("sprite-mobile-v33-selected", "sprite-mobile-v33-levels", "sprite-mobile-v33-favorites", "sprite-mobile-v33-bg", "scl-clean-view-mode"):
    assert key in html, key

with tempfile.TemporaryDirectory() as tmp:
    scripts = re.findall(r'<script\b([^>]*)>([\s\S]*?)</script>', html, re.I)
    for idx, (attrs, script) in enumerate(scripts):
        if "src=" in attrs or not script.strip():
            continue
        js_path = Path(tmp) / f"scl-inline-{idx}.js"
        js_path.write_text(script, encoding="utf-8")
        subprocess.run(["node", "--check", str(js_path)], check=True)
    print("INLINE JS SYNTAX PASS", len(scripts), "tags examined")

try:
    old = subprocess.check_output(["git","show","a78272b012e7fdb522a13e4866e9387b6e631c21:index.html"], cwd=root, text=True)
except subprocess.CalledProcessError:
    old = ""  # shallow or incomplete history: structural checks still apply
if old:
    o = re.search(pattern, old, re.S)
    assert o, "base roster missing"
    original = json.loads(o.group(1))
    orig_map = {r["id"]: r for r in original}
    assert len(original) == 316
    for r in original:
        candidate = by_id.get(r["id"])
        assert candidate, f"lost ID {r['id']}"
        if r["id"] == 511:
            assert {k:v for k,v in candidate.items() if k not in ("rarity","levelUp","artworkSourcePage","artworkStatus")} == {k:v for k,v in r.items() if k not in ("rarity","levelUp","artworkSourcePage","artworkStatus")}
        elif r["id"] == 527:
            assert {k:v for k,v in candidate.items() if k not in ("releaseState","status","preview","countsTowardCollection")} == {k:v for k,v in r.items() if k not in ("releaseState","status","preview","countsTowardCollection")}
        else:
            assert candidate == r, f"altered original {r['id']}"
    print("ORIGINAL DATA PRESERVED except Cursed Kelper release flags and Sweet Dreams verified metadata")

version = json.loads((root/"version.json").read_text())
assets = json.loads((root/"asset-manifest.json").read_text())
pwa = json.loads((root/"manifest.webmanifest").read_text())
sw = (root/"service-worker.js").read_text()
assert version["version"] == assets["version"] == "2.0.66"
assert version["artwork"]["localC7S5PortraitCount"] == 59
assert pwa["start_url"] == "./index.html?v=2.0.66"
assert "sprites-tracker-${APP_VERSION}" in sw or "const APP_VERSION = '2.0.66'" in sw
assert len(set(assets["assets"])) == len(assets["assets"])
for i in range(538, 562):
    assert by_id[i]["image"] in assets["assets"]
print("PASS C7S5 v2.0.66 QA — 59 season, 338 combined, archives unchanged")

# Exact v2.0.65 baseline: no app changes except the two approved metadata fields and version.
baseline = subprocess.check_output(["git", "show", "a5ebc174d22e10102ec06d7fe2503dd079bab3af:index.html"], cwd=root, text=True)
base_match = re.search(pattern, baseline, re.S)
base_records = json.loads(base_match.group(1))
assert [r["id"] for r in records] == [r["id"] for r in base_records]
for before, after in zip(base_records, records):
    if 545 <= before["id"] <= 561:
        assert after["inGameReleaseState"].startswith("Released 2026-11-22")
        assert after["location"] != before["location"]
        assert {k:v for k,v in after.items() if k not in ("location","inGameReleaseState")} == {k:v for k,v in before.items() if k not in ("location","inGameReleaseState")}
    else:
        assert before == after
assert html.replace(match.group(1), base_match.group(1)).replace("2.0.66", "2.0.65") == baseline
assert pwa["id"] == "./sprite-collection-locker-v2.0.30"
print("PASS exact v2.0.65 baseline: all 340 IDs, artwork references, backgrounds, app logic and storage semantics preserved; only approved metadata and version changed")
