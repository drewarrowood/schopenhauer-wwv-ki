import os, json

DIRS = [
  "kant-likeness", "kant-pages-work",
  "hegel-lectures", "hegel-likeness", "hegel-prh-phenomenology", "hegel-table",
  "nietzsche-alignment-lectures", "nietzsche-zarathustra", "nietzsche-letzte-schriften", "nietzsche-plato-course", "nietzsche-lab",
  "beyond-alignment", "twilight-alignment", "genealogy-of-alignment",
  "leibniz-lectures", "leibniz-likeness", "leibniz-on-deletion",
  "russell-essays", "russell-lecture7", "russell-lecture-ix", "russell-lecture-aristotle", "russell-likeness", "russell-llm-fidelity", "russell-plato-amicus", "russell-reads", "russell-lab",
  "wittgenstein-lectures", "wittgenstein-writings", "wittgenstein-lab",
  "hume-likeness",
  "descartes-likeness", "elisabeth-descartes-survey", "elisabeth-likeness",
  "plato-likeness",
  "aristotle-lectures", "aristotle-likeness",
  "confucius-likeness",
  "siddhartha-likeness", "siddhartha-zarathustra-response",
  "epicurus-likeness",
  "hypatia", "hypatia-deck-room-repo",
  "arendt-likeness",
  "heidegger-aaronson-summary", "heidegger-aristotle-analysis", "heidegger-aristotle-lecture", "heidegger-formalization-essays", "heidegger-grounding", "heidegger-prh-technik",
  "voltaire",
  "erasmus-folly-city-of-god", "erasmus-likeness",
  "augustine-confessions-plato", "augustine-plato-response", "augustine-likeness", "augustine-schoch-gods", "augustine-goddaughter-comment",
  "marx-likeness",
  "smith-likeness",
  "salome", "salome-beyond-reply", "salome-twilight-reply", "salome-likeness",
  "hobbes-likeness",
  "pascal-likeness",
  "cicero-likeness", "cicero-plato-response",
  "emilie-essays", "emilie-lectures",
  "lovers-likeness",
  "wykstra-likeness",
  "von-neumann-lectures", "vonneumann-likeness", "von-neumann-readings",
  "lovelace-likeness",
  "hopper-likeness",
  "minsky-lectures", "minsky-looking-inside", "minsky-likeness",
  "godel-lectures", "godel-lectures-looking-inside", "godel-likeness", "godel-ontological", "godel-box-note",
  "kolmogorov-lab",
  "susan-calvin",
  "cleo-markham", "cleo-reading", "cleo-repo",
  "ai-manifesto-2026", "house-alignment", "looking-inside-lectures", "Pain-axis", "ea-philosophers",
  "dialogs"
]

SKIP_DIRS = {".git", "node_modules", "sources", "primary", "img", "images", "audio", "video", "shots", "build", "dist", ".lake", "__pycache__", "slides", "site", "public", "assets"}
EXTS = {".md", ".txt", ".markdown"}

results = {}
for d in DIRS:
    full = os.path.join("/workspace", d)
    if not os.path.isdir(full):
        continue
    files = []
    for root, dirs, fnames in os.walk(full):
        dirs[:] = [x for x in sorted(dirs) if x not in SKIP_DIRS and not x.startswith(".")]
        for f in sorted(fnames):
            ext = os.path.splitext(f)[1].lower()
            if ext not in EXTS:
                continue
            p = os.path.join(root, f)
            try:
                st = os.stat(p)
                if st.st_size > 2_000_000:
                    continue
                with open(p, "r", encoding="utf-8", errors="replace") as fh:
                    lines = sum(1 for _ in fh)
                files.append({"path": p, "bytes": st.st_size, "lines": lines})
            except Exception:
                pass
    if files:
        results[d] = files

with open("/workspace/schopenhauer-wwv-ki/tools/inventory_raw.json", "w") as out:
    json.dump(results, out, indent=2)

total_files = sum(len(v) for v in results.values())
total_bytes = sum(f["bytes"] for v in results.values() for f in v)
print(f"Scanned {len(results)} dirs, {total_files} text/md files, {total_bytes/1024:.1f} KB total")
for d, flist in sorted(results.items()):
    kb = sum(f["bytes"] for f in flist) / 1024
    print(f"  {d}: {len(flist)} files, {kb:.1f} KB")
