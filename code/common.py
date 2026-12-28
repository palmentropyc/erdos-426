"""Shared helpers. Points are 0..n-1, the set T0 is {0,...,k-3}. A family of k-sets is a bit mask."""
import sys
from itertools import combinations


class Failure(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Failure(msg)


def main(name, body, controls=()):
    args = sys.argv[1:]
    mode = args[0] if args else ""
    if len(args) > 1 or (mode and mode not in controls):
        print("usage: %s.py [%s]" % (name, " | ".join(controls)))
        sys.exit(2)
    try:
        body(mode)
    except Failure as e:
        print("FAILED: %s" % e)
        sys.exit(1)
    print("OK %s" % name)


def ksets(n, k):
    """List of the k-sets as sorted tuples; those that contain T0 come first."""
    t0 = set(range(k - 2))
    all_ = list(combinations(range(n), k))
    first = [e for e in all_ if t0 <= set(e)]
    second = [e for e in all_ if not t0 <= set(e)]
    return first + second, len(first)


def action(tau, sets):
    """The permutation of the indices of the k-sets that tau induces."""
    index = {e: i for i, e in enumerate(sets)}
    return [index[tuple(sorted(tau[x] for x in e))] for e in sets]


def image(mask, act):
    out = 0
    i = 0
    while mask:
        if mask & 1:
            out |= 1 << act[i]
        mask >>= 1
        i += 1
    return out


def cycles(perm):
    seen = [False] * len(perm)
    out = []
    for i in range(len(perm)):
        if not seen[i]:
            c = []
            j = i
            while not seen[j]:
                seen[j] = True
                c.append(j)
                j = perm[j]
            out.append(c)
    return out


def marked_type(tau, q):
    """Complete invariant of tau up to conjugation by permutations that fix 0..q-1."""
    key = []
    for c in cycles(tau):
        w = [x if x < q else -1 for x in c]
        key.append(min(tuple(w[i:] + w[:i]) for i in range(len(w))))
    return tuple(sorted(key))
