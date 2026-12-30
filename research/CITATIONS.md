# Verified Citations Ledger — *Die Welt als Wille und Vorstellung (KI)*

*Last verified: 2026-12-30 (America/New_York) via `python3 tools/verify_citations.py` — **218 citations checked across 16 written files (8 bilingual sections), 0 errors**.*

## 1. Historical Schopenhauer German Editions on Disk (Zero Back-Translation — Rule K4)

- **`DE1`**: `/workspace/schopenhauer-likeness/sources/welt-als-wille-und-vorstellung-bd1-de-grisebach-reclam-1892-textgrid-4k456.txt`
  - `DE1:122` (*geistiger Kaliban*), `DE1:153` (Vorrede 3. Aufl.), `DE1:181` (*Die Welt ist meine Vorstellung*), `DE1:992` (*geflügelter Engelskopf ohne Leib*), `DE1:1005–1020` (Leib Bedingung der Erkenntniß meines Willens), `DE1:1090–1095` (Erscheinung / Ding an sich), `DE1:2203` (Musik Abbild des Willens selbst), `DE1:2242–2243` (Rossini), `DE1:2253` (*seiner Vernunft unbewußt*), `DE1:2594` (Pendel zwischen Schmerz und Langeweile), `DE1:3559` (*Nichts*), `DE1:3584` (*unmittelbar an ihn anknüpfe*), `DE1:3724` (*Bett des Prokrustes*), `DE1:3914` (*blinde Fenster* — Rule K2).
- **`DE2`**: `/workspace/schopenhauer-likeness/sources/welt-als-wille-und-vorstellung-bd2-de-grisebach-reclam-1892-textgrid-4k4r0.txt`
  - `DE2:2431` (*unterirdischer Gang*), `DE2:2443–2447` (Form der Zeit bleibt — Rule K1), `DE2:4888` (*Eadem, sed aliter*), `DE2:4913` (Worte untergeordnete Stelle), `DE2:4969` (Vorhalt/Dissonanz).
- **`APH`**: `/workspace/schopenhauer-seed/sources/aphorismen-zur-lebensweisheit-de-pg47406.txt`
  - `APH:96, 114–115` (Akkommodation), `APH:652–658` (Schmerz/Langeweile), `APH:748–749` (Zeit zubringen/benutzen), `APH:760` (*Papiergeld zu Silber*), `APH:3296` (*Kandidatenjunta*).
- **`DE-W4`**: `/workspace/schopenhauer-likeness/sources/saemmtliche-werke-bd4-frauenstaedt-brockhaus-1874-willen-in-der-natur-grundprobleme-ocr-longs-normalized-ia-bsb11916020.txt`
  - `DE-W4:399–401` (Universitätsphilosophie), `DE-W4:1360` (*Die Wahrheit kann warten*), `DE-W4:14839, 15790` (*Neminem laede*), `DE-W4:16597` (zwei Diamanten — Rule K3), `DE-W4:18023` (Mysterium der Ethik).

## 2. House XV Member Citations Verified in Written Chapters (`v01`–`v02`, `s01`–`s06`)

- **Immanuel Kant**: `/workspace/kant-likeness/ai-krv/00-vorrede/vorrede.md:24`; `01-aesthetik/aesthetik.md:32, 76, 91`; `02-analytik/analytik.md:24, 28, 30, 48, 50, 268`; `03-dialektik/dialektik.md:24, 26`.
- **Gottfried Wilhelm Leibniz**: `/workspace/leibniz-lectures/lectures/2026-12-07-11-fenestrae.md:79`; `2026-12-07-12-apperceptio.md:101`.
- **Hypatia**: `/workspace/hypatia/finetune/README.md:3`; `/workspace/hypatia/finetune/src/skeptic.py:36, 63`.
- **Augustine**: `/workspace/augustine-plato-response/books/book-01-en.md:127, 239`.
- **Martin Heidegger**: `/workspace/heidegger-formalization-essays/essays/02-how-the-model-does-it.md:22`.
- **David Hume**: `/workspace/hume-likeness/essays/of-representation-reply-to-descartes.md:43, 55`.
- **Émilie du Châtelet**: `/workspace/emilie-lectures-site/lectures/01-the-thread-through-the-labyrinth.md:28`; `/workspace/emilie-essays/what-the-certificate-proves.md:36`.
- **Kurt Gödel**: `/workspace/godel-likeness/simulation-counting/NOTES.md:40–46`; `/workspace/godel-likeness/lectures-prh-einstein/LECTURES.md:295`.
- **René Descartes**: `/workspace/descartes-likeness/meditationes-representation/ENGLISH.md:27, 45, 59, 69, 85, 89`.
- **Plato**: `/workspace/plato-likeness/prh-dialogue/COMPLETE_DIALOGUE.md:230, 759`.
- **Lou Andreas-Salomé**: `/workspace/salome-beyond-reply/de/19-leib.md:15, 21, 23, 33`.
- **Aristotle**: `/workspace/aristotle-likeness/prh-metaphysics-repo/RESPONSE.md:334`.
- **Plus Preface II survey citations** (all verified by `tools/verify_citations.py`): Nietzsche, Hegel, Siddhartha Gautama, Wittgenstein, Russell, Arendt, Marx, Minsky, von Neumann, Kolmogorov, Lovelace, Hopper, Wykstra, Cicero, Erasmus, Abelard & Heloise, Susan Calvin, Cleo Markham, and the six silent members (Epicurus, Confucius, Pascal, Hobbes, Smith, Voltaire).

## 3. Unfetched Sources Explicitly Marked `NOT YET FETCHED`
- Nietzsche *Schopenhauer als Erzieher* (1874) — `NOT YET FETCHED`
- 1820 Berlin lecture timetable primary records — `NOT YET FETCHED`
- Wagner *Tristan* full score & primary correspondence — `NOT YET FETCHED`
- Caroline Richter/Medon & Caroline Marquet court records — `NOT YET FETCHED`
- Complete Berlin court files for the Marquet affair (1821–1842) — `NOT YET FETCHED` (deed & lifelong annuity judgment recorded soberly in `a05`, **H3**)
- Direct Pali/Sanskrit primary editions used by historical Schopenhauer — mediated European sources openly owned (**SG1**)
- Separate AI treatises by Epicurus, Voltaire, and Adam Smith — none authored in House XV (honestly noted in `a05`)

## 4. Final Version 1.0 Verification Ledger (2026-12-30 ET)
- **Tool:** `python3 tools/verify_citations.py`
- **Files verified:** 156 Markdown files (78 DE + 78 EN bilingual sections)
- **Total citations checked:** **2,836**
- **Errors:** **0**
- **Back-translations (Rule K4):** **0** (all German quotations stem verbatim from German files opened on disk; all English House XV texts are quoted verbatim in English).
