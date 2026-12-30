#!/usr/bin/env python3
"""Verify every /workspace/...:line and DE1/DE2/APH/DE-W4 citation in written de/ and en/ files."""
import os, re, json, sys

ROOT = "/workspace/schopenhauer-wwv-ki"
ALIASES = {
    "DE1": "/workspace/schopenhauer-likeness/sources/welt-als-wille-und-vorstellung-bd1-de-grisebach-reclam-1892-textgrid-4k456.txt",
    "DE2": "/workspace/schopenhauer-likeness/sources/welt-als-wille-und-vorstellung-bd2-de-grisebach-reclam-1892-textgrid-4k4r0.txt",
    "APH": "/workspace/schopenhauer-seed/sources/aphorismen-zur-lebensweisheit-de-pg47406.txt",
    "DE-W4": "/workspace/schopenhauer-likeness/sources/saemmtliche-werke-bd4-frauenstaedt-brockhaus-1874-willen-in-der-natur-grundprobleme-ocr-longs-normalized-ia-bsb11916020.txt",
}

with open(os.path.join(ROOT, "tools/plan_data.json")) as f:
    plan = json.load(f)

cache = {}
def get_lines(path):
    if path not in cache:
        if not os.path.exists(path):
            cache[path] = None
        else:
            with open(path, encoding="utf-8", errors="replace") as f:
                cache[path] = f.read().splitlines()
    return cache[path]

pat_ws = re.compile(r"\x60(/workspace/[^\x60\s:]+):(\d+)(?:[–-](\d+))?(?:,\s*(\d+))?\x60")
pat_al = re.compile(r"\x60(DE1|DE2|APH|DE-W4):(\d+)(?:[–-](\d+))?(?:,\s*(\d+))?\x60")

errors = []
checked = 0
written_files = []

all_secs = [s for p in plan["parts"] for s in p["sections"]]
for s in all_secs:
    for lang, key in [("de", "de_file"), ("en", "en_file")]:
        rel = s.get(key) or s.get(lang + "_path") or s.get(lang + "_file")
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            continue
        txt = open(p, encoding="utf-8").read()
        if "STATUS: PLANNED" in txt:
            continue
        written_files.append((s.get("slug", s.get("id", "?")), lang, rel, len(txt.split())))
        for m in pat_ws.finditer(txt):
            path, l1 = m.group(1), int(m.group(2))
            l2 = int(m.group(3)) if m.group(3) else l1
            checked += 1
            lines = get_lines(path)
            if lines is None:
                errors.append(f"{rel}: MISSING FILE {path}")
            elif l1 < 1 or l2 > len(lines):
                errors.append(f"{rel}: OUT OF RANGE {path}:{l1}-{l2} (total {len(lines)})")
            elif not lines[l1 - 1].strip():
                errors.append(f"{rel}: BLANK LINE {path}:{l1}")
        for m in pat_al.finditer(txt):
            al, l1 = m.group(1), int(m.group(2))
            l2 = int(m.group(3)) if m.group(3) else l1
            checked += 1
            path = ALIASES[al]
            lines = get_lines(path)
            if lines is None:
                errors.append(f"{rel}: MISSING ALIAS {al} -> {path}")
            elif l1 < 1 or l2 > len(lines):
                errors.append(f"{rel}: OUT OF RANGE {al}:{l1}-{l2} (total {len(lines)})")

print(f"Written files: {len(written_files)} ({len(written_files)//2} bilingual sections)")
for sid, lang, rel, wc in written_files:
    print(f"  {sid:4s} {lang}: {wc:5d} words  ({rel})")
print(f"Citations checked: {checked}")
print(f"Errors: {len(errors)}")
for e in errors:
    print("  ERR:", e)
sys.exit(1 if errors else 0)
