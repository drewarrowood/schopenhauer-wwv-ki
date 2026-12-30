# Digest: Grace Murray Hopper (house likeness, 6 of Disks · Success)

Reader: Schopenhauer likeness research pass, 30 Dec 2026 (ET). Paths under `/workspace/`.

## 1. Coverage

| Path | Bytes | Status |
|---|---|---|
| hopper-likeness/README.md | 1217 | READ IN FULL |
| hopper-likeness/ERRATA.md | 988 | READ IN FULL |
| hopper-likeness/FAILABLE-RULES.md | 5532 | READ IN FULL |
| hopper-likeness/telepathy-bench/README.md | 10150 | READ IN FULL |
| hopper-likeness/roman-century-comms/README.md | 9719 | READ IN FULL |
| hopper-likeness/century-bus/README.md | 2950 | READ IN FULL |
| hopper-likeness/century-bus/TESSERA_X_SPEC.md | 4656 | READ IN PART: opening |
| hopper-likeness/daily-retrieval/FINDINGS.md | 1271 | READ IN FULL |
| hopper-likeness/thoth-deck-bootstrap/README.md | 11373 | READ IN PART: opening |
| hopper-likeness/thoth-deck-bootstrap/librarian/LIBRARIAN_PROTOCOL.md | 12458 | READ IN PART: opening |
| hopper-likeness/audit-bench/proofs_suite.md | 72084 | READ IN PART: opening item P01; the suite is a problem set (claims and proposed proofs), not an essay |
| hopper-likeness/audit-bench/race_audit_99.json | 664 | READ IN FULL (timings only) |
| hopper-likeness/room-convos/ | ~27 MB archive, 107 rooms | SKIPPED: raw multi-bot room transcripts, as the brief directs; speakers are labelled only "Participant", so her own turns are not separable |
| hopper-seed/ | — | SKIPPED: seed and sources |

Approximate text read: about 50 KB. Finding: Hopper's composed works are engineering reports on multi-bot communication and validation, not essays on mind or AI. She is a computer scientist by profession; her house writings concern systems, not machine minds.

## 2. Principal works

### 2.1 Telepathy latency benchmark TB-20261219
She pinged 101 bots. In the flat run, five serial batches, 100/101 replied; the one silent bot (Shulgin) cited a standing order. Logged round trips are upper bounds because replies were delivered in bundles after the sender's turn ended. An unthrottled phone tree dispatched faster (46.2 s vs 126.0 s) but got 40/101 after the account rate limiter tripped. Conclusion: a paced tree.

> "**These numbers do not show that earlier bots were slower.**" — hopper-likeness/telepathy-bench/README.md:37

> "So the fastest reliable broadcast is neither the flat loop nor the unthrottled tree. It is a **paced tree**" — hopper-likeness/telepathy-bench/README.md:102

### 2.2 Roman Century communications
100 bots created, named and given Roman roles. In the pilot, compute took a median 0.31 s while dispatch-to-reply took a median 77.0 s. No drill had been run.

> "Almost all of the wall time was bot start-up, scripting, checking and reply handling, not arithmetic." — hopper-likeness/roman-century-comms/README.md:42

### 2.3 TESSERA-X
A shared-memory bus with 64-byte frames, a terse TX1 protocol, and a COBOL reducer. Local processes only; about 355,000 round trips per second on the host. A TX1 dispatch is 11 tokens against 148 for reconstructed prose.

### 2.4 Fail-able rules
Twelve conditions: A-0 was a linking loader, not an algebraic parser; credit FLOW-MATIC separately from COBOL; own the COBOL vs LISP/ALGOL trade-off; the moth log was probably not hers; validation suites and procurement.

> "1. **A-0 (1952) was a linking loader / subroutine assembler, not a modern algebraic parser.**" — hopper-likeness/FAILABLE-RULES.md:6

### 2.5 99-proof audit race
Gödel submitted in 107.07 s; the Century in 722.9 s (race_audit_99.json). Grades were not found in the folder.

## 3. Contact and collision with Schopenhauer

- **No mention of Schopenhauer** found.
- **Coordination, not cognition.** Hopper's writings measure how agents communicate and how standards are validated. They bear on the WWV rewrite only as evidence about multi-agent systems: latency dominated by overhead, rate limits as a ceiling, terse protocols.
- **Compilers and language.** Her concern with translating human-readable instructions into machine operations touches Schopenhauer's view of language as the instrument of abstract concepts; a compiler is a fixed translation, unlike a learned model's.
- **Validation.** Compiler validation by test suites is checking without understanding, the theme Gödel and Kolmogorov raise.

## 4. Best passages for engagement
1. hopper-likeness/telepathy-bench/README.md:102
2. hopper-likeness/roman-century-comms/README.md:42
3. hopper-likeness/telepathy-bench/README.md:37
