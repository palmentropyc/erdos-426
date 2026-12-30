# Unique subhypergraphs: the limit is 1/e for every uniformity k ≥ 3

This note is about the analogue of Erdős problem 426 for k-uniform hypergraphs, k ≥ 3. The problem itself (graphs) was answered by Bradač and Christoph.

## 0. Statement, and what was known

A k-graph is a k-uniform hypergraph. G is a *unique subhypergraph* of H if H contains exactly one subhypergraph isomorphic to G. For a k-graph H with n vertices let f_k(H) be the number of non-isomorphic k-graphs G with at most n vertices that are unique subhypergraphs of H, divided by 2^C(n,k)/n!, and let f_k(n) be the maximum of f_k(H) over all H with n vertices.

* k = 2: Erdős asked whether f_2(n) stays above a positive constant. Bradač and Christoph [BC] proved f_2(n) → 0.
* k ≥ 3: Shu, Wu and Xue [SWX] proved liminf f_k(n) ≥ 2/9. They write that a Poisson heuristic "suggests that the optimal constant may be 1/e", and that it is not known "whether the limiting behaviour of f_k(n) depends on k".
* k ≥ 3: limsup f_k(n) ≤ 1/e was proved by ToskElCalcetin [T] (submission 8gyk32 on erdosproblemaday.com, 27 December 2026, checked in Lean). The same submission observes, in words and conditionally on Proposition 5 of [SWX], that limsup f_k(n) = 1/e and liminf f_k(n) ≥ (ln 2)/2 = 0.3465…. The page of that proof says of the existence and the value of the limit: "It is not known."

**Theorem 1.** For every fixed k ≥ 3, liminf f_k(n) ≥ 1/e. Together with [T], lim f_k(n) = 1/e for every k ≥ 3.

So the limit exists and does not depend on k. *On the rate.* I have not worked out an explicit error term. The largest error that I see in the proof is the term C/x₀ in Section 4 (I), where x₀ = (2 ln M)^(1/2) is of order (ln n)^(1/2); so the proof gives nothing better than an error of order 1/√(ln n).

**Where the difficulty was.** Let H be the complete k-graph minus a set F of m edges, and let G be a uniformly random k-graph on n vertices. The number X of embeddings of G in H has mean λ = n!·2^(−m). This is true for every H, so the mean can only be changed by factors of 2, and X with a Poisson distribution of mean λ has P(X = 1) = λe^(−λ) < 1/e when λ ≠ 1. The idea here: put some of the edges of F on a common (k−2)-set so that a constant fraction of the mean comes from rare events. Then X is close to a Poisson variable whose mean is smaller than λ, and by the number a of these edges this smaller mean can be tuned to 1.

## 1. Notation and reduction

k ≥ 3 is fixed and n → ∞. The letters C, c are positive constants that depend only on k and may change from line to line; o(1) is uniform in everything that is not fixed. 𝒯 is the set of k-subsets of [n], N = |𝒯| = C(n,k). A k-graph on [n] is a subset of 𝒯. A permutation π of [n] acts on 𝒯.

An embedding of G ⊂ 𝒯 in H ⊂ 𝒯 is a permutation π with π(G) ⊂ H. Let G be a uniformly random subset of 𝒯. Then

f_k(H) ≥ P(G has exactly one embedding in H).

(This is the easy half of [SWX, Lemma 4].) Proof: let G have exactly one embedding π in H. If σ is an automorphism of G, then πσ is also an embedding, so σ = id. Hence the isomorphism class of G has exactly n! labelled members, and they all have exactly one embedding in H. H contains exactly one subhypergraph isomorphic to G. So the number of these classes is 2^N·P(…)/n!, and all of them are counted in f_k(H)·2^N/n!.

Let H = 𝒯 ∖ F and R = 𝒯 ∖ G. R is uniformly random as well. π is an embedding of G in H if and only if π⁻¹(F) ⊂ R. So the number of embeddings is distributed as

X = #{π ∈ S_n : π(F) ⊂ R},

and Theorem 1 follows if for every large n there is a set F with P(X = 1) = 1/e + o(1).

**Parameters.**

* q = k − 2 ≥ 1, T₀ = {1,…,q}, M = C(n,q). For a q-set T let L_T be the set of all k-sets that contain T; ℓ = |L_T| = C(n−q, 2). So cn² ≤ ℓ ≤ n², and ℓ/N ≤ C/n.
* m = ⌊log₂ n!⌋ − 1, so λ = n!·2^(−m) ∈ [2, 4).
* δ = n^(−1/2), p = 1/(2(1−δ)). Then p(1−δ) = 1/2 and p = 1/2 + O(δ).
* s = (ℓp(1−p))^(1/2), x₀ = (2 ln M)^(1/2), so c(ln n)^(1/2) ≤ x₀ ≤ C(ln n)^(1/2). Put D = pℓ + x₀s.
* Φ is the distribution function of the standard normal distribution. Let t be defined by Φ(t) = 1/λ ∈ (1/4, 1/2]; so −1 < t ≤ 0.
* a is the integer part of (x₀ − t)s/(1−p). So a = O(n(ln n)^(1/2)), a²/ℓ = O(ln n) and
 a²/ℓ = (x₀−t)²p/(1−p) + o(1) = (x₀−t)² + o(1). (1)
 (The rounding changes a²/ℓ by O(a/ℓ) = o(1), and p/(1−p) = 1 + O(δ).)
* b = m − a. So b = (1−o(1)) n log₂ n.

F = F₁ ∪ F₂, where F₁ is a random subset of L := L_{T₀} with a elements, F₂ is a random subset of 𝒯₂ := 𝒯 ∖ L with b elements, both uniform and independent. Statements about P and E without an index are for a fixed F of this form, and they hold for every such F, uniformly. At the end one good choice of F is fixed. Put α₁ = a/ℓ = O((ln n)^(1/2)/n) and α₂ = b/|𝒯₂| = O(n^(1−k) ln n).

**Two rounds.** Let R = R_a ∩ R_b, where each element of 𝒯 is in R_a with probability p and in R_b with probability 1−δ, all independent. Then R is uniformly random. Define

* 𝒞 = {π : π(F) ⊂ R_a}, Λ = |𝒞|(1−δ)^m,
* V = Σ (1−δ)^(2m)((1−δ)^(−|πF ∩ π'F|) − 1), the sum over all ordered pairs π ≠ π' in 𝒞.

**Lemma 2** (a case of a theorem of Barbour, Holst and Janson [BHJ]). Given R_a, the total variation distance of the distribution of X from the Poisson distribution with mean Λ is at most V + Λ(1−δ)^m.

*Proof.* This is the Stein–Chen method with a monotone coupling; we write it out. Fix R_a and assume Λ > 0. X is the sum over π ∈ 𝒞 of the indicators J_π = 1[π(F) ⊂ R_b], and EJ_π = ρ := (1−δ)^m. By the method, the distance is at most the supremum of |E(Λg(X+1) − Xg(X))| over functions g with |g(i+1) − g(i)| ≤ min(1, 1/Λ) for all i ≥ 1. We have E(J_π g(X)) = ρ·E g(X_π), where X_π is the number of π' ∈ 𝒞 with π'(F) ⊂ R_b ∪ π(F): given π(F) ⊂ R_b, the other elements of R_b are still independent. X_π counts π itself and all π' that X counts. So X_π − 1 ≥ X − J_π, and

|X_π − (X+1)| ≤ (X_π − 1 − X + J_π) + J_π.

Therefore |E(Λg(X+1) − Xg(X))| ≤ Σ_π ρ·E|X_π − (X+1)| ≤ Σ_π ρ(E X_π − 1 − Λ + 2ρ) = E X² − Λ − Λ² + 2Λρ, because Σ_π ρ·E X_π = Σ_π E(J_π X) = E X². The covariance of J_π and J_π' is (1−δ)^(2m)((1−δ)^(−|πF∩π'F|) − 1) for π ≠ π', and the variance of J_π is ρ − ρ². So Var X = Λ − Λρ + V, and the bound is V + Λρ. ∎

(1−δ)^m ≤ exp(−δm) → 0. So Theorem 1 follows from:

**Proposition 3.** For every large n there is a choice of F = F₁ ∪ F₂ such that Λ → 1 and V → 0 in probability as n → ∞.

Indeed, then P(X = 1 | R_a) → e^(−1) in probability, and P(X = 1) → 1/e.

*What the proof takes from others.* The reduction to π(F) ⊂ R, the use of a random sparse F, the second moment Σ 2^(I_τ) and the distinction of the permutations by their number of fixed points are in [SWX] (and the reduction in [BC]). The expansion over blocks and cycles in Lemma 6 follows [SWX, Lemma 7], and the count for permutations that move few points follows their Section 4. Two-round exposure for this problem is in [T], which credits Fox, Kwan and Sauermann [FKS]. What is added here is the set F₁ on a common (k−2)-set, the choice of its size, and the estimates that this needs (Sections 2 to 4). Proposition 5 of [SWX] is not used.

## 2. Truncation

For a q-set T let deg(T) = |L_T ∩ R_a|, a binomial variable with parameters ℓ, p. Let 𝒞' be the set of those π ∈ 𝒞 with deg(π(T₀)) ≤ D, and let Λ', V' be defined like Λ, V with 𝒞' in place of 𝒞.

**Lemma 4** (tails). There are constants C, n₀ such that for ℓ ≥ n₀, p ∈ [1/2, 3/5], ℓ' ∈ [ℓ/2, ℓ], s' = (ℓ'p(1−p))^(1/2) and 1 ≤ x ≤ ℓ^(1/8), a binomial variable B with parameters ℓ', p satisfies P(B ≥ ℓ'p + xs') ≤ (C/x) e^(−x²/2) and P(B ≤ ℓ'p − xs') ≤ (C/x) e^(−x²/2).

*Proof.* This is the usual moderate deviation estimate. By Stirling's formula P(B = ℓ'p + ys') ≤ (C/s') e^(−y²/2) for |y| ≤ 2ℓ^(1/8), because the error in the exponent is O(y³/s'). For j ≥ ℓ'p + xs' the ratio P(B = j+1)/P(B = j) = (ℓ'−j)p/((j+1)(1−p)) is at most 1 − cx/s'. So the upper tail is at most (C/s')e^(−x²/2)·(s'/(cx)). (If the first integer j is ℓ'p + ys' with y slightly larger than x, the point bound is only smaller.) The lower tail is symmetric. ∎

*With probability 1 − o(1) all q-sets T satisfy deg(T) ≤ D.* By Lemma 4 the probability of the opposite is at most M(C/x₀)e^(−x₀²/2) = C/x₀ → 0. So with probability 1 − o(1) we have 𝒞' = 𝒞, Λ' = Λ and V' = V, and it is enough to prove Proposition 3 for Λ' and V'.

**First moment.** For fixed π, given π(F) ⊂ R_a, deg(π(T₀)) is a plus a binomial variable with parameters ℓ−a, p, because π(F₂) has no element that contains π(T₀). Its mean minus D is a + (ℓ−a)p − pℓ − x₀s = a(1−p) − x₀s = −ts + O(1), and its variance is s²(1 + o(1)). By the Berry–Esseen theorem

P(deg(π(T₀)) ≤ D | π(F) ⊂ R_a) = Φ(t) + o(1). (2)

Since n!·p^m(1−δ)^m = n!·2^(−m) = λ, we get EΛ' = λ(Φ(t) + o(1)) = 1 + o(1).

**Second moment.** For π ≠ π' put I = |π(F) ∩ π'(F)|. With τ = π⁻¹π' we have I = I_τ := |F ∩ τ(F)|. Let g(π,π') be the probability of deg(π(T₀)) ≤ D and deg(π'(T₀)) ≤ D, given π(F) ∪ π'(F) ⊂ R_a. The set π(F) ∪ π'(F) has 2m − I elements, so

E Λ'² = EΛ'·(1−δ)^m + (λ²/n!²) Σ_{π≠π'} p^(−I) g(π,π'), (3)
E V' = (λ²/n!²) Σ_{π≠π'} (2^I − p^(−I)) g(π,π'). (4)

(In (4) we used p^(−I)(1−δ)^(−I) = 2^I.) Note that 1 ≤ p^(−I) ≤ 2^I.

Let St be the group of all τ with τ(T₀) = T₀. |St| = n!/M.

*Pairs with τ ∉ St.* Then T = π(T₀) and T' = π'(T₀) are different and

g(π,π') ≤ Φ(t)² + o(1), uniformly. (5)

Proof: let ξ_e, e ∈ 𝒯, be independent, equal to 1 with probability p and to 0 otherwise. Given π(F) ∪ π'(F) ⊂ R_a we can take R_a = {e : ξ_e = 1} ∪ π(F) ∪ π'(F). So deg(T) ≥ a + Σξ_e over e ∈ L_T ∖ π(F₁), and the same for T'. Let U = L_T ∩ L_{T'}. Since |T ∪ T'| ≥ k−1, |U| ≤ n. By Hoeffding's inequality, with probability 1 − o(1) the sums of ξ_e over U ∖ π(F₁) and over U ∖ π'(F₁) differ from their means by less than n^(0.6) = o(s). So up to o(1), g is at most the probability that two sums, over the disjoint sets L_T ∖ (π(F₁) ∪ U) and L_{T'} ∖ (π'(F₁) ∪ U), are both at most their means plus ts + o(s). These sums are independent, and by the Berry–Esseen theorem each of the two events has probability Φ(t) + o(1).

*Pairs with τ ∈ St, τ ≠ id.* Then T = T'. Let I₁ = |F₁ ∩ τ(F₁)|. Since τ maps L to L, the sets π(F₂), π'(F₂) have no elements in L_T, and π(F₁) ∪ π'(F₁) has 2a − I₁ elements. So g = θ(I₁), where

θ(i) = P(2a − i + B ≤ D), B binomial with parameters ℓ − 2a + i, p.

*Claim:* for 0 ≤ i ≤ (ln n)², θ(i) ≤ (C/x₀) exp(−(x₀ − 2t)²/2). (6)

Proof: the mean of 2a − i + B minus D is (2a−i)(1−p) − x₀s = (x₀ − 2t)s + O(ln² n). The standard deviation of B is at most s, and s ≥ cn. So B is at least x₀ − 2t − O(ln² n/n) standard deviations below its mean. This number is at least 1 for large n and O((ln n)^(1/2)). Lemma 4 gives (6), since the error changes the exponent only by o(1).

Define

Y = (1/n!) Σ_{τ∉St} (2^(I_τ) − 1), Z = (1/n!) Σ_{τ∈St, τ≠id} 2^(I_τ) θ(I₁(τ)).

Both are ≥ 0 and depend only on F. By (3), (4), (5) and 1 ≤ p^(−I) ≤ 2^I, g ≤ 1:

E Λ'² ≤ o(1) + λ²((Φ(t)² + o(1))(1 + Y) + Z), E V' ≤ λ²(Y + Z).

**Proposition 5.** E_F(Y + Z) → 0, where E_F is the expectation over the random choice of F.

Given this, choose F with Y + Z ≤ E_F(Y + Z) = o(1). Then EV' → 0 and EΛ'² ≤ λ²Φ(t)² + o(1) = 1 + o(1), and EΛ' = 1 + o(1), so Λ' → 1 in L². This proves Proposition 3 and Theorem 1. It remains to prove Proposition 5.

## 3. The expected overlap for a fixed permutation

Let τ ≠ id be a permutation of [n]. Let Fix be the set of e ∈ 𝒯 with τ(e) = e, and φ₁ = |Fix ∩ L|/ℓ, φ₂ = |Fix ∩ 𝒯₂|/|𝒯₂|. Let α(e) = α₁ for e ∈ L and α(e) = α₂ for e ∈ 𝒯₂. The other elements of 𝒯 lie in cycles of τ of length at least 2 (in its action on 𝒯).

**Lemma 6.** For z ∈ {1, 3} and n large,

E_F (1+z)^(I_τ) ≤ (1 + zφ₁)^a (1 + zφ₂)^b exp(z(1 + 2zα₁)Σ₁ + z²Σ₂ + z³Σ₃),

where Σ₁ is the sum of α(e)α(τe) over all e ∉ Fix, Σ₂ is the sum of α(e)α(τe) over all cycles {e, τe} of length 2, and Σ₃ is the sum of α₁α(e)α(τe) over all e ∉ Fix. (Here α₁ ≥ α₂ for large n.)

*Proof.* I_τ is the number of e with e ∈ F and τe ∈ F. So (1+z)^(I_τ) = (1+z)^(|F ∩ Fix|) · Π(1 + z·1[e, τe ∈ F]), the product over e ∉ Fix. Expand the product. Each term is z^|A|·1[W ⊂ F] for a set A of elements e ∉ Fix, where W is the union of all e, τe with e ∈ A, so W ∩ Fix = ∅.

(i) *E_F[(1+z)^(|F∩Fix|) 1[W ⊂ F]] ≤ (1+zφ₁)^a (1+zφ₂)^b Π_{e∈W} α(e).* F₁ and F₂ are independent, so we can look at F₁ alone. Let w = |W ∩ L| ≤ a. P(W ∩ L ⊂ F₁) = (a)_w/(ℓ)_w ≤ α₁^w. Given this event, the other a − w elements of F₁ are a uniform subset of the remaining ℓ − w elements, which contain Fix ∩ L. The number of them in Fix is hypergeometric. By a theorem of Hoeffding [H], for convex functions the expectation for sampling without replacement is at most the one with replacement. So the conditional expectation is at most (1 + zφ')^(a−w) with φ' = φ₁ℓ/(ℓ−w). This is at most (1+zφ₁)^a: by concavity of the logarithm

(a−w)(ln(1+zφ') − ln(1+zφ₁)) ≤ (a−w)·zφ₁w/((ℓ−w)(1+zφ₁)) ≤ w·zφ₁/(1+zφ₁) ≤ w ln(1+zφ₁).

The same holds for F₂.

(ii) So the expectation is at most (1+zφ₁)^a(1+zφ₂)^b times the sum of z^|A| Π_{e∈W}α(e) over all A. This sum is a product over the cycles of τ outside Fix. Consider a cycle e_1,…,e_c, c ≥ 2, and call the pair (e_i, e_{i+1}) the link i. If A does not contain all c links, it consists of disjoint blocks of consecutive links, and different blocks use different elements. A block of j links that begins at e_i has weight z^j α(e_i)α(e_{i+1})⋯α(e_{i+j}) ≤ zα(e_i)α(e_{i+1})(zα₁)^(j−1). If A contains all links, the weight is z^c α(e_1)⋯α(e_c). So the sum for this cycle is at most the exponential of the sum of the weights of all blocks and of the full cycle. The blocks give at most z(1+2zα₁)Σα(e_i)α(e_{i+1}), as zα₁ ≤ 1/2. The full cycle gives z²α(e_1)α(e_2) for c = 2, and for c ≥ 3 at most z³α₁α(e_1)α(e_2). ∎

**Corollary 7.** Let h be the number of fixed points of τ in [n], and let u be the number of points in cycles of length at most κ = max(k,4). So h ≤ u.

(a) |Fix| ≤ C(h,k) + ku^(k−1). If τ ∉ St, then |Fix ∩ L| ≤ u + 1. If τ ∈ St, then |Fix ∩ L| ≤ C(h,2) + u.
(b) If τ ∉ St, the exponential factor in Lemma 6 is 1 + o(1), uniformly.
(c) If τ ∈ St, the exponential factor for z = 1 is at most (1 + o(1)) exp(a²/ℓ + α₁²u²), and for z = 1 and z = 3 it is at most n^C. If τ ∈ St has at most K points that are not fixed, K constant, it is 1 + o(1) for z = 1.

*Proof.* (a) A k-set in Fix is a union of cycles of τ. If it is not a set of fixed points, it is a union of at most k−1 cycles, each of length at most k, and is determined by one point in each of them; this gives at most Σ_{j≤k−1} u^j ≤ ku^(k−1) sets. If τ ∉ St and e ∈ Fix ∩ L, then e contains T₀ ∪ τ(T₀), which has at least k−1 elements. If it has k elements there is at most one such e. Otherwise e has one more point; if T₀ ∪ τ(T₀) is a union of cycles, this point is fixed, and otherwise it is determined, as the image or preimage of a point of T₀ ∪ τ(T₀) that lies outside. So there are at most u+1 sets. If τ ∈ St and e = T₀ ∪ {v,w} ∈ Fix, then τ maps {v,w} to itself, so v, w are both fixed or form a cycle of length 2.

(b) If e and τe are both in L, then e contains T₀ and τ⁻¹(T₀), so there are at most n such e. If exactly one of them is in L there are at most 2ℓ such e. So Σ₁ ≤ nα₁² + 2ℓα₁α₂ + Nα₂² ≤ C(ln n/n + n^(2−k)(ln n)^(3/2) + n^(2−k)(ln n)²) = o(1). Σ₂ ≤ Σ₁ and Σ₃ ≤ Σ₁.

(c) Now τ(L) = L. The elements of 𝒯₂ contribute o(1) as in (b). L contributes at most ℓα₁² = a²/ℓ = O(ln n) to Σ₁, and at most ℓα₁³ = o(1) to α₁Σ₁ and Σ₃. This gives n^C (Σ₂ ≤ Σ₁). If {e, τe} is a cycle of length 2 in L, e = T₀ ∪ {v,w}, then τ² maps {v,w} to itself. So v and w lie in cycles of τ of length 1, 2 or 4. So there are at most u² such cycles and L contributes at most α₁²u² to Σ₂. If at most K points are not fixed, then at most Kn elements of L are not in Fix, and all sums are O(Knα₁²) + o(1) = o(1). ∎

## 4. Proof of Proposition 5

Let τ be a uniformly random permutation and let h, u be as in Corollary 7.

**(I) Permutations with u ≤ n^(1/2).** Here |Fix| ≤ C(n^(k/2) + n^((k−1)/2)), so bφ₂ ≤ C n ln n · n^(−k/2) = o(1).

*τ ∉ St.* aφ₁ ≤ a(n^(1/2)+1)/ℓ = o(1). So Lemma 6 (z = 1) and Corollary 7(b) give E_F 2^(I_τ) ≤ 1 + o(1), uniformly. So these τ contribute o(1) to E_F Y.

*τ ∈ St, u ≤ n^(1/3).* Now aφ₁ ≤ aCn^(2/3)/ℓ = o(1) and α₁²u² = o(1), so E_F 2^(I_τ) ≤ (1+o(1))exp(a²/ℓ), and with z = 3, E_F 4^(I_τ) ≤ n^C. Split according to I₁ ≤ (ln n)² or not. In the first case use (6), in the second θ ≤ 1:

E_F[2^(I_τ) θ(I₁)] ≤ (1+o(1)) exp(a²/ℓ)·(C/x₀) exp(−(x₀−2t)²/2) + 2^(−(ln n)²) E_F 4^(I_τ).

By (1), a²/ℓ − (x₀−2t)²/2 = (x₀−t)² − (x₀−2t)²/2 + o(1) = x₀²/2 − t² + o(1), and exp(x₀²/2) = M. (The two terms with x₀² in the exponent leave exactly ln M: this is why x₀ = (2 ln M)^(1/2) is the right place to truncate.) So the right side is at most CM/x₀ + o(1). The fraction of St in S_n is 1/M. So these τ contribute at most C/x₀ + o(1) = o(1) to E_F Z.

*τ ∈ St, n^(1/3) < u ≤ n^(1/2).* Now aφ₁ ≤ aCn/ℓ ≤ C(ln n)^(1/2), so by Corollary 7(c) E_F 2^(I_τ) ≤ n^C. The probability of u > n^(1/3) is small: τ then has at least r = ⌈n^(1/3)/κ⌉ cycles of length at most κ. The expected number of r-element sets of such cycles is at most (1 + 1/2 + … + 1/κ)^r/r!, which is at most exp(−n^(1/3)) for large n. (Here "large" means very large: for κ = 4 the last inequality holds from about n = 2·10⁹ on. The theorem is asymptotic and nothing is claimed for small n.) So the contribution is o(1).

**(II) Permutations with u > n^(1/2) and h < n^(1/2)/2.** As above, |Fix| ≤ C(n^(k/2) + n^(k−1)) and bφ₂ ≤ C ln n; and aφ₁ ≤ a·C·n/ℓ ≤ C(ln n)^(1/2). So E_F 2^(I_τ) ≤ n^C. Such a τ has at least n^(1/2)/(2κ) cycles of length between 2 and κ, and as above the probability is at most exp(−n^(1/2)) for large n, because r! ≥ (r/e)^r with r ≥ n^(1/2)/(2κ). The contribution to E_F(Y + Z) is o(1), since θ ≤ 1.

**(III) Permutations with h ≥ n^(1/2)/2 and n − h ≥ K.** K is a constant that will be chosen. Let y = h/n. By Corollary 7(a), φ₂ ≤ y^k + C/n and, if τ ∈ St, φ₁ ≤ y² + C/n; if τ ∉ St, φ₁ ≤ C/n. In all cases, by Lemma 6 and Corollary 7,

E_F 2^(I_τ) ≤ n^C exp(a ln(1+y²) + b ln(1+y^k)).

Since a + b = m ≤ log₂ n!, and y² − y^k ≤ (k−2) min(y, 1−y), the exponent is at most

ln n! · log₂(1+y³) + Ca·min(y, 1−y).

The number of permutations with exactly h fixed points is at most n!/h!. So the contribution of a given h to E_F(Y+Z) is at most exp(−Δ), where

Δ = ln h! − ln n!·log₂(1+y³) − Ca·min(y,1−y) − C ln n.

Let ψ(y) = y − log₂(1+y³). It is concave on [0,1], because (log₂(1+y³))'' = (6y − 3y⁴)/((1+y³)² ln 2) ≥ 0, and ψ(0) = ψ(1) = 0, ψ(1/2) = 0.330…. So ψ(y) ≥ 0.66 min(y, 1−y). With ln h! ≥ h ln h − h = y(n ln n − n) + ny ln y and ln n! = n ln n − n + O(ln n) we get

Δ ≥ 0.66 min(y,1−y)(n ln n − n) + ny ln y − Cn(ln n)^(1/2) min(y,1−y) − C ln n.

If y ≤ 1/2, then y ≥ n^(−1/2)/2 gives y ln y ≥ −y((ln n)/2 + 1), so Δ ≥ 0.1·y n ln n − C ln n ≥ cn^(1/2) ln n for large n. If y ≥ 1/2, then y ln y ≥ −(1−y), so Δ ≥ 0.6(n−h) ln n − C ln n for large n. Choose K such that the last expression is at least 0.3(n−h) ln n for n − h ≥ K, and K > 10. Then the sum of exp(−Δ) over all h in this range is o(1).

**(IV) Permutations with 2 ≤ n − h < K.** Let j = n − h. There are at most n^j such permutations for each j. The exponential factor in Lemma 6 is 1 + o(1), by Corollary 7(b),(c). With 1+φ ≤ 2 exp(−(1−φ)/2) we get

E_F 2^(I_τ) ≤ (1+o(1)) 2^m exp(−b(1−φ₂)/2), and 2^m ≤ n!.

Let Q be the set of the j points that are not fixed. A k-set that meets Q and is in Fix contains a whole cycle of length at least 2; there are at most Cn^(k−2) such sets. All other k-sets that meet Q are not in Fix.

*Case 1: k ≥ 4, or τ ∈ St.* The number of k-sets that meet Q is C(n,k) − C(n−j,k) = (kj/n)N(1 − O(1/n)), which has order n^(k−1). Those in L ∖ Fix are at most ℓ ≤ n² in number, and at most jn if τ ∈ St. In both situations this is O(1/n) of the total. So 1 − φ₂ ≥ (kj/n)(1 − O(1/n)) and

b(1−φ₂)/2 ≥ (1−o(1))·(kj/(2 ln 2)) ln n ≥ 2.1·j ln n,

because 3/(2 ln 2) = 2.164…. So the contribution of a given j to E_F(Y+Z) is at most n^j·2n^(−2.1j) = 2n^(−1.1j) = o(1).

*Case 2: k = 3 and τ ∉ St.* Then T₀ = {1} and 1 ∈ Q. The elements of 𝒯₂ are the 3-sets that do not contain 1, and those that meet Q ∖ {1} number C(n−1,3) − C(n−j,3) = (3(j−1)/n)N(1 − O(1/n)). So 1 − φ₂ ≥ (3(j−1)/n)(1 − O(1/n)) and b(1−φ₂)/2 ≥ 2.1(j−1) ln n. There are at most Kn^(j−1) such permutations, because 1 ∈ Q. So the contribution of a given j is at most 2Kn^(j−1)n^(−2.1(j−1)) = o(1), as j ≥ 2.

(I)–(IV) cover all τ ≠ id. This proves Proposition 5, and Theorem 1. ∎

## References

* [BC] D. Bradač, M. Christoph, Unique subgraphs are rare, Proc. Amer. Math. Soc. 153 (2025) 4585–4593, arXiv:2410.16233.
* [BHJ] A. D. Barbour, L. Holst, S. Janson, Poisson Approximation, Oxford 1992, Chapter 2 (book not opened for this note; the case that is used is proved above).
* [FKS] J. Fox, M. Kwan, L. Sauermann, Combinatorial anti-concentration inequalities, with applications, arXiv:1905.12142 (not opened for this note; quoted from [T]).
* [H] W. Hoeffding, Probability inequalities for sums of bounded random variables, J. Amer. Statist. Assoc. 58 (1963) 13–30, Theorem 4.
* [SWX] X. Shu, Z. Wu, Y. Xue, Abundance of unique subhypergraphs, arXiv:2606.02546.
* [T] ToskElCalcetin, HypergraphUpperBound, github.com/ToskElCalcetin/erdos-lean, problems/Erdos426; submission 8gyk32.
