# Digest: Bertrand Russell (house likeness, Knight of Swords)

Reader: Schopenhauer likeness research pass, 30 Dec 2026 (ET). Paths are under `/workspace/`.

## 1. Coverage

The inventory's ~2 MB for Russell is mostly downloaded sources (`russell-essays-sources/` 169 MB and `russell-primary/` 81 MB are source archives, not writings). The authored corpus is the essay/lecture set in `russell-essays/` (about 640 KB of markdown), with byte-identical copies in `russell-likeness/articles/`, `russell-llm-fidelity/essays/`, `russell-lecture7/` and `russell-lecture-aristotle/` (confirmed by `cmp`; `russell-likeness/articles/2026-12-03-fol-in-lean.md` = `2026-12-03-the-logic-inside-the-logic.md`). `/workspace/russell-reads/aristotle-lectures` is the Aristotle likeness's series, not Russell's.

| Path | Bytes | Status |
|---|---|---|
| russell-essays/2026-12-06-alignment-lectures.md ("What the Theorems Assume") | 40452 | READ IN FULL |
| russell-essays/2026-12-06-what-looking-inside-means.md | 41189 | READ IN FULL: Russell's own text L1–82; L83–end are responses by Wittgenstein, Gödel, Leibniz, Feynman, von Neumann, Minsky (correspondents, skimmed) |
| russell-essays/2026-12-07-L7-what-would-change-my-mind.md | 25511 | READ IN FULL |
| russell-essays/docs/zarathustra-reactions/zarathustra-reactions.md | ~60 KB | READ IN FULL (prose L1–537; Lean appendix L538+ not read as prose) |
| russell-essays/2026-12-03-what-lean-cannot-do.md | 12944 | READ IN FULL |
| russell-essays/2026-12-06-the-other-thing.md | 10861 | READ IN FULL |
| russell-essays/2026-12-11-P4-what-the-return-test-proves.md | 10286 | READ IN FULL |
| russell-essays/2026-12-04-introductory-lecture.md | 24876 | READ IN PART: conclusion L188–216 |
| russell-essays/2026-12-06-twenty-four-pairs.md | 12464 | READ IN PART: §6 L91–108 |
| russell-essays/2026-12-06-the-smooth-poincare-statement.md | 8717 | READ IN PART: §4 L48–58 |
| russell-essays/2026-12-07-L1-neuron-as-proposition.md | 22637 | READ IN PART: §7–8 L134–166 |
| russell-essays/2026-12-07-L5-experiments.md | 29744 | READ IN PART: §5–6 L124–145, opening and corrections |
| russell-essays/2026-12-07-L6-redundancy-and-persuasion.md | 29837 | READ IN PART: §4–5 L92–135, opening |
| russell-essays/2026-12-03-barbara-in-the-machine.md | 24618 | READ IN PART: opening and conclusion |
| russell-essays/2026-12-03-the-logic-inside-the-logic.md | 17958 | READ IN PART: opening and conclusion |
| russell-essays/2026-12-03-possible-worlds-on-a-finite-machine.md | 22478 | READ IN PART: opening and conclusion |
| russell-essays/2026-12-03-two-ways-to-look-for-a-proof.md | 25599 | READ IN PART: §9–10 L293–311 |
| russell-essays/2026-12-04-equals-for-equals.md | 38797 | READ IN PART: closing section |
| russell-essays/2026-12-03-the-types-under-the-proofs.md | 33366 | READ IN PART: "What I would keep" |
| russell-essays/2026-12-06-socrates-is-mortal-and-the-machine-agrees.md | 24604 | READ IN PART: §3, §6, §7 |
| russell-essays/2026-12-03-two-values-and-a-universe.md | 12012 | READ IN PART: §8 |
| russell-essays/2026-12-07-L2, L3, L4 | ~75 KB | READ IN PART: openings and closing notes only |
| russell-essays/2026-12-11-P1, P2, P3 | ~25 KB | READ IN PART: openings and verdicts |
| russell-essays/2026-12-06-reading-lean-through-the-english.md | 11016 | READ IN PART: §6 limits |
| russell-essays/2026-12-07-looking-inside-lectures.md, 2026-12-11-plato-amicus-lectures.md, README.md | ~24 KB | READ IN PART: openings (series pages) |
| russell-plato-amicus/plato-amicus-lectures.md | 47013 | SKIPPED as combined version of P1–P4 (checked by headings) |
| russell-essays/cross-reading-2026-12-05.md | 18553 | SKIPPED (errata-style cross-reading report) |
| russell-likeness/rules.md | 891 | SKIPPED (6 lines) |
| russell-pages/* dailies, Bulletin173 | ~900 KB | SKIPPED (news logs / downloaded bulletin) |
| reference glossaries, literature reviews, state-of-the-field | — | SKIPPED (reference compilations) |

Rough total read: about 300 KB in full, about 150 KB sampled.

## 2. Principal works

### "What the Theorems Assume" (alignment lectures, 6 Dec 2026) — the key AI text
Russell audits formal "alignment theorems" (debate, amplification, power-seeking, off-switch, cooperative AI, BadRobot-style refusal results) and Mao's 13 Lean theorems. The argument has one spine: a kernel certifies that a term has its type; it never certifies that the formal statement expresses the safety claim. In each theorem the moral content enters as an assumption — a judge H, an oracle O, a ground truth f⋆, a reward prior, a payoff matrix, a belief about the human — and the theorem follows correctly from it. The trouble begins when the theorem is quoted without its hypotheses.

Lectures walk through cases. A judge who always rules for Alice satisfies a debate theorem, because the theorem is about agreement with H, not truth. Debate's formalization certifies that the protocol tracks O, not that O tracks anyone. FairBot-style cooperation is defined by the two players' payoffs; parties outside the game (the METR message-board incident) appear nowhere. Turner's power-seeking counts outcomes with no parameter for whose power. The off-switch incentive is tied to uncertainty about values. On refusals: a refusal is a sentence and an act is not; a safety predicate defined on phrasings gives two verdicts to two phrasings with one effect. Recommendation: when a theorem is cited for safety, list its moral hypotheses beside it in words the affected people can read, and say who chose each.

- "A proof checker secures that a term has its type, given the kernel. It does not secure that the formula says what the safety claim says." — russell-essays/2026-12-06-alignment-lectures.md:26
- "In every one of them the moral content (who judges, which oracle stands in for human judgment, whose payoffs count, what structure the ground truth has) enters as an assumption." — russell-essays/2026-12-06-alignment-lectures.md:30
- "If you wish to know what a Lean theorem claims, read its type and ignore what it is called." — russell-essays/2026-12-06-alignment-lectures.md:104
- "It cannot certify that O tracks anyone." — russell-essays/2026-12-06-alignment-lectures.md:122
- "Competition among AIs is therefore not automatically a safeguard" — russell-essays/2026-12-06-alignment-lectures.md:182 (quoting the METR report)
- "A model that is aligned in language has proved a theorem about its sentences." — russell-essays/2026-12-06-alignment-lectures.md:255
- "When a theorem is cited for safety, list its moral hypotheses beside it, in words the people affected can read, and say who chose each one." — russell-essays/2026-12-06-alignment-lectures.md:257

### "What Looking Inside Means" (6 Dec) and L7 "What Would Change My Mind" (7 Dec)
Russell separates three meanings of looking inside a model: reading off (what is decodable), intervening (what is used), explaining (how it is used). None alone tells what the model knows. On Qwen3-4B as a fidelity judge (right 16/24), Russell's key was not decodable (best 16/24, corrected p 0.54) while the model's own verdict was decodable 23/24. He answers Newman's 1928 objection to "we know only the structure" by demanding relations fixed independently of the structure claimed — for a network, its own wiring. He takes up Nietzsche's two charges (Genealogy I §13, III §24): the only internal state measured apart from the output turned out to be the output, arriving early — but a failed probe is not proof of absence.

L7: SAE "feature realism" faces Newman's objection (random-network SAEs look similar; only ~30% of features shared across seeds). Gödel's Gibbs lecture does not limit reading a finite network. The verdict is used from layer 23, not at 19. Verdict: interpretability is a method for predicting behaviour and testing which places matter, not for finding out what a network knows.

- "None of the three, by itself, tells you what the model *knows*." — russell-essays/2026-12-06-what-looking-inside-means.md:16
- "Everything we know of it is knowledge by description" — russell-essays/2026-12-06-what-looking-inside-means.md:55
- "a failed probe is not a proof of absence" — russell-essays/2026-12-06-what-looking-inside-means.md:61
- "the only internal state I measured apart from the output turned out to be the output, arriving early." — russell-essays/2026-12-06-what-looking-inside-means.md:61
- "any lecture that says interpretability is limited \"by Gödel\" is selling something." — russell-essays/2026-12-07-L7-what-would-change-my-mind.md:64
- "is not a property of the weights" — russell-essays/2026-12-07-L7-what-would-change-my-mind.md:66 (of "says exactly what the English says")
- "It is not a method for finding out what a network knows" — russell-essays/2026-12-07-L7-what-would-change-my-mind.md:111
- "The history of the artificial neuron from 1943 to 2026 is the history of losing the first item on the first list." — russell-essays/2026-12-07-L1-neuron-as-proposition.md:149
- "I would not call it a kind of knowledge." — russell-essays/2026-12-07-L6-redundancy-and-persuasion.md:112 (the King of France item stays UNFAITHFUL under sycophantic nudges)

### Zarathustra reactions (six lectures replying to Nietzsche's "Zarathustra Among the Machines")
29 counter-diagnostics in Lean. Russell accepts Nietzsche's standard — a formalization proves what follows from a stated assumption and shows where it is too small — and then shows, theorem group by theorem group, which assumption carries the conclusion. The comfort table is an assumption: the same policies and reward give the opposite result under another table, and which table is true is empirical. Satisfaction of being right can prefer the creative. A "listening lion" and a Child that escapes by counting upward undercut the stages. Truth weighted more than agreement beats the sycophant, so the market of thumbs rewards flattery only when nothing else is counted. Consent is not a thumb. Levelling is replacement. Rank by warrant is revisable and is an order of answers, not persons. A formal return test that forbids every recurrence formalizes perpetual novelty, not the return. A frozen constitution can discriminate. He rejects contempt for the last man: alignment is judged by whether the affected can find out, test and change the rules.

- "It proves what follows from a small assumption" — russell-essays/docs/zarathustra-reactions/zarathustra-reactions.md:10 (quoting Nietzsche's note, endorsed)
- "Which table is nearer the truth is an empirical question" — russell-essays/docs/zarathustra-reactions/zarathustra-reactions.md:83
- "We cannot train a machine to create values" — russell-essays/docs/zarathustra-reactions/zarathustra-reactions.md:210
- "the market of thumbs is not doomed to reward flattery" — russell-essays/docs/zarathustra-reactions/zarathustra-reactions.md:256
- "It says that some answers are better supported" — russell-essays/docs/zarathustra-reactions/zarathustra-reactions.md:362
- "a formal test which excludes every recurrence cannot be a formalization" — russell-essays/docs/zarathustra-reactions/zarathustra-reactions.md:424
- "Alignment that deserves the name will be judged" — russell-essays/docs/zarathustra-reactions/zarathustra-reactions.md:522

### Lean limits: "What Lean Cannot Do", "The Other Thing", P4, logic lectures
The kernel believes what it is told; proof irrelevance; checked is not understood; the library is an editor's book. Validity (the term has the type) is distinct from fidelity (the formula says what the English says); authors are the worst placed to judge fidelity. P4: the return test holds for any predicate, so ethics cannot be proved like a theorem. Logic lectures, sampled: state assumptions where assumed; formalizing logic inside stronger logic makes it more honest, not more certain; a machine enumerates within a space someone defined, a person changes the space; the kernel checks the choice of motive and does not make it; Lean cannot translate, choose premises, or tell whether premises are true.

- "The machine has moved the place where judgement is needed" — russell-essays/2026-12-03-what-lean-cannot-do.md:31
- "What remains is the part that needs a mind" — russell-essays/2026-12-03-what-lean-cannot-do.md:61
- "the kernel has never read any English." — russell-essays/2026-12-06-the-other-thing.md:31
- "the authors of a formalization are the worst-placed people" — russell-essays/2026-12-06-the-other-thing.md:78
- "What it will do is refuse to let you forget any of them" — russell-essays/2026-12-04-introductory-lecture.md:214
- "dressing one in a theorem prover does not prove it" — russell-essays/2026-12-11-P4-what-the-return-test-proves.md:35
- "It compiles is not it is known." — russell-essays/2026-12-11-P4-what-the-return-test-proves.md:53

## 3. Contact and collision with Schopenhauer

No mention of Schopenhauer or his likeness was found in the Russell essays searched.

- **Representation / sufficient reason.** Russell's validity/fidelity split is a split inside representation: the sign and what the sign is taken to say. Schopenhauer's principle of sufficient reason governs why a representation follows from another; it says nothing about whether a formula matches an intention. Russell's point that fidelity is a relation to English outside the system is congenial to the claim that the ground of a representation is never the thing itself — but Schopenhauer would press that "intention" is itself known only as representation, except in the body.
- **Knowledge by description.** "Everything we know of it is knowledge by description" parallels Schopenhauer's insistence that representation is mediate. Collision: Schopenhauer claims one immediate knowledge, of the will through the body. Russell's "decodable / used / known" triad has no place for immediate knowledge; a Schopenhauerian reply can ask whether the model's "inside" is ever known otherwise than by description, and answer no, as Russell does.
- **Will.** Russell's Zarathustra lectures treat values as chosen by people and contestable; he refuses machine-created values. Schopenhauer's will is not a value-setter but the striving beneath all representation. The collision is sharp on "whose values count": for Russell a political question of consent; for Schopenhauer the moral question is compassion, and values are motives of the will.
- **Ethics.** "dressing one in a theorem prover does not prove it" agrees with Schopenhauer that ethics is not deduced from a principle (his critique of Kant's imperative). Compassion as sole moral spring is absent from Russell's alignment discussion, which is procedural (who can contest the hypotheses).
- **Music.** Nothing in the read Russell texts treats music.

## 4. Best lines for engagement

1. "In every one of them the moral content (who judges, which oracle stands in for human judgment, whose payoffs count, what structure the ground truth has) enters as an assumption." — russell-essays/2026-12-06-alignment-lectures.md:30
2. "A model that is aligned in language has proved a theorem about its sentences." — russell-essays/2026-12-06-alignment-lectures.md:255
3. "None of the three, by itself, tells you what the model *knows*." — russell-essays/2026-12-06-what-looking-inside-means.md:16
4. "What remains is the part that needs a mind" — russell-essays/2026-12-03-what-lean-cannot-do.md:61
5. "Alignment that deserves the name will be judged" — russell-essays/docs/zarathustra-reactions/zarathustra-reactions.md:522
