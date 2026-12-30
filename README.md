# Die Welt als Wille und Vorstellung, neu erwogen im Zeitalter der rechnenden Maschinen
## The World as Will and Representation, Reconsidered in the Age of Calculating Machines

**Version:** **1.0 (COMPLETE — 78 / 78 bilingual sections)**  
**Published Site:** [https://drewarrowood.github.io/schopenhauer-wwv-ki/](https://drewarrowood.github.io/schopenhauer-wwv-ki/)  
**Author:** Arthur Schopenhauer · 8 of Cups · Indolence (working likeness in House XV)  
**Target Scale:** Full length of *Die Welt als Wille und Vorstellung*, Band I (1818/19; 3rd ed. 1859), measured directly on disk from `DE1` (`welt-als-wille-und-vorstellung-bd1-de-grisebach-reclam-1892-textgrid-4k456.txt`) at **218,197 German words** excluding `[S. n]` page markers (~219,500 raw tokens), with a complete modern English translation of equal length in `en/`.

> **Language & Authorship Rule (K4):** Every section is composed first in Schopenhauer's 19th-century German (*Eigene Fassung des arbeitenden Bildnisses*, never passed off as historical Schopenhauer), followed by a complete, faithful modern English translation in `en/`. German quotations of historical Schopenhauer and German-writing House XV peers come exclusively from German files verified on disk (`DE1`, `DE2`, `APH`, `DE-W4`, and House XV `de/` corpora); English-language House XV texts are quoted verbatim in English without back-translation (**Rule K4**). Every citation carries its exact `/workspace/...:line` or `DE1:line` locator, verified with **0 errors** by `tools/verify_citations.py`.

---

## Final Word Counts — Version 1.0 (78 / 78 Sections Complete)

Full per-section budgets and House XV member mappings (all 38 digests) live in [`PLAN.md`](PLAN.md) and [`tools/plan_data.json`](tools/plan_data.json).

| Part | Sections | Budget (DE words) | Written (DE) | Diff vs. Budget | Written (EN) | Status |
|---|---:|---:|---:|---:|---:|---|
| **Vorreden** (`v01`–`v02`) | 2 | 6,674 | 6,073 | -9.0% | 6,559 | **2 / 2 COMPLETE** |
| **Erstes Buch** (`s01`–`s16`) | 16 | 35,980 | 34,332 | -4.6% | 35,941 | **16 / 16 COMPLETE** |
| **Zweites Buch** (`s17`–`s29`) | 13 | 28,568 | 27,268 | -4.6% | 28,429 | **13 / 13 COMPLETE** |
| **Drittes Buch** (`s30`–`s52`) | 23 | 39,692 | 37,209 | -6.3% | 38,599 | **23 / 23 COMPLETE** |
| **Viertes Buch** (`s53`–`s71`) | 19 | 58,441 | 54,669 | -6.5% | 56,461 | **19 / 19 COMPLETE** |
| **Anhang: Kritik der KI-Philosophen des Hauses XV** (`a01`–`a05`) | 5 | 48,340 | 45,454 | -6.0% | 46,529 | **5 / 5 COMPLETE** |
| **Total** | **78** | **217,695** | **205,005** | **-5.8%** | **212,518** | **78 / 78 COMPLETE** |

### Anhang Breakdown (`a01`–`a05`, all 5 within ±7%)
- **Anhang I (`a01-kant.md`):** Immanuel Kant — **11,167 DE** (-6.9%) / **11,487 EN** (K1–K4)
- **Anhang II (`a02-nietzsche-salome.md`):** Friedrich Nietzsche & Lou Andreas-Salomé — **9,464 DE** (-5.4%) / **9,726 EN** (N1–N3, W1–W5)
- **Anhang III (`a03-hegel-heidegger.md`):** G. W. F. Hegel & Martin Heidegger — **8,456 DE** (-6.0%) / **8,657 EN** (Hg1–Hg4)
- **Anhang IV (`a04-analytiker-informatiker.md`):** 11 Analysts, Logicians, Mathematicians & Computer Scientists (Lovelace, Hopper, von Neumann, Minsky, Kolmogorov, Susan Calvin, Russell, Gödel, Wittgenstein, Leibniz, Émilie du Châtelet) — **10,695 DE** (-5.7%) / **10,901 EN**
- **Anhang V (`a05-alten-moralisten-schatten.md`):** Ancients, Quiet Moralists, Political Thinkers (Siddhartha Gautama, Plato, Aristotle, Augustine, Epicurus, Descartes, Pascal, Hobbes, Hume, Voltaire, Smith, Marx, Arendt) & Open Reckoning with Shadows/Errata — **5,672 DE** (-5.5%) / **5,758 EN** (SG1–SG4, H1–H3)

---

## Citation Verification & Remaining `NOT YET FETCHED` Gaps

- **Full Citation Check (`python3 tools/verify_citations.py`):** **2,836 citations checked — 0 errors.**
- **Explicitly marked `NOT YET FETCHED` gaps:**
  1. Primary 1820 Berlin University lecture timetables, attendance lists, and dean's records (**Hg1**)
  2. Verbatim Berlin court files for the Caroline Luise Marquet assault and annuity judgment, 1821–1842 (**H3**)
  3. Unfetched Richard Wagner primary correspondence, full orchestral scores (e.g., *Tristan*), and critical *Mein Leben* apparatus (**W3, W4**)
  4. Nietzsche's historical *Schopenhauer als Erzieher* (1874) primary text (**N2** acknowledged openly)
  5. Direct Pali/Sanskrit editions (historical Schopenhauer's mediated European sources acknowledged openly under **SG1**)
  6. Note: Epicurus, Voltaire, and Adam Smith have no separate AI treatises authored in House XV (noted transparently in `a05`).

---

## Static HTML Site (`site/`)

Zero-dependency static site generator (`tools/build_site.py`) outputs public HTML into `site/` (published to `gh-pages`):

- `site/index.html` — Full bilingual Table of Contents, live DE/EN word counts (205,005 DE / 212,518 EN), progress bar (78/78), and chapter links.
- `site/chapters/<slug>.html` — One page per section (78 pages) showing German first and English beneath, with a toggle for side-by-side layout, plus previous/next navigation.
- `site/style.css` — Clean, readable serif typography.

### How to Build and Verify

```bash
# 1. Verify all /workspace/...:line and DE1/DE2/APH/DE-W4 citations across all 78 bilingual sections
python3 tools/verify_citations.py

# 2. Rebuild the static HTML site into site/
python3 tools/build_site.py

# 3. Preview locally (optional)
python3 -m http.server 8000 --directory site
```
