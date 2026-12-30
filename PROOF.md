# The L¹ norm of exponential sums over Beatty sequences, for every irrational slope

Erdős problem 512 (Littlewood's conjecture) was solved in 1981. This note is about a related question of T. D. Wooley on Beatty sets: is the L¹ norm of the exponential sum
O(log R), and for p > 1 is the p-th power of the L^p norm O(R^{p-1})? D. Chen and A. E. Alsalem answered the first part (no). Here: the asymptotic size of the L¹ norm for every irrational slope
α > 1 (Theorem 1), and a positive answer to the part p > 1 for irrational α > 1 (Theorem 4).

## 0. Statement

Notation: e(x) = exp(2πix); ‖x‖ for a real number x is the distance to the nearest integer; ‖f‖_p = (∫_0^1 |f|^p dθ)^{1/p} for functions of θ; ψ(x) = x - ⌊x⌋ - 1/2; log is natural. C is an absolute constant that may change from line to line.

Let ω be irrational and 1 = Q_0 < Q_1 < Q_2 < ... the distinct denominators of the convergents of its continued fraction. For r ≥ 1 let q(r) be the largest Q_k ≤ r, and for R ≥ 1

    L(R) = L_ω(R) = ∫_1^R log q(r) dr/r.

For irrational α > 1 and real β let B = {⌊αm+β⌋ : m ∈ ℤ}, and f_R(θ) = sum_{1≤n≤R, n∈B} e(nθ) for integers R ≥ 1. Here ω = 1/α.

**Theorem 1 (Beatty sets).** For every irrational α > 1, ‖f_R‖_1 = (16/π⁴ + o(1)) L_{1/α}(R) as R → ∞, uniformly in β.

**Theorem 2 (sawtooth).** For every irrational ω, as R → ∞, uniformly in the real number x_0,

    ‖ sum_{n=1}^R ψ(nω+x_0) e(nθ) ‖_1 = (4/π³ + o(1)) L_ω(R).

With Q_N ≤ R < Q_{N+1},  2L(R) = log²R - log²(R/Q_N) - sum_{k<N} log²(Q_{k+1}/Q_k),  because ∫_a^b log(r/a) dr/r = (1/2) log²(b/a).

Both follow from a statement with absolute constants. Let Φ(x) = a_0 + sum_{i=1}^J a_i ψ(x-x_i) with a_i, x_i real, |a_0| + sum|a_i| ≤ 1. Put b_0 = a_0, b_h = -(1/(2πih)) sum_i a_i e(-hx_i) for h ≠ 0 (its Fourier coefficients), ρ(0) = 1,
ρ(h) = min{Q_k : Q_k ≥ 4|h|}, and

    M(R) = sum_{|h| ≤ q(R)/4} |b_h| log(R/ρ(h)),     F_R(θ) = sum_{n=1}^R Φ(x_0-nω) e(nθ).

**Theorem 3.** For each ε > 0 there is C_ε, depending only on ε, such that for all irrational ω, all Φ as above, all x_0 and all integers R ≥ 2

    (4/π²) M(R) - ε L(R) - C_ε log R  ≤  ‖F_R‖_1  ≤  (4/π²) M(R) + C log R.

**Theorem 4.** For p > 1 there is C_p, depending only on p, with ‖F_R‖_p^p ≤ C_p R^{p-1} for all ω, Φ, x_0, R as above. In particular ‖f_R‖_p^p ≤ C_p R^{p-1} for all irrational α > 1 and all β.

**Corollary 5.** Let α > 1 be irrational and Q_k the denominators of 1/α.
(a) ‖f_R‖_1/log R → ∞, and 4/π⁴ ≤ limsup ‖f_R‖_1/log²R ≤ 8/π⁴. The value 4/π⁴ is attained when log Q_{k+1}/log Q_k → ∞.
(b) ‖f_R‖_1 ~ (8/π⁴) log²R if and only if log Q_{k+1}/log Q_k → 1. This holds for almost every α and for every algebraic irrational α.
(c) ‖f_R‖_1 ≥ c log²R for some c > 0 and all large R if and only if sup_{k≥1} log Q_{k+1}/log Q_k < ∞, that is, if and only if 1/α has finite Diophantine type.
(d) For every function g with g(R) → ∞ there is α such that ‖f_R‖_1 ≤ g(R) log R for infinitely many R.

*m ∈ ℤ or m ≥ 1.* If B is defined with m ≥ 1 only, the elements n ≥ 1 that are lost satisfy n ≤ αm+β ≤ β, so there are at most max(β,0) of them and ‖f_R‖_p changes by at most max(β,0). So Theorem 1 and Corollary 5 hold for that definition too, for each fixed β.

**Known.** Problem 512 (Littlewood's conjecture: ‖sum_{n∈A} e(nθ)‖_1 ≥ c log|A| for every finite A ⊂ ℤ) was proved in 1981 by Konyagin and by McGehee, Pigno and Smith. The sharp constant 4/π² is due to A. E. Alsalem (arXiv 2612.03970v2, December 2026).

*Beatty sets.* T. D. Wooley (arXiv 2508.13384, Theorem 2.3) proved ‖f_R‖_1 ≪ log²(2R), and ‖f_R‖_p^p ≪ R^{p-1} for p > 1, when 1/α has finite Diophantine type. He asked (Oberwolfach Reports 22 (2025), p. 2760, as quoted by Chen and Alsalem) whether ‖f_R‖_1 ≪ log R and, for p > 1, ‖f_R‖_p^p ≪ R^{p-1} for all real α, β.
D. Chen (arXiv 2611.01494, Theorem 1.1): no; for one constructed pair α, β the norm is ≫ log²R along a sequence of R. Alsalem (Proposition 3.22): for every irrational α > 1 and every β, ‖f_R‖_1/log R → ∞; the proof is by contradiction from his inverse theorem and states no rate.

*Sawtooth sums.* They are the irrational part of the Lebesgue constants of polygons. F. Nazarov and A. Podkorytov (Algebra i Analiz 7 (1995), 214–238; read only as quoted in the next paper and in arXiv 2004.12236) proved bounds of order log²R for the limsup, and that the liminf of the norm over log²R is 0 exactly for Liouville numbers.
The paper (author line: "Curated by Paata Ivanisvili") "On two questions of Nazarov and Podkorytov on Lebesgue constants of polygons with irrational slopes" (repository paatai/nazarov-problems, folder paper/polygon-lebesgue, 7 December 2026; called [PL] below) proves, uniformly in x_0,
‖ sum_{n≤R} {nω+x_0} e(nθ) ‖_1 = (2/π³)(log²R - log²(R/Q_N)) + O(log R (log log R + log A)), A the largest partial quotient used, which is an asymptotic formula when log A = o(log R); in particular the limit 2/π³ of norm/log²R when the irrationality exponent of ω is 2.
It asks (Section "Open questions", second question), with a heuristic reason, whether for every irrational ω the norm is (2/π³)(log²R - log²(R/Q_N) - sum_{k<N} log²(Q_{k+1}/Q_k)) + o(log²R). Theorem 2 says yes, with the smaller error o(L(R)), which is meaningful for Liouville numbers too.

*What is added here.* The asymptotic formula for Beatty sets, for every irrational α > 1, with its consequences in Corollary 5; the answer to that question of [PL]; Theorem 4, which answers yes, for irrational α > 1, to the part p > 1 of Wooley's question (it is elementary for p ≥ 2: supremum norm times L² norm).
The reduction to a rational rotation is due to Nazarov and Podkorytov, and isolating a single peak goes back to them (both as credited in [PL]); [PL] also uses the near independence of the peaks at the points hω, and for slopes of irrationality exponent 2 its method would probably give Theorem 1 too.
The proof below was written before [PL] was read, and differs in the treatment of the scales between Q_k and Q_{k+1} (section 2) and of the interaction of peaks of different levels (section 3), which is what removes the condition on the partial quotients.

## 1. Kernels

Fix a smooth nondecreasing φ: ℝ → [0,1], φ = 0 on (-∞,1/2], φ = 1 on [1,∞). Put P = R+1 and, for 1 ≤ ρ ≤ R,

    u_ρ(t) = φ(t/ρ) φ((P-t)/ρ),    K_ρ(x) = sum_{n∈ℤ} u_ρ(n) e(nx).

On the integers u_1 is the indicator of [1,R].

**Lemma 1.** (a) |K_ρ(x)| ≤ C min(1/‖x‖, ρ^{-2}‖x‖^{-3}). (b) ‖K_ρ‖_1 = (4/π²) log(R/ρ) + O(1). (c) For 0 < κ ≤ 1, ∫_{‖x‖>κ/ρ} |K_ρ| ≤ C(1+log(1/κ)).

Proof. (a) Sum by parts once and three times: sum|Δu_ρ| ≤ 2, sum|Δ³u_ρ| ≤ ∫|u_ρ'''| ≤ Cρ^{-2}. (c) follows from (a). (b) By (a) the part ‖x‖ ≥ 1/ρ gives O(1). For
|x| ≤ 1/ρ compare with D(x) = sum_{n=1}^R e(nx): |K_ρ - D| ≤ #{1≤n≤R : u_ρ(n) ≠ 1} ≤ 2ρ, which gives O(1) after integration. The part |x| ≤ 1/R gives O(1). For
1/R ≤ |x| ≤ min(1/ρ,1/2), |D(x)| = |sin πRx|/(π|x|) + O(1), and 2∫_{1/R}^{1/ρ} |sin πRx| dx/(πx) = (2/π)∫_1^{R/ρ} |sin πy| dy/y = (2/π)(2/π) log(R/ρ) + O(1), because
|sin πy| has period 1 and mean 2/π. ∎

Call a smooth g: ℝ → ℂ *admissible on [A,B]*, 1/2 ≤ A ≤ B, if it is supported in [A,B] and |g^{(i)}(t)| ≤ C t^{-i} for i = 0,1,2 with an absolute C. Write ĝ(x) = sum_n g(n)e(nx).
Cut g with a smooth dyadic partition of unity, g = sum g_i, where g_i is supported in [2^{i-1},2^{i+1}] and is admissible; there are at most C(1+log(B/A)) nonzero pieces.

**Lemma 2.** Let g be admissible on [q/2,B], q ≥ 1 an integer, B ≥ q.
(a) |ĝ_i(x)| ≤ C 2^i (1+2^i‖x‖)^{-2}, so ‖ĝ_i‖_1 ≤ C and ‖ĝ‖_1 ≤ C(1+log(B/q)). Also ‖ĝ(·-δ) - ĝ‖_1 ≤ C|δ|B.
(b) For a residue class c mod q and an interval Y, ‖sum_{n∈Y, n≡c (q)} g(n)e(nθ)‖_1 ≤ C(1+log(B/q)).

Proof. (a) Two summations by parts. For the last claim n g_i(n)/2^i is admissible, so ‖ĝ_i'‖_1 ≤ C2^i; sum over 2^i ≤ 2B. (b) Write n = c+jq. The norm is that of G(y) = sum_j g(c+jq) e(jy) over the
j with c+jq ∈ Y. The piece g_i gives a sum with at most C J terms, J = 2^i/q ≥ 1/4. If [2^{i-1},2^{i+1}] contains no end of Y the sum is empty or smooth, and as in (a) it is ≤ C min(J, J^{-1}‖y‖^{-2}), with
integral ≤ C. At most C pieces contain an end of Y; for them one summation by parts gives ≤ C min(J,1/‖y‖), with integral ≤ C(1+log⁺J) ≤ C(1+log(B/q)). ∎

## 2. Decomposition

|b_h| ≤ 1/(1+|h|) for all h, since 1/(2π|h|) ≤ 1/(1+|h|) for h ≠ 0.

**Proposition 3.** For all irrational ω, all Φ as in Theorem 3, all x_0 and R ≥ 2, F_R(θ) = sum_{|h|≤q(R)/4} b_h e(hx_0) K_{ρ(h)}(θ-hω) + E(θ) with ‖E‖_1 ≤ C log R.

Proof. The constant a_0 contributes a_0K_1(θ), which is the term h = 0. By linearity it is enough to treat Φ = ψ, with b_0 = 0 and b_h = c_h := -1/(2πih). Let Q_N = q(R). Put v_k = u_{Q_k} - u_{Q_{k+1}} for 0 ≤ k < N and v_N = u_{Q_N}, so
sum_{k≥j} v_k = u_{Q_j}. Let T_k = Q_{k+1} for k < N and T_N = P; as Q_{N+1} ≥ R+1, T_k ≤ Q_{k+1} always. Let S_k(n) = sum_{0<|h|≤Q_k/4} c_h e(h(x_0-nω)). We show

    ‖ sum_n v_k(n) (ψ(x_0-nω) - S_k(n)) e(nθ) ‖_1 ≤ C (1 + log(T_k/Q_k)).                                    (2.1)

This is enough: F_R = sum_k sum_n v_k(n)ψ(x_0-nω)e(nθ); the sum over k of the right sides is ≤ C(N+1+log P) ≤ C log R, because Q_{k+2} ≥ 2Q_k; and
sum_k sum_n v_k(n)S_k(n)e(nθ) = sum_h c_h e(hx_0) sum_{k: Q_k ≥ 4|h|} v̂_k(θ-hω) = sum_h c_h e(hx_0) K_{ρ(h)}(θ-hω).

*Two ends.* Let λ be smooth on [0,1], λ = 1 on [0,1/3], λ = 0 on [2/3,1], λ(x)+λ(1-x) = 1. g(t) = v_k(t)λ(t/P) is admissible on [Q_k/2, 2T_k]. Indeed t ≤ 2P/3 on its support, so s = P-t ≥ t/2. If t ≤ Q_k/2 then v_k = 0; if
k < N and t > 2Q_{k+1} then s > Q_{k+1} and v_k = 0. The derivatives of φ(t/Q) live where Q/2 ≤ t ≤ Q, those of φ(s/Q) where Q/2 ≤ s ≤ Q and there t ≤ 2Q, those of λ(t/P) have size P^{-i}; in all cases the bound Ct^{-i} holds. The other
half v_k(t)λ(s/P) becomes the same g after n → P-n, and x_0-(P-n)ω = x_1+nω. So (2.1) follows from the next claim, applied with σ = ω and σ = -ω, q = Q_k, q' = Q_{k+1}, T = T_k.

*Claim.* Let q, q' be consecutive elements of (Q_k), q ≤ T ≤ q', σ = ±ω, x_0 real, and g admissible on [q/2,2T]. Then
‖ sum_n g(n) ( ψ(x_0-nσ) - sum_{0<|h|≤q/4} c_h e(h(x_0-nσ)) ) e(nθ) ‖_1 ≤ C(1+log(T/q)).

Let σ = p/q + η with |η| < 1/(qq'), gcd(p,q) = 1, and G(n) = ψ(x_0-np/q), which is q-periodic.

(i) *Replacing σ by p/q in ψ.* For n in a class c mod q the point y_c = x_0-np/q mod 1 is fixed, and x_0-nσ = y_c-nη moves monotonically with n over a distance ≤ 2T/(qq') ≤ 2/q for 1 ≤ n ≤ 2T. So ψ(x_0-nσ) = G(n) - nη + z(n), where the integer z(n), |z(n)| ≤ 2, counts the
passages through 0 mod 1. The y_c are the q points of a coset of (1/q)ℤ/ℤ, so z = 0 except for at most C classes c, and in each of these z is constant on each of at most C intervals. By Lemma 2(b) the part of z is ≤ C(1+log(T/q)). For the part of nη, n g(n)/(2T) is admissible and |η|2T ≤ 2/q, so Lemma 2(a) gives the same bound.

(ii) *Fourier coefficients of G.* G(n) = sum_{-q/2<m≤q/2} Ĝ(m) e(-mnp/q), Ĝ(m) = (1/q) sum_{n mod q} G(n)e(mnp/q). The points x_0-np/q mod 1 are y+j/q, 0 ≤ j < q, with some y ∈ [0,1/q). Using sum_{j<q} j z^j = q/(z-1) for z^q = 1 ≠ z,

    Ĝ(0) = y - 1/(2q),    Ĝ(m) = e(m(x_0-y)) / (q(e(-m/q)-1))  for m ≠ 0.

For 0 < |m| ≤ q/2, |e(-m/q)-1| ≥ 4|m|/q and |1/(q(e(-m/q)-1)) + 1/(2πim)| ≤ C/q, and |e(-my)-1| ≤ 2π|m|/q. With c_0 := 0 this gives

    |Ĝ(m) - c_m e(mx_0)| ≤ C/q  for |m| ≤ q/2,       |Ĝ(m)| ≤ 1/(4|m|) for m ≠ 0.                              (2.2)

(iii) sum_n g(n)G(n)e(nθ) = sum_m Ĝ(m) ĝ(θ-mp/q), and what is subtracted in the claim is sum_{0<|m|≤q/4} c_m e(mx_0) ĝ(θ-mσ). By Lemma 2(a) the difference has norm at most

    sum_{|m|≤q/4} (C/q) ‖ĝ‖_1 + sum_{q/4<|m|≤q/2} |Ĝ(m)| ‖ĝ‖_1 + sum_{0<|m|≤q/4} |c_m| · C|m||η|·2T.

|Ĝ(m)| ≤ 1/q in the second sum, and |c_m||m||η|T ≤ T/(qq') ≤ 1/q in the third. The total is ≤ C(1+log(T/q)). ∎

**Upper bound in Theorem 3.** By Proposition 3 and Lemma 1(b), ‖F_R‖_1 ≤ sum |b_h| ((4/π²) log(R/ρ(h)) + C) + C log R ≤ (4/π²)M(R) + C log R. ∎

## 3. Lower bound

Let 0 < ε ≤ 1/8. For |h| ≤ Q_N/4 the *level* of h is the k with ρ(h) = Q_k. So level k ≥ 1 means Q_{k-1} < 4|h| ≤ Q_k, and level 0 means h = 0. Put

    Λ_k = 1+log Q_k,  κ_h = ε min(1, Q_k/((1+|h|)Λ_k)),  r_h = κ_h/Q_k,  Ω_h = {θ : ‖θ-hω‖ ≤ r_h},   g_h(θ) = b_h e(hx_0) K_{ρ(h)}(θ-hω).

(3.1) If h ≠ h' have levels ≤ k, then ‖(h-h')ω‖ ≥ 1/(2Q_k), since 0 < |h-h'| ≤ Q_k/2 < Q_k and so ‖(h-h')ω‖ ≥ ‖Q_{k-1}ω‖ ≥ 1/(Q_{k-1}+Q_k). In particular Ω_h ∩ Ω_{h'} = ∅ if h ≠ h' have the same level.

Let Ω'_h be Ω_h minus the union of the Ω_{h'} with h' of higher level. The sets Ω'_h are pairwise disjoint. If θ ∈ Ω'_h ∩ Ω_{h'} with h' ≠ h, then h' has lower level than h. Hence, with

    X = sum_h ∫_{Ω_h^c} |g_h|,    Y = sum_h sum_{h' of higher level than h} ∫_{Ω_{h'}} |g_h|,

we get sum_h ∫_{Ω'_h} |g_h| ≥ sum_h ‖g_h‖_1 - X - Y and sum_h ∫_{Ω'_h} sum_{h'≠h} |g_{h'}| ≤ X + Y, and by Proposition 3

    ‖F_R‖_1 ≥ sum_h ∫_{Ω'_h} |F_R| ≥ sum_h ‖g_h‖_1 - 2X - 2Y - C log R ≥ (4/π²)M(R) - 2X - 2Y - C log R.             (3.2)

**X.** By Lemma 1(c), X ≤ C sum_h (1+log(1/κ_h))/(1+|h|). For h of level k, log(1/κ_h) = log(1/ε) + log⁺((1+|h|)Λ_k/Q_k). The last term is at most log(2Λ_k), and it is 0 unless 1+|h| ≥ Q_k/Λ_k; the sum of 1/(1+|h|) over those h with |h| ≤ Q_k/4 is ≤ C(1+log Λ_k). So

    X ≤ C(1+log(1/ε)) log R + C sum_{k≤N} (1+log Λ_k)².                                                          (3.3)

**Y.** Let h' have level l ≥ 1 and h lower level. Put q = Q_{l-1}, q' = Q_l, so |h| ≤ q/4 < |h'| ≤ q'/4, and m = h'-h, 0 < |m| ≤ q'/2. By (3.1) ‖mω‖ ≥ 1/(2q') ≥ 4r_{h'}, so on Ω_{h'} we have ‖θ-hω‖ ≥ ‖mω‖/2, and by Lemma 1(a)
∫_{Ω_{h'}} |g_h| ≤ C|b_h| r_{h'}/‖mω‖. Write ω = a/q+η, 1/(2qq') < |η| < 1/(qq').

* If m = jq, then |j|‖qω‖ ≤ (q'/(2q))(1/q') ≤ 1/2, so ‖mω‖ = |j|‖qω‖ ≥ |j|/(2q'). With r_{h'} ≤ ε/q', the sum over j of r_{h'}/‖mω‖ is ≤ Cε(1+log(q'/q)).
* If q ∤ m, then |mη| ≤ 1/(2q) ≤ ‖ma/q‖/2, so ‖mω‖ ≥ ‖ma/q‖/2. Here use r_{h'} ≤ ε/((1+|h'|)Λ_l). For |h'| ∈ [V,2V), V ≥ q/4, the h' fill at most C(V/q+1) blocks of q consecutive integers, and the sum of 1/‖ma/q‖ over such a block, without q | m, is ≤ Cq(1+log q).
  So the sum of r_{h'}/‖mω‖ over these h' is ≤ Cε(1+log q)/Λ_l ≤ Cε, and over all dyadic V it is ≤ Cε(1+log(q'/q)).

Summing over h with weight |b_h| ≤ 1/(1+|h|),

    Y ≤ Cε sum_{l=1}^N (1+log Q_{l-1})(1+log(Q_l/Q_{l-1})) ≤ Cε (L(R) + log R).                                     (3.4)

For the last step: sum_{l≤N} log Q_{l-1} log(Q_l/Q_{l-1}) ≤ L(R); N+1 ≤ C log R; and for l < N, Q_{l+1} ≥ 2Q_{l-1} gives
log 2 · log Q_{l-1} ≤ log Q_{l-1} log(Q_l/Q_{l-1}) + log Q_l log(Q_{l+1}/Q_l), while log Q_{N-1} ≤ log R; so sum_{l≤N} log Q_{l-1} ≤ C(L(R)+log R).

**End.** (1+log Λ_k)² ≤ ε log Q_k + C_ε, so sum_{k≤N} (1+log Λ_k)² ≤ Cε(L(R)+log R) + C_ε log R. With (3.2)–(3.4), ‖F_R‖_1 ≥ (4/π²)M(R) - CεL(R) - C_ε log R. Replacing ε by ε/C proves Theorem 3. ∎

## 4. Theorems 1 and 2

For s ≥ 1 let ρ'(s) = min{Q_k : Q_k ≥ s}. Then q(r) ≥ s if and only if r ≥ ρ'(s), so by Fubini

    L(R) = ∫_1^R ∫_1^{q(r)} ds/s dr/r = ∫_1^{q(R)} log(R/ρ'(s)) ds/s.                                                (4.1)

Fix ω and Φ. Let d_h = |sum_i a_i e(-hx_i)|, so |b_h| = d_h/(2π|h|), and suppose (1/H) sum_{h≤H} d_h → μ (d_{-h} = d_h). Let W(t) = log(R/ρ'(4t)) for 1/4 ≤ t ≤ q(R)/4 and W(t) = 0 for t > q(R)/4. W is nonincreasing, 0 ≤ W ≤ log R, and M(R) = |a_0| log R + (1/π) sum_{h≥1} d_h W(h)/h.
We have sum_{h≤H} d_h/h = μ log H + E(H) with |E(H)| ≤ δ log H + C_δ for every δ > 0 and H ≥ 1, where C_δ depends on δ, ω, Φ. Summation by parts gives

    | sum_{h≥1} d_h W(h)/h - μ ∫_1^∞ W(t) dt/t | ≤ δ ∫_1^∞ W(t) dt/t + C_δ log R.

By (4.1), ∫_1^∞ W(t)dt/t differs from L(R) by at most log 4 · log R. So M(R) = (μ/π) L(R) + O(δL(R) + C_δ log R). Finally L(R)/log R → ∞, because q(r) → ∞. With Theorem 3 and δ, ε → 0,

    ‖F_R‖_1 = (4μ/π³ + o(1)) L(R)   if μ > 0, uniformly in x_0.                                                     (4.2)

*Theorem 2.* Φ = ψ: d_h = 1, μ = 1. This gives the claim for ψ(x_0-nω); replace ω by -ω, which has the same Q_k (‖Qω‖ = ‖-Qω‖, and the Q_k are the successive minima of ‖Qω‖; Q_0 = 1).

*Theorem 1.* n = ⌊αm+β⌋ means (n-β)ω ≤ m < (n-β)ω+ω. So n ∈ B if and only if βω-nω mod 1 lies in [0,ω), and 1_{[0,ω)}(x) = ω + ψ(x-ω) - ψ(x). Apply (4.2) to Φ/3 with x_0 = βω: d_h is |e(-hω)-1|/3 = 2|sin πhω|/3, and by Weyl's theorem its mean is
(2/3)∫_0^1 |sin πx| dx = (2/3)(2/π). So ‖f_R‖_1 = 3·((4/π³)(4/(3π)) + o(1)) L(R) = (16/π⁴+o(1)) L(R). ∎

## 5. Corollary 5

Let l_k = log Q_k, x = log R. Since log q(r) ≤ log r, L(R) ≤ x²/2, which is the upper bound in (a). L(R)/log R → ∞ was used above.

(a) If l_{k+1} ≥ 2l_k for infinitely many k, take R = Q_k² ≤ Q_{k+1}: L(R) ≥ l_k·l_k = x²/4. Otherwise log q(r) ≥ (1/2) log r for all large r, and L(R) ≥ (1/4-o(1))x². So limsup L(R)/x² ≥ 1/4. If l_{k+1}/l_k → ∞ and Q_k ≤ R < Q_{k+1}, then
L(R) ≤ l_{k-1}l_k + l_k(x-l_k) ≤ o(l_k²) + x²/4, so the limsup is 1/4.

(b) x²/2 - L(R) = ∫_1^R log(r/q(r)) dr/r. If l_{k+1}/l_k → 1 the integrand is o(log r). If l_{k+1} ≥ (1+c)l_k for infinitely many k, take R = Q_{k+1}: the integral is ≥ (l_{k+1}-l_k)²/2 ≥ c'x². For almost every ω the partial quotients satisfy a_k ≤ k² for large k
(Borel–Bernstein) and k ≤ C log Q_k, so l_{k+1}/l_k → 1; for algebraic ω this is Roth's theorem.

(c) If l_{k+1} ≤ κl_k for all large k, then log q(r) ≥ (1/κ) log r for large r and L(R) ≥ (1/(2κ)-o(1))x². If l_{k+1}/l_k is unbounded, take R = Q_{k+1} along a subsequence with l_k/l_{k+1} → 0: L(R) ≤ l_k l_{k+1} = o(x²). Since 1/(2Q_{k+1}) ≤ ‖Q_kω‖ ≤ 1/Q_{k+1} and ‖Qω‖ ≥ ‖Q_kω‖ for
Q_k ≤ Q < Q_{k+1}, sup l_{k+1}/l_k < ∞ is the same as inf_Q Q^κ‖Qω‖ > 0 for some κ.

(d) At R = Q_{k+1}, L(R) ≤ l_k log R. Choose the partial quotients one after another, each so large that g(R) ≥ l_k for all R ≥ Q_{k+1}. As 16/π⁴ < 1, ‖f_R‖_1 ≤ g(R) log R for R = Q_{k+1}, k large. ∎

## 6. Theorem 4

Let p > 1; constants may depend on p. We use the decomposition of section 2 in L^p; the term a_0 has norm ≤ ‖K_1‖_p ≤ CR^{1-1/p}, and by linearity Φ = ψ. Let g be one of the admissible functions on [q/2,2T], q = Q_k, T = T_k.
* From Lemma 2(a), ‖ĝ_i‖_p ≤ C2^{i(1-1/p)}, so ‖ĝ‖_p ≤ CT^{1-1/p}. In (iii) every norm ‖ĝ‖_1 is replaced by ‖ĝ‖_p and the third sum gets the factor T^{1-1/p}. In (i) the pieces in the proof of Lemma 2(b) have norm ≤ CJ^{1-1/p} ≤ C2^{i(1-1/p)}. So the left side of (2.1), in L^p, is ≤ CT_k^{1-1/p}.
* For S_k: the points hω, |h| ≤ q/4, are 1/(2q)-separated by (3.1) and 2^i ≥ q/4, so sum_h |ĝ_i(θ-hω)| ≤ C2^i for all θ. Hölder's inequality gives
  ‖sum_h c_h e(hx_0) ĝ_i(θ-hω)‖_p^p ≤ (C2^i)^{p-1} sum_h |c_h|^p ‖ĝ_i‖_1 ≤ C2^{i(p-1)}. Summing over i, the part of S_k has L^p norm ≤ CT_k^{1-1/p}.
Hence ‖F_R‖_p ≤ C sum_{k≤N} T_k^{1-1/p} ≤ CR^{1-1/p}, since T_k = Q_{k+1} ≤ R for k < N, T_N = R+1, and Q_{k+2} ≥ 2Q_k. ∎

## 7. Limits

* The rate of convergence is not explicit in Theorem 1: it depends on the equidistribution of |sin πhω| and on how fast L(R)/log R grows. The lower bound in Theorem 3 loses more than C log R ([PL] asks whether an error O(log R) holds for bounded partial quotients). Numerically, for the golden ratio, the loss looks like a constant times log R·loglog R, so an error O(log R) seems unlikely; this is evidence, not a proof.
  A heuristic from the review: the contributions of the peaks behave like a heavy-tailed sum, which suggests (2/π³) log²R - (4/π³) log R·loglog R + O(log R) for the sawtooth with ω the golden ratio. For 19 Fibonacci numbers R from 6765 to 39088169, the slope in log R of what remains after these two terms stays between 0.373 and 0.391 (computed in the review, not in code/).
* The asymptotic formula of Theorem 1 is not treated for rational α.
* *All real α in Theorem 4.* Wooley's question is about all real α, β. The cases that are missing in Theorem 4 are elementary; let p > 1 and first m ∈ ℤ. (i) α ≥ 1 rational: the bound of Theorem 4 holds with the same C_p. Indeed let m_0 be the least m with ⌊αm+β⌋ ≥ 1 and β' = αm_0+β. The elements of B in [1,R] are the numbers ⌊αm+β'⌋ ≤ R with m ≥ 0. As ⌊·⌋ is continuous from the right, they do not change if α is replaced by a slightly larger irrational α'; the terms with m < 0 stay below 1 and those above R stay above R. (ii) 0 < α < 1: B = ℤ, and f_R is a sum over an interval, with ‖f_R‖_p^p ≤ C_pR^{p-1}. (iii) α = 0: B has one element. (iv) α < 0: replace m by -m. If m runs over the positive integers only, then for α > 0 the set loses at most max(β,0) elements n ≥ 1, as said after Corollary 5, and for α ≤ 0 it has a finite number of positive elements that depends only on α and β. So the answer to the part p > 1 of the question is yes for all real α, β, with a constant that depends on α, β and p. For p ≥ 2 the bound holds for every set A ⊂ [1,R] of integers, since ‖f‖_p^p ≤ ‖f‖_∞^{p-2}‖f‖_2² ≤ R^{p-1}; so the content of Theorem 4 is the range 1 < p < 2.
* For the triangle W_ω = {0 ≤ v ≤ ωu ≤ ω}, ω > 0, the Lebesgue constant is (6/π³) log²λ + ‖sum_{0≤n≤λ} {nω} e(nθ)‖_1 + O(log λ log log λ) (formula (*) of Nazarov and Podkorytov, proved again in [PL]). With Theorem 2 this gives (6/π³) log²λ + (4/π³+o(1)) L_ω(λ) + O(log λ log log λ) for every irrational ω > 0. We did not check that formula.
* The programs in code/ test the statements numerically; they are not part of the proof. They do not test Theorem 4, Corollary 5, the replacement of M(R) by a multiple of L(R), or the dependence on β.
* Not proof-checked by a machine, and not read by a human mathematician.
