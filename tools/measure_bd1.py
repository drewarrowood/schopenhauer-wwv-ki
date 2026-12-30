
import re, json

path = "/workspace/schopenhauer-likeness/sources/welt-als-wille-und-vorstellung-bd1-de-grisebach-reclam-1892-textgrid-4k456.txt"
with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

text = "".join(lines)

# Strip [S. ...] page markers and [Fußnote: ...] only? No, keep footnotes as part of text, strip [S. 123] page markers for accurate word count
def count_words(s):
    s2 = re.sub(r'\[S\.\s*\d+\]', ' ', s)
    return len(re.findall(r'\S+', s2))

total_words = count_words(text)
print(f"TOTAL WORDS (excl [S. n]): {total_words}, TOTAL LINES: {len(lines)}")

# Find major headings and § headings
markers = []
for idx, line in enumerate(lines, 1):
    s = line.strip()
    if re.match(r'^(Vorrede zur (ersten|zweiten|dritten) Auflage\.?|Erstes Buch\.?|Zweites Buch\.?|Drittes Buch\.?|Viertes Buch\.?|Anhang\.?|Kritik der Kantischen Philosophie\.?|§\.?\s*\d+\.?)$', s):
        markers.append((idx, s))

print(f"Found {len(markers)} markers:")
for i, (ln, title) in enumerate(markers):
    end_ln = markers[i+1][0] - 1 if i + 1 < len(markers) else len(lines)
    chunk = "".join(lines[ln-1:end_ln])
    wc = count_words(chunk)
    print(f"L{ln:5d}-L{end_ln:5d} | {wc:6d} w | {title}")
