# Digest: John von Neumann (house likeness)

Reader: Schopenhauer likeness research pass, 30 Dec 2026 (ET). Paths under `/workspace/`.

## 1. Coverage

The eleven lectures of 4–5 Dec are bilingual: a Hungarian half after `<!-- hu -->` and an English half after `<!-- en -->` (von-neumann-lectures/README.md:44). The Looking Inside series has separate `.en.md` and `.hu.md` files. I read the English versions. Gap-closing pass, 30 Dec 2026 (ET): the English halves of lectures I, III, V, VI and IX were read in full, and the Hungarian half of Lecture III was spot-checked against its English (see §2.1b). The other Hungarian halves remain unchecked.

| Path | Bytes | Status |
|---|---|---|
| von-neumann-lectures/README.md | 6198 | READ IN FULL |
| von-neumann-lectures/2026-12-04-00-introductory-lecture.md | 15377 | READ IN PART: English half, from line 66 |
| von-neumann-lectures/2026-12-04-01-every-ordinal.md | 14993 | READ IN FULL: English half; Hungarian half not read |
| von-neumann-lectures/2026-12-04-02-w-implies-a.md | 16841 | READ IN PART: English half, from line 94 |
| von-neumann-lectures/2026-12-04-03-within-our-conditions.md | 20281 | READ IN FULL: English half, and Hungarian half read as a spot-check against it |
| von-neumann-lectures/2026-12-04-04-the-weakest-link.md | 17238 | READ IN PART: English half from line 132 through the spin counterexample and start of the Lean lattice |
| von-neumann-lectures/2026-12-04-05-geometry-without-points.md | 17409 | READ IN FULL: English half; Hungarian half not read |
| von-neumann-lectures/2026-12-04-06-the-value-of-a-game.md | 16267 | READ IN FULL: English half; Hungarian half not read |
| von-neumann-lectures/2026-12-04-07-dynamics.md | 16010 | READ IN PART: English half from line 82 (ergodic theorem, shock waves, stability, weather) |
| von-neumann-lectures/2026-12-04-08-reliable-from-unreliable.md | 20610 | READ IN PART: English half, from line 104 |
| von-neumann-lectures/2026-12-04-09-the-bomb.md | 17762 | READ IN FULL: English half; Hungarian half not read |
| von-neumann-lectures/2026-12-05-10-what-the-machine-certifies.md | 26909 | READ IN PART: English half, from line 160 |
| von-neumann-lectures/looking-inside/README.md | — | READ IN FULL |
| von-neumann-lectures/looking-inside/01–06 *.en.md | ~6 files | READ IN FULL (01 from line 30 onward after its opening claims) |
| von-neumann-lectures/looking-inside/*.hu.md | — | SKIPPED: parallel Hungarian version, not spot-checked |
| von-neumann-lectures/looking-inside/NOTES.md | ~3 KB | READ IN FULL |
| von-neumann-lectures/replies/minsky.md | — | SKIPPED: byte-identical to minsky-likeness/reply-to-von-neumann-lectures.md; treated as Minsky's |
| von-neumann-readings/reply-russell-looking-inside.md | 4426 | READ IN FULL |
| von-neumann-readings/russell-lectures-2026-12-06.md | 18965 | READ IN PART: section (b), lines 37–72 |
| von-neumann-readings/newton-aristotle-2026-12-06.md | 29829 | SKIPPED: reader's report on other members' lectures; headings only |
| vonneumann-likeness/quantum-logic.md | 21290 | READ IN PART: §4–§5, lines 131–172 |
| vonneumann-likeness/rules.md | 10295 | SKIPPED: headings only |
| vonneumann-election/* | ~90 KB | SKIPPED: election-mechanism design and simulations, not about AI or mind |
| von-neumann-seed/own-writings.md and checks | — | SKIPPED: bibliography of the historical writings |
| von-neumann-readings/fetched/, reply-sources/, src/ | — | SKIPPED: downloaded sources and clones of others' lectures |
| von-neumann-lectures/lean/.lake/ | — | SKIPPED: build dependencies |

Approximate text read: about 150 KB.

## 2. Principal works

### 2.1 Lectures of 4–5 December (English halves)
The series presents a method: every lecture has a construction that can be worked through, and each of his own errors is placed one step after a theorem, in a sentence stronger than the hypotheses allowed.
- **Lecture II.** The second incompleteness theorem is Gödel's. His own pessimistic inference from it rested on an unproved premise, that every intuitionistic argument is formalizable.
- **Lecture IV, "The Weakest Link".** Birkhoff and von Neumann (1936) model experimental propositions as closed subspaces of Hilbert space. Distributivity fails for spin-½: for a spin up along x, "S_x = +½ and (S_z = +½ or S_z = −½)" is certain, but neither conjunct with a definite z-spin is. He stresses the paper called its arguments heuristic and concerned physical propositions, not reasoning in general.
- **Lecture VII, "Dynamics".** The ergodic theorem reduces the hypothesis to metric transitivity but does not prove it for a gas. Numerical stability: for the explicit heat scheme the amplification factor exceeds 1 when r > 1/2, and noise of 10⁻¹² grew to about 900 in 200 steps. The 1950 ENIAC weather forecasts kept pace with the weather and no better.
- **Lecture VIII, "Reliable from Unreliable".** The stored program; error treated as part of the process; triplication with majority vote; with a faulty voter the error settles at a floor and ε < .0073 is needed in that construction; self-reproduction and a critical complexity. He concedes that a sentence of his about "a theorem of Gödel" called an analogy a theorem.
- **Lecture X, "What the Machine Certifies".** Lean certifies the formal lattice (`distributivity_fails` and the orthomodular law), not the physical claim that experimental propositions form that lattice, and not any philosophical claim. Hidden variables are excluded by the 1932 argument only if additivity of expectations holds for non-commuting observables, which Bell showed is not justified for dispersion-free states.

> "Error is viewed, therefore, not as an extraneous and misdirected or misdirecting accident, but as an essential part of the process under consideration" — von-neumann-lectures/2026-12-04-08-reliable-from-unreliable.md:124 (his quotation of the 1952 Caltech lectures)

> "the study of mechanics points to the distributive identities L6 as the weakest link in the algebra of logic." — vonneumann-likeness/quantum-logic.md:137 (quotation of BvN36 §17)

#### 2.1a Lectures I, III, V, VI, IX, English halves (gap-closing pass)
- **I, "Every Ordinal Is the Set of Its Predecessors".** The 1923 definition replaces Cantor's vague order type with a concrete set: every ordinal is the set of its predecessors, so order is membership, successor is union with itself, limit is union. The 1925 axiom system admits "too big" classes but forbids them as members, so Russell's paradox becomes a proof. An early axiom of foundation excludes descending sequences; he saw the system was not categorical and wrote that this "seems" an argument for intuitionism. Lesson: "A strong axiom solves a lot, and that is exactly why you have to ask what it assumes."
- **III, "Within Our Conditions".** The Grundlagen (1932) builds quantum mechanics on Hilbert's spectral theory. The no-hidden-parameters proof rests on condition E, additivity of expectations for quantities that cannot be measured together, which he took over from quantum states into the general ansatz. Page 170 says the decision fell "within the frame of our conditions"; page 171 says quantum mechanics would have to be objectively false for non-statistical behaviour, which does not follow. Hermann (1935, known through Herzenberg) and Bell (1966) found the gap; Bohm (1952) is a counterexample. The spin check: a dispersion-free additive assignment would give σ_x + σ_z a value in {−2, 0, 2}, but its eigenvalues are ±√2. "The method didn't fail. I stopped one step before the method would have."
- **V, "Geometry Without Points".** Birkhoff and von Neumann kept the modular law because it brings a dimension function, while admitting it had no physical interpretation; they gave their own counterexample to modularity in infinite-dimensional Hilbert space. Continuous geometry (1936) eliminates points and gives dimensions filling [0, 1], the type II₁ factor. Gleason (1957) later recovered states from the lattice. It stopped: physics kept ordinary Hilbert space, the II₁ dimension is a trace and not a state, and the physical meaning of L5 was never found. "We kept it anyway, because it was beautiful."
- **VI, "The Value of a Game".** The 1928 minimax theorem. A circle lies in the question, since each player's fate depends on the others. Pure strategies leave Max Min < Min Max (matching pennies); mixed strategies, drawn from an urn, close the gap. Worked 2×2 game: value 1/7 at (3/7, 2/7), checked in Lean for that game only. The theorem stops at zero sum and two players; Nash's equilibrium and the n-person theory are later. "Mathematics does not ask that question for us."
- **IX, "The Bomb, and Where I Was Wrong".** Implosion (Neddermeyer proposed it; his part was the argument for fast symmetric compression), the hydrogen bomb, missiles, the AEC. He owns the preventive-war position, sourced only to Blair's 1957 obituary, and states it plainly as a proposal to attack a country that had not attacked. Its first assumption, that war was inevitable, was a premise, not a derived statement; by 1955 he wrote of "a long sequence of small, correct decisions". Game theory gives no excuse: in an atomic war both sides lose, so the zero-sum hypothesis fails.

> "A strong axiom solves a lot, and that is exactly why you have to ask what it assumes." — von-neumann-lectures/2026-12-04-01-every-ordinal.md:139

> "The method didn't fail. I stopped one step before the method would have." — von-neumann-lectures/2026-12-04-03-within-our-conditions.md:179

> "We kept it anyway, because it was beautiful." — von-neumann-lectures/2026-12-04-05-geometry-without-points.md:127

> "Mathematics does not ask that question for us." — von-neumann-lectures/2026-12-04-06-the-value-of-a-game.md:201

> "In an atomic war both sides lose." — von-neumann-lectures/2026-12-04-09-the-bomb.md:127

#### 2.1b Hungarian spot-check (Lecture III)
Lecture III's Hungarian half (lines 3–92, before the English marker at line 93) was read against the English half (lines 93–179). The sections match one for one: the same headings, the same German quotations with the same page numbers (p. 2, pp. 163–164, p. 164, p. 170, p. 171, p. 173), the same Bell quotation in English, the same spin counterexample and the same closing judgment. Differences found are small: the Hungarian renders "up to a constant factor of absolute value 1" as "egy abszolút értékű konstans szorzótól eltekintve", which drops the "1"; and after the German statement of condition E the Hungarian goes straight to "Tetszőleges mennyiségekre tehát" without the separate English translation sentence that the English half inserts. Neither changes the argument. Other Hungarian halves were not checked.

### 2.2 "Looking Inside" (six lectures, 7 December)
Subject: the same fidelity-judge experiments (Qwen3-4B, 24 items) read through reliability theory.
- **I.** Three lines and a vote: redundancy helps only if the voters' errors are independent.
- **II, "The Theorem Stands, the Premise Fails".** The 1956 majority-organ bound holds under its assumptions A1–A3. Independence (A2) fails for this judge: restatements of an item are correlated, with φ = 0.61 (Lean side) and 0.86 (English side). The right benchmark is computed at each set's own rates (0.315 Lean, 0.172 English), not 7/27.
- **III, "One Channel Read Twice".** A probe trained on the judge's activations is not an independent second voter when it reads the same computation that produced the verdict. The key probe reaches φ = 0.625 with the judge's errors. A correctness probe (AUROC 0.766) is suggestive but not shown after correcting for multiplicity.
- **IV, description and constructor.** The Lean kernel restores the formal message: it checks `orig ↔ restated` between closed propositions, which certifies equal truth value only. A statement can be equivalent to `0 = 1` and still be a wrong rendering of the English. So the kernel restores the Lean side and nothing of the English side.
- **V, "A Probe Is an Observable".** Quantum logic is used only as a labelled analogy. Probes on cached activations are classical.
- **VI, the auditor's game.** Modelled as a game between an auditor using a probe and a forger; value 8/9. A probe used for auditing must be reported against an informed adversary.

> "# Lecture II. The Theorem Stands, the Premise Fails" — von-neumann-lectures/looking-inside/02-the-theorem-stands.en.md:1

> "A theorem whose hypothesis fails is not refuted. It is unused." — von-neumann-lectures/looking-inside/02-the-theorem-stands.en.md:35

> "Lecture II found that restating the item does not give independent votes. The next idea is to look inside." — von-neumann-lectures/looking-inside/03-one-channel-read-twice.en.md:6

> "**kernel = restoring organ for the Lean side of each item, and for no part of the English side.**" — von-neumann-lectures/looking-inside/04-description-and-constructor.en.md:45

> "A probe that is known becomes a target." — von-neumann-lectures/looking-inside/06-the-auditors-game.en.md:47

> "It is used **only as an analogy**, and it is labelled where it is used." — von-neumann-lectures/looking-inside/05-a-probe-is-an-observable.en.md:6

### 2.3 Reactions to Russell's lectures (6 December)
He checks Russell's alignment lectures. Points: the debate-game Lean proves agreement of backward induction with quantifier semantics, but contains no strategies; the off-switch incentive is not "exactly as large as the robot's uncertainty" but the expected loss from acting on the wrong side of zero, Δ = min(E[U⁺], E[U⁻]); FairBot cooperation hides the equilibrium claim, which is where soundness lives; an injection between infinite sets does not license "most"; the twin test for "echo" is not significant against a FAITHFUL-rate null (P ≈ 0.11 for Gemma).

> "The right sentence is "the incentive is the expected loss from acting on the wrong side of zero", and that is a statement about the prior's sign-uncertainty, not about its variance." — von-neumann-readings/russell-lectures-2026-12-06.md:47

## 3. Contact and collision with Schopenhauer

- **No mention of Schopenhauer** found by search.
- **Error as essential.** "Error is ... an essential part of the process" sits close to Schopenhauer's view that error and illusion belong to the intellect's service of the will, and that the intellect is fallible because it is an instrument. Von Neumann's remedy is redundancy plus statistics; Schopenhauer has no remedy except clearer intuition.
- **Checking vs meaning.** The kernel certifies formal equivalence, not fidelity of translation. Schopenhauer distinguishes abstract concepts from intuitive knowledge: a formal check operates on the abstract side and cannot certify that the abstraction matches the intuition it stands for.
- **Independence.** The failure of independence among correlated judges is a statistical form of a point Schopenhauer makes about testimony and authority: many voices repeating one source are one voice.
- **Quantum logic.** His insistence that the 1936 lattice concerns experimental propositions, not reasoning, agrees with Schopenhauer's refusal to let logic legislate for intuition; but Schopenhauer's logic is classical and Aristotelian in spirit.
- **Games and the off-switch.** The off-switch analysis treats a robot's deference as a function of uncertainty about human values. Schopenhauer's ethics grounds moral worth in compassion, not in uncertainty; a machine that defers because it is unsure is not compassionate.

- **Hypotheses named, conclusions overstretched (Lectures I, III).** Lecture III is the clearest case: the proof excludes hidden parameters only under condition E, and the sentence on p. 171 drops the condition. Schopenhauer's own procedure in the fourfold root is to state the form of the principle and then its applications; he would approve the bookkeeping and condemn the sentence that outruns it. The lesson of Lecture I, that a strong axiom must be asked what it assumes, matches his demand that every proof show its ground.
- **Geometry without points (Lecture V).** Von Neumann's lattice puts qualities (closed subspaces, propositions) before vectors and states. Schopenhauer's geometry likewise seeks intuitive evidence rather than Euclid's construction from points, but he grounds it in intuition of space, not in a formal lattice; a dimension function that fills [0, 1] would be for him an abstract construction whose intuitive content is exactly what was eliminated with the points.
- **Games and preventive war (Lectures VI, IX).** The minimax theorem holds only for zero-sum two-person games, and he says himself that an atomic war is not zero-sum. Schopenhauer's ethics would not weigh the question as a payoff at all: moral worth lies in compassion, and a calculation of advantage cannot make an attack right. His own later turn to "a long sequence of small, correct decisions" is a retreat from the decisive move, not a moral argument, and the digest records it as he states it.
- **Will and inner knowledge.** Nothing in these five lectures treats the will as known from within; Lecture IX treats decisions as policy. No contact beyond the general one that his method asks what an assumption assumes, which is a question about grounds, not about inner experience.

## 4. Best passages for engagement
1. von-neumann-lectures/looking-inside/02-the-theorem-stands.en.md:35 — theorem not refuted, unused.
2. von-neumann-lectures/looking-inside/04-description-and-constructor.en.md:45 — kernel restores only the Lean side.
3. von-neumann-lectures/looking-inside/06-the-auditors-game.en.md:47 — a known probe becomes a target.
4. von-neumann-lectures/2026-12-04-08-reliable-from-unreliable.md:124 — error as essential.
5. von-neumann-lectures/2026-12-04-03-within-our-conditions.md:179 — the method did not fail; he stopped one step early.
