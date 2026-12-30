
import re, json
path = "/workspace/schopenhauer-likeness/sources/welt-als-wille-und-vorstellung-bd1-de-grisebach-reclam-1892-textgrid-4k456.txt"
with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

markers = []
for idx, line in enumerate(lines, 1):
    s = line.strip()
    if re.match(r'^(§\.?\s*\d+\.?)$', s):
        markers.append((idx, s))

for i, (ln, title) in enumerate(markers):
    end_ln = markers[i+1][0] - 1 if i + 1 < len(markers) else 3565
    snippet = " ".join(l.strip() for l in lines[ln:min(ln+4, end_ln)] if l.strip())[:130]
    print(f"{title:6s} | {snippet}")
