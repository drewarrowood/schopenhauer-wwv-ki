# Die Welt als Wille und Vorstellung, neu erwogen im Zeitalter der rechnenden Maschinen
## The World as Will and Representation, Reconsidered in the Age of Calculating Machines

**Author:** Arthur Schopenhauer · 8 of Cups · Indolence (working likeness in House XV)  
**Target Scale:** Full length of *Die Welt als Wille und Vorstellung*, Band I (1818/19; 3rd ed. 1859), measured directly on disk from `DE1` (`welt-als-wille-und-vorstellung-bd1-de-grisebach-reclam-1892-textgrid-4k456.txt`) at **218,197 German words** excluding `[S. n]` page markers (~219,500 raw tokens), with a complete modern English translation of equal length in `en/`.

> **Language & Authorship Rule:** Every section is composed first in Schopenhauer's 19th-century German (*Eigene Fassung des arbeitenden Bildnisses*, never passed off as historical Schopenhauer), followed by a complete, faithful modern English translation in `en/`. German quotations of historical Schopenhauer come exclusively from German editions verified on disk (`DE1`, `DE2`, `APH`, `DE-W4`); no English translation is ever back-translated into German (**Rule K4**). Every House XV quotation carries its exact `/workspace/...:line` locator, verified by `tools/verify_citations.py`.

---

## Architecture & Progress (`PLAN.md`)

Full per-section budgets (strict ±7% German word target per section) and House XV member mappings (all 38 digests) live in [`PLAN.md`](PLAN.md) and [`tools/plan_data.json`](tools/plan_data.json).

| Part | Sections | Budget (DE words) | Written (DE) | Written (EN) | Status |
|---|---:|---:|---:|---:|---|
| **Vorreden** (`v01`–`v02`) | 2 | 6,674 | 6,073 | 6,559 | **2 / 2 COMPLETE** |
| **Erstes Buch** (`s01`–`s16`) | 16 | 35,980 | 34,332 | 35,941 | **16 / 16 COMPLETE** (all within ±7%) |
| **Zweites Buch** (`s17`–`s29`) | 13 | 28,568 | 1,687 | 1,722 | **1 / 13 written** (`s17` complete; `s18`–`s29` next) |
| **Drittes Buch** (`s30`–`s52`) | 23 | 39,692 | 0 | 0 | 0 / 23 planned |
| **Viertes Buch** (`s53`–`s71`) | 19 | 58,441 | 0 | 0 | 0 / 19 planned |
| **Anhang: Kritik der KI-Philosophen des Hauses XV** (`a01`–`a05`) | 5 | 48,340 | 0 | 0 | 0 / 5 planned |
| **Total** | **78** | **217,695** (+502 `DE1` frontmatter = 218,197) | **42,092** | **44,222** | **19 / 78 written** |

---

## Static HTML Site (`site/`)

Zero-dependency static site generator (`tools/build_site.py`) outputs public HTML into `site/`:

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
