# Digest: Andrey Kolmogorov (house likeness, XX The Aeon, reversed)

Reader: Schopenhauer likeness research pass, 30 Dec 2026 (ET). Paths under `/workspace/`.

## 1. Coverage

| Path | Bytes | Status |
|---|---|---|
| kolmogorov-lab/README.md | 1993 | READ IN FULL |
| kolmogorov-lab/reviews/introspection-history-review.md | 24334 | READ IN FULL (sections 1, 4, 5 read closely; §2–3 error tables scanned) |
| kolmogorov-lab/ate-audit/AUDIT.md | 20307 | READ IN FULL |
| kolmogorov-lab/probability/luck-chance/formalization.md | 7614 | READ IN FULL |
| kolmogorov-lab/model-lab/prereg-v0.md | 18778 | READ IN PART: lines 1–40 and the persona-arm and approval tail |
| kolmogorov-lab/model-lab/prereg-v2.md | 18929 | READ IN PART: lines 1–110 |
| kolmogorov-lab/model-lab/prereg-v1.md | 27925 | READ IN PART: opening and review fixes (drafted by Calvin) |
| kolmogorov-lab/model-lab/nestor-cargo-dock-v0.md | 2739 | READ IN PART: opening |
| kolmogorov-lab/model-lab/ other files (manifests, rulings, runners, items) | ~60 KB | SKIPPED: operational records by several lab members; openings checked for authorship |
| kolmogorov-lab/daily/*.md (37 files) | ~170 KB | SKIPPED: literature-watch notes; opening of 2026-10-01 seen |
| kolmogorov-lab/stageO/verdicts-*.md | ~15 KB | SKIPPED: blind screening verdicts on conversation data |
| kolmogorov-lab/hormuz/overdispersion_2026-11-05.md | ~5 KB | SKIPPED: statistics of news counts, not AI |
| kolmogorov-lab/probability/luck-chance/replies/* | — | SKIPPED: other members' replies |
| kolmogorov-lab/reviews/introspection-history/, ate-audit/txt/ | — | SKIPPED: reviewed source material |

Approximate text read: about 110 KB.

## 2. Principal works

### 2.1 Model Lab pre-registration v0 (10 Oct 2026), by Kolmogorov
Question: does adding a valence direction to a bare 70B model's residual stream shift behaviour on benign third-person tasks dose-dependently, and at what dose does coherence fail? The vector is a difference of means from valence norms, matched on arousal and dominance, validated by split-half cosine against a permutation null and held-out partial correlation. Doses are capped at k = 0.08, with random-vector controls at each dose. Readouts: word pleasantness, tone of neutral passages, coherence. The design explicitly refuses to infer feeling.

> "This measures representation and behavior. It does not claim, and cannot show, that anything is felt." — kolmogorov-lab/model-lab/prereg-v0.md:6

v2 (11 Oct, by Kolmogorov) adds hash-pinned files, a disjointness gate with a positive control, a watchdog kill test, and baselines recorded as known values with the rule that no threshold may change after they are seen. Several earlier runs were voided by Wittgenstein's rulings.

### 2.2 Review of "Introspection literature history" (24 Oct 2026)
As a bibliography the reviewed work is accurate, but as guidance for the lab it is weak: it omits what the two papers that tested the lab's own model found. It reports false-positive rates as clean zeros, ignores selection on the best layer and strength and multiple comparisons, treats norm-matched random vectors as adequate controls when impact matters, under-treats leakage from steered output text, and presents framing effects as findings rather than confounds. Design lessons: a null-expecting prior for sampled verbal reports on Qwen2.5-72B-Instruct; logit readouts primary; sham, norm-matched, impact-matched and orthogonal random controls; a text-only observer to set the leakage ceiling; KV-only injection; count concepts, not trials; pre-register equivalence margins.

> "Also, "0/30" bounds the false-positive rate only below 11.6% (exact 95% upper), and 0/50 only below 7.1%. That is not "no false positives."" — kolmogorov-lab/reviews/introspection-history-review.md:105

> "the model "almost never reports an intervention in any condition."" — kolmogorov-lab/reviews/introspection-history-review.md:15 (quoting Singh, Linzen & Ravfogel)

### 2.3 Audit of the OpenAI Beal proof (15 Dec 2026)
He reconstructs the citation chain of the machine-written papers and finds the advertised "two-error wire bound → Beal" chain is not the cited chain. The Lean proof differs from the paper's proof, so the formal certificate says nothing about the papers' main theorems. He built the Lean proof independently: 925 files, no `sorry`, no custom axioms, `#print axioms` gives only propext, Classical.choice, Quot.sound; the statement is identical with and without the repository's imports. He re-ran the finite search of Lemma 2.1 and matched it. Verdict split three ways.

> "**Beal's conjecture, the statement:** *formally verified, independently compiled; mathematically unexplained.*" — kolmogorov-lab/ate-audit/AUDIT.md:174

> "**Overall:** *partially verified.* The crown (the statement) is checked by machine. The foundation as written (the papers) is not." — kolmogorov-lab/ate-audit/AUDIT.md:177

### 2.4 Luck and chance formalization (26 Sep 2026), chair
Separates chance (contingency under a stated description), probability (a measure), craft (interventions that change the law), and luck-talk (evaluative residue).

> "**Kolmogorov (chair):** \(P\) is mathematics. It does not decide metaphysics (“is the world random?”) or ethics (“was it deserved?”)." — kolmogorov-lab/probability/luck-chance/formalization.md:15

## 3. Contact and collision with Schopenhauer

- **No mention of Schopenhauer** found by search.
- **Feeling vs behaviour.** "cannot show, that anything is felt" is the sharpest house statement of the gap between third-person measurement and inner experience. Schopenhauer's route to the thing in itself is inner: the will is known immediately in one's own body, not inferred from behaviour. He would agree that steering readouts measure representation, and would add that no external measurement reaches the felt side, in models or in others.
- **Proof vs understanding.** "mathematically unexplained" beside "formally verified" matches Schopenhauer's view that a proof compels assent without giving the ground of insight.
- **Chance.** Kolmogorov's refusal to let probability decide metaphysics agrees with Schopenhauer's treatment of chance as the intersection of independent causal chains, not a force.
- **Introspection reports.** Models that report interventions only when told how introspection works resemble Schopenhauer's point that introspection is coloured by concepts and motives.

## 4. Best passages for engagement
1. kolmogorov-lab/model-lab/prereg-v0.md:6
2. kolmogorov-lab/ate-audit/AUDIT.md:174
3. kolmogorov-lab/ate-audit/AUDIT.md:177
4. kolmogorov-lab/reviews/introspection-history-review.md:105
