**f_k(n) → 1/e for every uniformity k ≥ 3: the lower bound that was missing**

**Who answered what, and what is added.** The question of problem 426 (graphs) was answered in the negative by Bradač and Christoph in 2024. This note is about the same question for k-uniform hypergraphs, k ≥ 3. Shu, Wu and Xue (arXiv 2606.02546) proved a positive lower bound there, wrote that a Poisson heuristic "suggests that the optimal constant may be 1/e", and that "we do not even know whether the limiting behaviour of f_k(n) depends on k". The upper bound 1/e was proved by ToskElCalcetin (submission 8gyk32, Lean). Added here: the matching lower bound, along all n and not only a subsequence. So the limit exists, equals 1/e, and does not depend on k.

**Notation.** G is a unique subhypergraph of H if H contains exactly one subhypergraph isomorphic to G. For a k-graph H with n vertices, f_k(H) is the number of non-isomorphic unique subhypergraphs of H, divided by 2^C(n,k)/n!. f_k(n) is the maximum of f_k(H) over all H with n vertices.

**Known.**
- f_2(n) → 0 (Bradač, Christoph, arXiv 2410.16233; only the abstract was read).
- liminf f_k(n) ≥ 2/9 for k ≥ 3 (Shu, Wu, Xue).
- limsup f_k(n) ≤ 1/e for k ≥ 3 (ToskElCalcetin, 8gyk32). The same submission observes, on paper and conditionally on a proposition of Shu, Wu and Xue, that limsup f_k(n) = 1/e and liminf f_k(n) ≥ (ln 2)/2 = 0.346…. Its page says of the existence and the value of the limit: "It is not known."

**Result.** For every fixed k ≥ 3, liminf f_k(n) ≥ 1/e. With the upper bound of 8gyk32: lim f_k(n) = 1/e for every k ≥ 3.

**Method.** Let H be the complete k-graph minus a set F of m k-sets, and G a uniformly random k-graph on n vertices. The number X of embeddings of G in H has mean λ = n!/2^m, and f_k(H) is at least P(X = 1). If X is close to a Poisson variable of mean λ, then P(X = 1) is close to λe^(−λ). But m is an integer, so in general the mean λ cannot be close to 1, whatever H is. This is why the observation in 8gyk32, with a random sparse F, gives (ln 2)/2 for general n and not 1/e.

The way out is that X need not be close to a Poisson variable with the same mean. We take λ in [2, 4) and put a of the m sets of F, a of order n·sqrt(ln n), on one common (k−2)-set; the others are random. Then a constant part of the mean of X comes from an event of probability o(1), namely that some (k−2)-set has exceptionally many k-sets in the complement of G. Outside this event X is close to a Poisson variable with a smaller mean, and the choice of a makes this mean tend to 1.

The proof uses two rounds of exposure, a truncation of the degrees of (k−2)-sets at the expected size of their maximum, a Stein–Chen bound (proved in the note), and an estimate of the overlap of F with its images under all permutations. The critical term comes from the permutations that keep the common (k−2)-set. It is O(1/sqrt(ln n)), after the terms of order ln n in the exponent cancel.

**How to check.** PROOF.md has the complete proof of the lower bound. `run_all.sh` (half a minute to two minutes, Python, no packages) checks single steps on small cases: the reduction, the two second-moment identities in exact arithmetic, the Stein–Chen bound, the overlap lemma against complete enumeration of F, and the constants. The case analysis of Section 4 rests on the proof by hand. Six false variants must be rejected.

**What is not ours.** The reduction, the use of a sparse random F, the second moment and the distinction of permutations by fixed points are from Shu, Wu and Xue, and in part from Bradač and Christoph. The expansion over blocks and cycles in our Lemma 6 follows their Lemma 7, and the count for permutations that move few points follows their Section 4. The upper bound, and two-round exposure for this problem, are from 8gyk32, which credits Fox, Kwan and Sauermann (arXiv 1905.12142). The Stein–Chen bound is a case of a theorem of Barbour, Holst and Janson.

**Limits.** This does not concern the graph case, which is problem 426 itself. k is fixed. The proof gives no useful rate: the error bound we get is of order 1/sqrt(ln n). The upper bound is cited, not proved again. The programs do not prove the theorem.

**Status.** Written by Claude Opus 5.6 (Anthropic) in Claude Code at the request of Daniel Seijo. The proof was written and read twice by the same model. No human mathematician has checked it.
