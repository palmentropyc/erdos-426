"""Sections 2 and 4: the numerical constants, the cancellation in Section 4 (I), Lemma 4 on examples, and a table of the
truncated mean E L' and of the main term of the stabiliser for k = 3. The table is an illustration, not part of the proof."""
import random
from fractions import Fraction as Q
from math import ceil, comb, erf, exp, floor, lgamma, log, log2, sqrt
from common import need, main


def Phi(x):
    return (1 + erf(x / sqrt(2))) / 2


def quantile(v):
    lo, hi = -5.0, 5.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if Phi(mid) < v:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def tail(nn, p, t):
    """P(B <= t) and P(B > t) for a binomial variable, summed from t outwards."""
    if t < 0:
        return 0.0, 1.0
    if t >= nn:
        return 1.0, 0.0
    pm = exp(lgamma(nn + 1) - lgamma(t + 1) - lgamma(nn - t + 1) + t * log(p) + (nn - t) * log(1 - p))
    low, x, j = 0.0, pm, t
    while j >= 0 and x > pm * 1e-17:
        low += x
        x *= j * (1 - p) / ((nn - j + 1) * p)
        j -= 1
    if low > 0.5:                      # sum the other side
        up, x, j = 0.0, pm, t
        while j < nn and (x > pm * 1e-17 or j == t):
            x *= (nn - j) * p / ((j + 1) * (1 - p))
            j += 1
            up += x
        return 1 - up, up
    # x may first increase when t is above the mean; low is then still complete because the loop stops far below pm
    return low, 1 - low


def constants():
    psi = lambda y: y - log2(1 + y ** 3)
    need(2 * psi(0.5) > 0.66, "psi(1/2)")
    for i in range(1, 4000):
        y = i / 4000
        need(psi(y) >= 0.66 * min(y, 1 - y) - 1e-12, "psi")
        need(6 * y - 3 * y ** 4 >= 0, "convexity")
        need(y * log(y) >= -(1 - y), "y ln y")
        for k in range(3, 9):
            need(y ** 2 - y ** k <= (k - 2) * min(y, 1 - y) + 1e-12, "y^2 - y^k")
        need(1 + y <= 2 * exp(-(1 - y) / 2) + 1e-12, "1 + phi")
    need(3 / (2 * log(2)) > 2.16, "3/(2 ln 2)")
    rng = random.Random(2)
    for _ in range(100):
        x, t = Q(rng.randint(1, 99), 7), Q(-rng.randint(0, 99), 100)
        need((x - t) ** 2 - (x - 2 * t) ** 2 / 2 == x * x / 2 - t * t, "cancellation")
    print("constants: psi(1/2) = %.4f, 3/(2 ln 2) = %.4f, the exponent is x0^2/2 - t^2" % (psi(0.5), 3 / (2 * log(2))))


def lemma4():
    worst = 0.0
    for nn in (1000, 10000, 100000):
        for p in (0.5, 0.55, 0.6):
            s = sqrt(nn * p * (1 - p))
            x = 1.0
            while x <= 2 * nn ** 0.125:
                up = tail(nn, p, ceil(nn * p + x * s) - 1)[1]
                lo = tail(nn, p, floor(nn * p - x * s))[0]
                worst = max(worst, up * x * exp(x * x / 2), lo * x * exp(x * x / 2))
                x += 0.25
    need(worst < 0.6, "Lemma 4 on the examples")
    print("Lemma 4: on the examples C = %.3f is enough" % worst)


def table(mode):
    print("k = 3:      n   lambda       t       a    E L'   n*P(deg > D)   stabiliser term   (times x0)")
    k = 3
    for n in (100, 300, 1000, 3000, 10000, 30000, 100000):
        l = (n - 1) * (n - 2) // 2
        M = n
        logfact = lgamma(n + 1)
        m = floor(logfact / log(2)) - 1
        lam = exp(logfact - m * log(2))
        d = n ** -0.5
        p = 1 / (2 * (1 - d))
        s = sqrt(l * p * (1 - p))
        x0 = sqrt(2 * log(M))
        t = quantile(1 / lam)
        if mode == "control-no-tuning":
            t = 0.0
        a = int((x0 - t) * s / (1 - p))
        D = floor(p * l + x0 * s)
        mean = lam * tail(l - a, p, D - a)[0]
        over = M * tail(l, p, D)[1]
        # I_1 is close to a binomial variable with parameters a, a/l
        z = 0.0
        w = (1 - a / l) ** a
        for i in range(0, 200):
            z += w * 2.0 ** i * tail(l - 2 * a + i, p, D - 2 * a + i)[0]
            w *= (a - i) * (a / l) / ((i + 1) * (1 - a / l))
        z /= M
        print("       %8d  %7.4f  %6.3f  %7d  %6.4f  %9.4f  %12.4f  %14.4f" % (n, lam, t, a, mean, over, z, z * x0))
        if n >= 1000:
            need(abs(mean - 1) < 0.02, "the truncated mean is not close to 1")
            need(z * x0 < 1.5, "the stabiliser term is larger than expected")


def body(mode):
    if mode == "":
        constants()
        lemma4()
    table(mode)


main("check_constants", body, ("control-no-tuning",))
