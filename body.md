**Statement.** Problem 512 (Littlewood's conjecture) asks whether ‖Σ_{n∈A} e(nθ)‖₁ ≥ c log|A| for every finite A ⊂ ℤ. It was proved in 1981 (Konyagin; McGehee, Pigno and Smith). This submission does not concern the bound for all sets. It concerns one family, the Beatty sets B = {⌊αm+β⌋}, for which T. D. Wooley asked whether the norm is O(log R), and whether the p-th power of the L^p norm is O(R^{p−1}) for p > 1. We give the asymptotic size of the L¹ norm for every irrational α > 1, and answer the part p > 1 yes for irrational α > 1.

**Known.** Let f_R(θ) = Σ_{n≤R, n∈B} e(nθ).

* Wooley (arXiv 2508.13384, Theorem 2.3): if 1/α has finite Diophantine type, ‖f_R‖₁ ≪ log²(2R), and ‖f_R‖_p^p ≪ R^{p−1} for p > 1. He asked (Oberwolfach Reports 22 (2025), p. 2760, as quoted by Chen and Alsalem) whether ‖f_R‖₁ ≪ log R and, for p > 1, ‖f_R‖_p^p ≪ R^{p−1} for all real α, β.
* D. Chen (arXiv 2611.01494): no; for one constructed pair α, β, ‖f_R‖₁ ≫ log²R for infinitely many R.
* A. E. Alsalem (arXiv 2612.03970, which proves the sharp constant 4/π² in Littlewood's conjecture), Proposition 3.22: ‖f_R‖₁/log R → ∞ for every irrational α > 1 and every β, without a rate.
* For the related sums Σ_{n≤R} {nω} e(nθ), which come from Lebesgue constants of polygons (Nazarov and Podkorytov, 1995), the paper `polygon-lebesgue` in the repository paatai/nazarov-problems (7 December 2026) proves an asymptotic formula when the partial quotients of ω are not too large, and asks, with a heuristic reason, whether the formula with the extra term −(2/π³)Σ log²(Q_{k+1}/Q_k) holds for every irrational ω.

**Result.** For irrational ω let 1 = Q_0 < Q_1 < … be the denominators of its convergents, q(r) the largest Q_k ≤ r, and L_ω(R) = ∫_1^R log q(r) dr/r.

*Theorem 1.* For every irrational α > 1, as R → ∞, uniformly in β for m ∈ ℤ (and for each β if m ≥ 1),

‖f_R‖₁ = (16/π⁴ + o(1)) L_{1/α}(R).

*Theorem 2.* For every irrational ω, ‖Σ_{n≤R} {nω+x} e(nθ)‖₁ = (4/π³ + o(1)) L_ω(R), uniformly in x. This answers yes to the question in the fourth item above.

Consequences of Theorem 1, for irrational α > 1:

* 4/π⁴ ≤ limsup ‖f_R‖₁/log²R ≤ 8/π⁴, and both values occur. So the order log²R is reached for infinitely many R for every α.
* ‖f_R‖₁ ~ (8/π⁴) log²R if and only if log Q_{k+1}/log Q_k → 1; this holds for almost every α and every algebraic irrational α.
* ‖f_R‖₁ ≥ c log²R for all large R if and only if 1/α has finite Diophantine type.
* For any g(R) → ∞ some α has ‖f_R‖₁ ≤ g(R) log R for infinitely many R, so for no g → ∞ is ‖f_R‖₁ ≥ g(R) log R for every irrational α > 1 and all large R.

*Theorem 4.* ‖f_R‖_p^p ≤ C_p R^{p−1} for p > 1, every irrational α > 1 and every β, with C_p depending only on p. This answers yes, for irrational α > 1, to the part p > 1 of Wooley's question; it is elementary for p ≥ 2.

**Method.** The indicator of B is that of an arc of length ω = 1/α along the rotation by ω. We cut [1,R] by the distance to its ends at the scales Q_k; at distance between Q_k and Q_{k+1} the rotation is replaced by a rational one with denominator Q_k. This gives f_R = Σ_h b_h K_h(θ−hω) with an error of L¹ norm O(log R), where |b_h| = |sin πhω|/(π|h|) and K_h is a Dirichlet kernel smoothed at the first scale Q_k ≥ 4|h|. For the lower bound we show that these kernels contribute almost independently.

**How to check.** The proof is in `PROOF.md`, by hand. The programs are tests, not part of it: `sh run_all.sh` (about 25 seconds, Python 3 with numpy) compares f_R with the sum of kernels for eight slopes (R ≤ 2^14) and the norms with the main terms (R up to 2^20 for Beatty sets, about 2^19 for the sawtooth); the slopes are rationals with denominators far above R. For two slopes with a large partial quotient it compares differences of norms with differences of main terms: the ratios are between 0.99 and 1.07. Four altered formulas are rejected (wrong phases, constant doubled, earlier gaps left out, constant times 1.3). The tests do not determine the constant 16/π⁴, and do not cover Theorem 4 or the consequences. Convergence is slow: at R = 2^20 the ratio of the norm to (16/π⁴)L is between 0.9 and 1.8 for the eight slopes, because lower-order terms are still large.

**What is not ours.** The question of Wooley, its negative answer, and everything under "Known". The reduction to a rational rotation is due to Nazarov and Podkorytov, and isolating a single peak goes back to them (both as credited in the paper of 7 December); that paper also uses the near independence of the peaks, and for slopes of irrationality exponent 2 its method would probably give Theorem 1 too. Our proof was written before we read it.

**Status.** The printed question is settled; this is a result on a related question, not progress on the bound for all sets. Proof, code and text were written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo; no human mathematician has checked them, and there is no formal proof.
