# The L¹ norm of exponential sums over Beatty sequences

Related to Erdős Problem 512 (Littlewood's conjecture, solved in 1981 by Konyagin and by McGehee, Pigno and Smith).

For every irrational α > 1 and B = {⌊αm+β⌋}, the L¹ norm of Σ_{n≤R, n∈B} e(nθ) is (16/π⁴ + o(1)) L(R), where L(R) = ∫_1^R log q(r) dr/r and q(r) is the largest denominator ≤ r of a convergent of 1/α. T. D. Wooley asked whether the norm is O(log R); D. Chen and A. E. Alsalem showed that it is not. The formula gives the asymptotic size for every irrational slope. The part p > 1 of his question (is the p-th power of the L^p norm O(R^{p-1})?) is answered yes for irrational α > 1. A second theorem gives the same formula, with another constant, for the sums Σ {nω+x} e(nθ) and answers a question in a paper of the repository paatai/nazarov-problems.

* `body.md`: statement, what was known, result, method.
* `PROOF.md`: complete proof, by hand.
* `NOTES.md`: sources, searches, discarded ideas, doubts.
* `code/`, `run_all.sh`: numerical tests; they are not part of the proof.

Run `sh run_all.sh` (Python 3 with numpy, about 25 seconds). Set `PYTHON` to choose the interpreter.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it.
