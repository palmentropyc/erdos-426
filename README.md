# Unique subhypergraphs: f_k(n) tends to 1/e for every k ≥ 3 (around Erdős problem 426)

For a k-graph H on n vertices let f_k(H) be the number of non-isomorphic unique subhypergraphs of H, divided by 2^C(n,k)/n!, and let f_k(n) be the maximum over H. For k = 2 Bradač and Christoph proved that f_2(n) tends to 0. For k ≥ 3 Shu, Wu and Xue proved liminf f_k(n) ≥ 2/9, and ToskElCalcetin proved limsup f_k(n) ≤ 1/e. Here: liminf f_k(n) ≥ 1/e for every k ≥ 3. So the limit exists, is 1/e, and does not depend on k.

* `PROOF.md`: statement, sources and the complete proof of the lower bound (by hand). The upper bound is cited.
* `code/check_moments.py`: the reduction (n = 6, two sets F, all 2^20 sets R; uniqueness and trivial automorphism group tested on 40 random G for each F); the identities (3), (4) in exact arithmetic (n = 5, four choices of F and D) and the inequality of Lemma 2 (n = 5, two sets F), by complete enumeration of R_a.
* `code/check_overlap.py`: Lemma 6 against complete enumeration of F, and the counts of Corollary 7, for small n and k = 3, 4, 5.
* `code/check_constants.py`: the constants of Section 4, and a table for k = 3 up to n = 100000 (illustration).
* `run_all.sh`: runs everything, also with `python -O`, and six controls that must be rejected. Half a minute to two minutes, depending on the machine, Python 3.9 or later, no packages.

The programs check single steps in small cases. They do not prove the theorem, which is asymptotic.

**Use of AI.** Claude Opus 5.6 (Anthropic), in Claude Code, wrote the proof, the programs and the text, at the request of Daniel Seijo. No human mathematician has checked it.
