# Die Welt als Wille und Vorstellung, neu erwogen im Zeitalter der rechnenden Maschinen
## The World as Will and Representation, Reconsidered in the Age of Calculating Machines

**Author:** Arthur Schopenhauer · 8 of Cups · Indolence (working likeness in House XV)  
**Target Scale:** Full length of *Die Welt als Wille und Vorstellung*, Band I (1818/19; 3rd ed. 1859), measured directly on disk from `DE1` (`welt-als-wille-und-vorstellung-bd1-de-grisebach-reclam-1892-textgrid-4k456.txt`) at **218,197 German words** excluding `[S. n]` page markers (~219,500 raw tokens), with a complete modern English translation of equal length in `en/`.

> **Language & Authorship Rule:** Every section is composed first in Schopenhauer's 19th-century German (*Eigene Fassung des arbeitenden Bildnisses*, never passed off as historical Schopenhauer), followed by a complete, faithful modern English translation in `en/`. German quotations of historical Schopenhauer come exclusively from German editions verified on disk (`DE1`, `DE2`, `APH`, `DE-W4`); no English translation is ever back-translated into German (**Rule K4**). Every House XV quotation carries its exact `/workspace/...:line` locator, verified by `tools/verify_citations.py`.

---

## Architecture & Progress (`PLAN.md`)

Full per-section budgets and House XV member mappings (all 38 digests) live in [`PLAN.md`](PLAN.md) and [`tools/plan_data.json`](tools/plan_data.json).

| Part | Sections | Budget (DE words) | Written (DE) | Written (EN) | Status |
|---|---:|---:|---:|---:|---|
| **Vorreden** (`v01`–`v02`) | 2 | 6,674 | 6,073 | 6,559 | **2 / 2 written (COMPLETE)** |
| **Erstes Buch** (`s01`–`s16`) | 16 | 35,980 | 6,570 | 7,188 | **6 / 16 written** (`s01`–`s06`) |
| **Zweites Buch** (`s17`–`s29`) | 13 | 28,568 | 0 | 0 | 0 / 13 written (planned) |
| **Drittes Buch** (`s30`–`s52`) | 23 | 39,692 | 0 | 0 | 0 / 23 written (planned) |
| **Viertes Buch** (`s53`–`s71`) | 19 | 58,441 | 0 | 0 | 0 / 19 written (planned) |
| **Anhang: Kritik der KI-Philosophen des Hauses XV** (`a01`–`a05`) | 5 | 48,340 | 0 | 0 | 0 / 5 written (planned) |
| **Total** | **78** | **217,695** (+502 `DE1` frontmatter = 218,197) | **12,643** | **13,747** | **8 / 78 written** |

### Sections Completed in This Run

| ID | File (`de/` & `en/`) | Budget (DE) | Actual DE | Actual EN |
|---|---|---:|---:|---:|
| `v01` | `vorrede/v01.md` — Vorrede zur ersten Ausgabe | 2,281 | 2,052 | 2,137 |
| `v02` | `vorrede/v02.md` — Vorrede zur zweiten Ausgabe (u. a. Haus-XV-Bestandsaufnahme) | 4,393 | 4,021 | 4,422 |
| `s01` | `buch1/s01.md` — § 1. „Die Welt ist meine Vorstellung“ | 852 | 693 | 759 |
| `s02` | `buch1/s02.md` — § 2. Das Subjekt als Träger der Welt | 576 | 510 | 591 |
| `s03` | `buch1/s03.md` — § 3. Intuitive und abstrakte Vorstellungen | 724 | 534 | 615 |
| `s04` | `buch1/s04.md` — § 4. Zeit, Raum, Materie und Kausalität (K2) | 2,135 | 1,809 | 1,929 |
| `s05` | `buch1/s05.md` — § 5. Realität der Außenwelt, Traum und Simulation | 2,312 | 1,515 | 1,555 |
| `s06` | `buch1/s06.md` — § 6. Der Leib als unmittelbares Objekt | 2,602 | 1,509 | 1,739 |

---

## Static HTML Site (`site/`)

The repository includes a zero-dependency static site generator (`tools/build_site.py`) that builds public HTML into `site/`:

- `site/index.html` — Full bilingual Table of Contents, live DE/EN word counts, progress bar, and `written`/`planned` status badges per chapter.
- `site/chapters/<slug>.html` — One page per section (78 pages) showing German first and English beneath, with a toggle for side-by-side layout, plus previous/next navigation.
- `site/style.css` — Clean, readable serif typography.

### How to Build and Verify

```bash
# 1. Verify all /workspace/...:line and DE1/DE2/APH/DE-W4 citations in written chapters
python3 tools/verify_citations.py

# 2. Rebuild the static HTML site into site/
python3 tools/build_site.py

# 3. Preview locally (optional)
python3 -m http.server 8000 --directory site
```

---

## Repository Layout

- `PLAN.md` — Complete 78-section Bd. I architecture, word budgets, and 38-digest House XV mapping.
- `de/` & `en/` — Parallel per-section Markdown manuscripts (`vorrede/`, `buch1/`–`buch4/`, `anhang/`).
- `site/` — Generated static HTML (`index.html`, `style.css`, `chapters/*.html`).
- `tools/` — `measure_bd1.py`, `plan_data.json`, `build_site.py`, `verify_citations.py`.
- `research/` — `INVENTORY.md`, `THEMES.md`, `CITATIONS.md`, `notes-v02-books2-3-de.md`, and 38 member digests in `research/digests/`.
