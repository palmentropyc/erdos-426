"""Sections 1 and 2 on small cases, with the definitions and by complete enumeration.
 (A) n=6, k=3: the reduction. X(R) for all 2^20 sets R; E X = n!/2^m; 40 random G with exactly one
     embedding, for each F, are checked to be unique subhypergraphs without automorphisms.
 (B) n=5, k=3: the first moment and the identities (3), (4), exact rational arithmetic, all 2^10 sets R_a.
 (C) n=5, k=3: the inequality of Lemma 2 (with and without the factor min(1,1/Lambda)) for all sets R_a."""
import random
from fractions import Fraction as Q
from itertools import permutations
from math import comb, exp, factorial
from common import need, main, ksets, action, image


def part_a(mode):
    n, k = 6, 3
    sets, l = ksets(n, k)
    N = len(sets)
    acts = [action(t, sets) for t in permutations(range(n))]
    rng = random.Random(1)
    done = 0
    while done < 2:
        a, b = ((4, 5), (3, 6))[done]
        F = sum(1 << i for i in rng.sample(range(l), a) + rng.sample(range(l, N), b))
        imgs = {}
        for act in acts:
            g = image(F, act)
            imgs[g] = imgs.get(g, 0) + 1
        if len(imgs) != factorial(n):
            continue  # F has a non-trivial automorphism; then X is never 1
        X = [0] * (1 << N)
        for g, c in imgs.items():
            X[g] = c
        for i in range(N):
            bit = 1 << i
            for start in range(bit, 1 << N, 2 * bit):
                lo = X[start - bit:start]
                hi = X[start:start + bit]
                X[start:start + bit] = [x + y for x, y in zip(lo, hi)]
        m = a + b
        need(Q(sum(X), 1 << N) == Q(factorial(n), 1 << m), "E X = n!/2^m")
        full = (1 << N) - 1
        H = full ^ F
        ones = [R for R in range(1 << N) if X[R] == 1]
        need(len(ones) % factorial(n) == 0, "the labelled G with one embedding are not a union of classes of size n!")
        for R in rng.sample(ones, 40):
            G = full ^ R
            im = [image(G, act) for act in acts]
            need(im.count(G) == 1, "a G with exactly one embedding has an automorphism")
            need(len({g for g in im if g & ~H == 0}) == 1, "G is not a unique subhypergraph")
            need(sum(1 for g in im if g & ~H == 0) == 1, "number of embeddings")
        print("(A) n=6 k=3 a=%d b=%d: mean %.4f, P(X=1) = %d/2^20 = %.4f, at least %d unique subhypergraphs"
              % (a, b, factorial(n) / 2 ** m, len(ones), len(ones) / 2 ** 20, len(ones) // factorial(n)))
        done += 1


def binom_le(nn, p, t):
    return sum((comb(nn, j) * p ** j * (1 - p) ** (nn - j) for j in range(0, min(nn, t) + 1)), Q(0)) if t >= 0 else Q(0)


def part_b(mode):
    n, k = 5, 3
    sets, l = ksets(n, k)
    N = len(sets)
    perms = list(permutations(range(n)))
    acts = [action(t, sets) for t in perms]
    ident = perms.index(tuple(range(n)))
    link = [sum(1 << i for i, e in enumerate(sets) if x in e) for x in range(n)]
    inv = []
    where = {t: i for i, t in enumerate(perms)}
    for t in perms:
        s = [0] * n
        for x in range(n):
            s[t[x]] = x
        inv.append(tuple(s))
    p = Q(3, 5)
    d = 1 - 1 / (2 * p)
    for F1, F2, D in (((0, 1), (6,), 4), ((0, 3, 4), (7, 8), 4), ((0, 1, 2), (6, 9), 5), ((1, 2), (6, 8, 9), 3)):
        a, b = len(F1), len(F2)
        m = a + b
        F = sum(1 << i for i in F1 + F2)
        F1m = sum(1 << i for i in F1)
        im = [image(F, act) for act in acts]
        ov = [bin(F & im[t]).count("1") for t in range(len(perms))]
        lam = Q(factorial(n), 2 ** m)
        w = [p ** bin(R).count("1") * (1 - p) ** (N - bin(R).count("1")) for R in range(1 << N)]
        deg = [[bin(R & link[x]).count("1") for x in range(n)] for R in range(1 << N)]
        e1 = e2 = ev = Q(0)
        for R in range(1 << N):
            C = [i for i in range(len(perms)) if im[i] & ~R == 0 and deg[R][perms[i][0]] <= D]
            if not C:
                continue
            L = len(C) * (1 - d) ** m
            hist = {}
            for i in C:
                for j in C:
                    if i != j:
                        o = bin(im[i] & im[j]).count("1")
                        hist[o] = hist.get(o, 0) + 1
            V = sum(c * (1 - d) ** (2 * m) * ((1 - d) ** (-o) - 1) for o, c in hist.items())
            e1 += w[R] * L
            e2 += w[R] * L * L
            ev += w[R] * V
        need(e1 == lam * binom_le(l - a, p, D - a), "first moment")
        s3 = s4 = Q(0)
        for t in range(len(perms)):
            if t == ident:
                continue
            I = ov[t]
            if perms[t][0] == 0:
                i1 = bin(F1m & image(F1m, acts[t])).count("1")
                if mode == "control-overlap":
                    i1 = 0
                g = binom_le(l - 2 * a + i1, p, D - 2 * a + i1)
            else:
                U = F | im[t]
                g = sum((w[R] for R in range(1 << N) if U & ~R == 0 and deg[R][0] <= D and deg[R][perms[t][0]] <= D), Q(0)) \
                    / p ** bin(U).count("1")
            s3 += p ** (-I) * g
            s4 += (2 ** I - p ** (-I)) * g
        nf = factorial(n)
        need(e2 == e1 * (1 - d) ** m + lam ** 2 / nf * s3, "identity (3)")
        need(ev == lam ** 2 / nf * s4, "identity (4)")
        print("(B) n=5 k=3 a=%d b=%d D=%d: E L' = %s, (3) and (4) hold exactly" % (a, b, D, e1))


def part_c(mode):
    n, k = 5, 3
    sets, l = ksets(n, k)
    N = len(sets)
    acts = [action(t, sets) for t in permutations(range(n))]
    useful = 0
    for F1, F2 in (((0, 1), (6,)), ((0, 3, 4), (7, 8))):
        F = sum(1 << i for i in F1 + F2)
        m = len(F1) + len(F2)
        im = [image(F, act) for act in acts]
        X = [sum(1 for g in im if g & ~R == 0) for R in range(1 << N)]
        for d in (0.3, 0.6, 0.8, 0.9):
            for R in range(1 << N):
                if X[R] == 0:
                    continue
                C = [g for g in im if g & ~R == 0]
                L = len(C) * (1 - d) ** m
                V = 0.0
                for i, g in enumerate(C):
                    for j, h in enumerate(C):
                        if i != j:
                            V += (1 - d) ** (2 * m) * ((1 - d) ** (-bin(g & h).count("1")) - 1)
                dist = {}
                r = bin(R).count("1")
                S = R
                while True:
                    s = bin(S).count("1")
                    dist[X[S]] = dist.get(X[S], 0.0) + (1 - d) ** s * d ** (r - s)
                    if S == 0:
                        break
                    S = (S - 1) & R
                top = max(dist)
                po = exp(-L)
                tv = 0.0
                acc = 0.0
                for x in range(top + 1):
                    tv += max(0.0, dist.get(x, 0.0) - po)
                    acc += po
                    po *= L / (x + 1)
                bd = min(1.0, 1 / L) * (V + L * (1 - d) ** m)
                if mode == "control-variance":
                    bd = min(1.0, 1 / L) * L * (1 - d) ** m
                need(tv <= bd * (1 + 1e-9), "Lemma 2: the distance is larger than the bound")
                if bd < 1:
                    useful += 1
    print("(C) n=5 k=3: Lemma 2 holds in all cases; the bound is below 1 in %d of them" % useful)


def body(mode):
    if mode in ("", "control-overlap"):
        part_b(mode)
    if mode in ("", "control-variance"):
        part_c(mode)
    if mode == "":
        part_a(mode)


main("check_moments", body, ("control-overlap", "control-variance"))
