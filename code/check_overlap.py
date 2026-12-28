"""Section 3: Lemma 6 (exact enumeration of all F1, F2 against the bound) and the counts of Corollary 7(a).
Also the bound for the expected number of r-sets of short cycles that is used in Section 4 (I) and (II)."""
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, exp, factorial
from common import need, main, ksets, action, image, cycles, marked_type


def reps(n, q):
    seen = {}
    for tau in permutations(range(n)):
        seen.setdefault(marked_type(tau, q), tau)
    return list(seen.values())


def bound(act, l, N, a, b, z, mode):
    al = [a / l] * l + [b / (N - l)] * (N - l)
    a1 = a / l
    fix1 = sum(1 for i in range(l) if act[i] == i)
    fix2 = sum(1 for i in range(l, N) if act[i] == i)
    s1 = s2 = s3 = 0.0
    for i in range(N):
        j = act[i]
        if j != i:
            s1 += al[i] * al[j]
            s3 += a1 * al[i] * al[j]
            if act[j] == i and i < j:
                s2 += al[i] * al[j]
    ex = z * (1 + 2 * z * a1) * s1 + z * z * s2 + z ** 3 * s3
    if mode == "control-only-moved":
        fix1 = fix2 = 0
    if mode == "control-half-links":
        ex = z * s1 / 2
    return (1 + z * fix1 / l) ** a * (1 + z * fix2 / (N - l)) ** b * exp(ex)


def lemma6(n, k, pairs, mode):
    q = k - 2
    sets, l = ksets(n, k)
    N = len(sets)
    cases = 0
    tight = 0.0
    taus = [t for t in reps(n, q) if t != tuple(range(n))]
    for a, b in pairs:
        need(a * (N - l) >= b * l, "alpha_1 < alpha_2 in the test")
        m1 = [sum(1 << i for i in c) for c in combinations(range(l), a)]
        m2 = [sum(1 << i for i in c) for c in combinations(range(l, N), b)]
        for tau in taus:
            act = action(tau, sets)
            i1 = [(f, image(f, act)) for f in m1]
            i2 = [(f, image(f, act)) for f in m2]
            hist = {}
            for f, tf in i1:
                for g, tg in i2:
                    i = bin((f | g) & (tf | tg)).count("1")
                    hist[i] = hist.get(i, 0) + 1
            for z in (1, 3):
                if z * a > l / 2:
                    continue
                mean = sum(c * (1 + z) ** i for i, c in hist.items()) / (len(m1) * len(m2))
                bd = bound(act, l, N, a, b, z, mode)
                need(mean <= bd * (1 + 1e-12), "Lemma 6: the mean is larger than the bound")
                tight = max(tight, mean / bd)
                cases += 1
    print("Lemma 6: n=%d k=%d, %d permutations up to conjugation, %d cases, largest mean/bound %.4f"
          % (n, k, len(taus), cases, tight))


def corollary7(n, k, mode):
    q = k - 2
    sets, l = ksets(n, k)
    kappa = max(k, 4)
    t0 = set(range(q))
    count = 0
    for tau in reps(n, q):
        if tau == tuple(range(n)):
            continue
        act = action(tau, sets)
        cy = cycles(tau)
        h = sum(1 for c in cy if len(c) == 1)
        u = sum(len(c) for c in cy if len(c) <= kappa)
        fix = sum(1 for i in range(len(sets)) if act[i] == i)
        fixl = sum(1 for i in range(l) if act[i] == i)
        need(fix <= comb(h, k) + k * u ** (k - 1), "Corollary 7(a): |Fix|")
        st = {tau[x] for x in t0} == t0
        if st and mode != "control-stabiliser":
            need(fixl <= comb(h, 2) + u, "Corollary 7(a): |Fix in L|, stabiliser")
            two = sum(1 for i in range(l) if act[i] != i and act[act[i]] == i) // 2
            need(two <= u * u, "Corollary 7(c): 2-cycles in L")
            need(all(act[i] < l for i in range(l)), "tau does not preserve L")
        else:
            need(fixl <= u + 1, "Corollary 7(a): |Fix in L|, not in the stabiliser")
            if not st:
                both = sum(1 for i in range(l) if act[i] < l)
                need(both <= n, "Corollary 7(b): e and tau e in L")
        count += 1
    print("Corollary 7: n=%d k=%d, %d permutations up to conjugation" % (n, k, count))


def short_cycles(n, kappa):
    """E(number of r-sets of cycles of length <= kappa) <= H^r / r!"""
    harm = sum(Fraction(1, j) for j in range(1, kappa + 1))
    tot = {}
    for tau in permutations(range(n)):
        c = sum(1 for x in cycles(tau) if len(x) <= kappa)
        tot[c] = tot.get(c, 0) + 1
    for r in range(1, n + 1):
        mean = Fraction(sum(comb(c, r) * w for c, w in tot.items()), factorial(n))
        need(mean <= harm ** r / factorial(r), "number of r-sets of short cycles")
    print("short cycles: n=%d kappa=%d" % (n, kappa))


def body(mode):
    lemma6(5, 3, [(a, b) for a in range(1, 4) for b in range(0, a + 1) if a * 4 >= b * 6], mode)
    lemma6(6, 3, [(1, 1), (2, 1), (2, 2), (3, 2), (3, 3), (4, 2)], mode)
    lemma6(6, 4, [(1, 1), (2, 2), (3, 2), (3, 3)], mode)
    lemma6(7, 4, [(1, 2), (2, 1), (2, 2), (3, 1)], mode)
    for n, k in ((5, 3), (6, 3), (7, 3), (8, 3), (6, 4), (7, 4), (8, 4), (7, 5), (8, 5)):
        corollary7(n, k, mode)
    short_cycles(6, 4)
    short_cycles(7, 4)
    short_cycles(7, 5)


main("check_overlap", body, ("control-only-moved", "control-half-links", "control-stabiliser"))
