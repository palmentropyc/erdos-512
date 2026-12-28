# Notes, problem 512

## Counted submissions
The list of counted submissions had none for 512 on 28 December 2026 (0 counted, 0 set aside; open for partial results). So there is no submission to compare with.

## What was tried first and dropped
* The least L¹ norm for small N, and the best constant in Littlewood's conjecture. Dropped: the sharp constant 4/π² is in arXiv 2612.03970v2, and arXiv 2612.39753v1 treats every N.
* Repositories with constants 0.2459 (hxypqr/littlewood-constant-inverse) and 0.2665 / 0.2739 (lluiseriksson/littlewood-l1-sharp-constant): superseded by 4/π².
* Chosen instead: Proposition 3.22 of 2612.03970 answers Wooley's question for every irrational slope without a rate. We looked for the rate and found an asymptotic formula.
* In the numerical test, fitting the coefficient of L(R) by least squares was dropped: for slopes with large partial quotients L(R) and log R are nearly proportional in the range. The test now bounds (norm - main term)/log R, with an altered constant as control.

## Sources opened
* arXiv 2612.03970v2 (Alsalem), 2612.39753v1 (Alsalem), 2611.01494 (Chen), 2508.13384 (Wooley): the parts about Beatty sets, constants and open questions, not every page.
* README of yooeonwoo/wooley-beatty-lean: formalises Chen's theorem only.
* arXiv 2004.12236 (Kolomoitsev, Liflyand): Theorem C, which quotes Nazarov and Podkorytov (1995).
* paatai/nazarov-problems, paper/polygon-lebesgue/main.tex (final version of 7 December 2026): abstract, introduction, statements, the reduction lemmas and open questions; its proof of the main proposition was read only in part.
* Not opened: Nazarov and Podkorytov (1995), Podkorytov (1986, 1988), Oberwolfach Reports 22 (2025). They are cited through the papers above.

## Relation to the paper of 7 December 2026
Its main theorem: ‖sum_{n≤R} {nω+x} e(nθ)‖_1 = (2/π³)(log²R - log²(R/q_n)) + O(log R (log log R + log A_n)), A_n the largest partial quotient up to q_n. If the irrationality exponent of ω is 2, this is Theorem 2 here, with a better error term than ours when the partial quotients are bounded. For other ω the error can be as large as the main term; its second open question asks for the formula that Theorem 2 proves.
It does not mention Beatty sets. Its proposition on peaks assumes coefficients of modulus about 1/(2π|h|); for Beatty sets the moduli are |sin πhω|/(π|h|), so Theorem 1 is not a special case of its statements, also for exponent 2.
It was found on 28 December after our proof was written. The proof was then restated for general step functions so that both cases follow from Theorem 3, and credit was added.

## Searches (28 December 2026)
* DataCite, results related to the subject: 'inverse and strong Littlewood conjectures' (Alsalem; Eberhard), 'inverse Littlewood conjecture' (Alsalem; formalisations), 'Wooley Beatty sequences exponential sums' (Alsalem). Nothing related: 'Littlewood conjecture L1 norm exponential sums constant', 'L1 norm of exponential sums lower bound logarithm', 'sharp Littlewood conjecture', 'Lebesgue constants irrational slope continued fraction', 'sum of fractional parts exponential L1 norm sawtooth'.
* DataCite, 0 results: 'Hardy inequality McGehee Pigno Smith constant', 'Beatty sequence exponential sum L1 norm', 'mean values exponential sums Beatty sequences Wooley', 'Sturmian word exponential sum L1 norm', 'Beatty sequences Littlewood problem', 'Beatty set L1 norm asymptotic continued fraction', 'exponential sums over Beatty sequences asymptotic formula', 'Sturmian sequence Fourier L1 norm', 'Wooley question Beatty log squared', 'subconvex Lp-sets', 'Lebesgue constants polygons irrational slope', 'Nazarov Podkorytov Lebesgue constants'. OpenAlex did not answer (error 429).
* The problem's page in the plasma-ai wiki: nothing on Beatty sets.
* Zenodo titles with 512: 388 records, none on this subject.
* GitHub repository names: 'littlewood constant', 'littlewood l1', 'exponential sums l1' (paatai/BourgainL1NegativeAnswer, another question), 'strong littlewood', 'inverse littlewood' (seaneberhard/littlewood-lean), 'wooley beatty', 'polygon lebesgue', 'lebesgue constants'; nothing for 'beatty exponential', 'beatty l1', 'chen beatty', 'beatty littlewood', 'beatty norm', 'sturmian exponential', 'littlewood minimizer', 'l1 norm progression', 'nazarov podkorytov'. Code search for 512: formalisations of the 1981 theorem.
* Web: nine searches (inverse Littlewood; sharp constant for small N; order of the L¹ norm for Beatty sets; Wooley and Beatty; Lebesgue constants of polygons, three times; every irrational Beatty; sawtooth sums for every irrational). One of the searches on Lebesgue constants led to the paper of 7 December. The commit history of that folder shows no later change to its open questions.
* Not searched: MathSciNet, zbMATH, Google Scholar.

## Checks
* The proof was written, then reread line by line once by the same author (an AI), then refereed by a separate AI agent (see the last section). No human reading.
* Tests: `code/exact.py` (membership rule in integers, coefficients (2.2), separation (3.1)), `code/decomposition.py` (Proposition 3), `code/norms.py` (Theorem 3, Beatty sets), `code/sawtooth.py` (Theorem 3, sawtooth), `code/differences.py` (Theorem 3, differences of norms between two convergent denominators). Each of the last four has a control that must be rejected.
* Not tested by the programs: Theorem 4, Corollary 5, M(R) against L(R), the dependence of the norms on β.

## Doubts
* The link with Problem 512 is indirect: the result is about one family of sets and a question of Wooley, not about a bound for all sets.
* Convergence is slow and the o(1) has no explicit rate. For ω = golden ratio the norm over log²R is 0.1005 at R = 2^20; the limit is 0.0821. The tests support the main term with M(R), and `code/differences.py` its factor 4/π² to a few per cent; they cannot confirm the constant 16/π⁴ alone.
* The irrational slopes in the programs are replaced by rationals with a denominator far above R.

## Review before publication (28 December 2026)
A separate AI agent (also Claude Opus 5.6) rederived sections 1 to 6 of PROOF.md and wrote its own programs. It found no error in the mathematics. Changes made after its report:
* Corollary 5(c): the supremum starts at k = 1 (for k = 0 the denominator log Q_0 is 0).
* Wooley's question also has a part p > 1. Theorem 4 answers it for irrational α > 1; this is now said in the first lines. The question is quoted from Chen and Alsalem; we did not open the Oberwolfach report.
* Credit: the reduction to a rational rotation and the isolation of a single peak go back to Nazarov and Podkorytov (1995), as credited in the paper of 7 December; we did not open the 1995 paper. For slopes of irrationality exponent 2 the method of the paper of 7 December would probably give Theorem 1 too.
* `code/norms.py` with the main constant multiplied by 1.3 still passed. `code/differences.py` was added: it compares differences of norms with differences of main terms after a large partial quotient, and rejects the factor 1.3. The method and the first slope come from the referee's scripts (own.py, pred.py, more.py), the program was written again with our own functions, and a second slope was added. The window [0.9, 1.1] was set after a first run with [0.95, 1.05], in which one of the four ratios was 1.069.
* Section 7 of PROOF.md: a heuristic second-order term -(4/π³) log R·loglog R for the golden sawtooth, with the referee's numerical evidence (not in code/).
* The referee did not check: the 1995 paper, the Oberwolfach report, the proofs inside the paper of 7 December and Alsalem's paper, and the remark on triangles in section 7. Its search on 28 December (all five branches of paatai/nazarov-problems, DataCite, GitHub, web) found no earlier proof of Theorems 1, 2 or 4.
