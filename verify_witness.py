"""Check the stored covers without any SAT solver (Python standard library only).

For each certificate witness/k<k>_n<n>.json, read from witness.tar.gz, this checks that
  * the number of layers is m+1 if (k+1) | n and m+2 otherwise, where k+1 = 2^m;
  * every listed pair is an edge of C_n^k;
  * every layer is a vertex-disjoint union of cliques;
  * every edge of C_n^k is covered.
It also checks that no n is missing in the ranges the paper uses: 8..163 for k = 3 and
16..440 for k = 7. The k = 15 certificates are a partial, unfinished run and are only checked
one by one.

Usage: python3 verify_witness.py [archive]
"""
import json, os, re, sys, tarfile

RANGES = {3: (8, 163), 7: (16, 440)}


def cycle_power_edges(n, k):
    return {tuple(sorted((v, (v + d) % n))) for v in range(n) for d in range(1, k + 1)}


def is_clique_union(layer):
    """True if the edges in `layer` form a vertex-disjoint union of cliques, i.e. any two
    adjacent vertices have the same closed neighbourhood."""
    nb = {}
    for u, v in layer:
        nb.setdefault(u, {u}).add(v)
        nb.setdefault(v, {v}).add(u)
    return all(nb[u] == nb[v] for u, v in layer)


def check(n, k, layers, t):
    """True if `layers` is a cover of C_n^k by exactly t equivalence layers."""
    E = cycle_power_edges(n, k)
    layers = [{tuple(sorted(e)) for e in L} for L in layers]
    return (n >= 2 * k + 2 and len(layers) == t
            and all(L <= E and is_clique_union(L) for L in layers)
            and set().union(*layers) == E)


def layers_needed(n, k):
    m = (k + 1).bit_length() - 1
    return m + 1 if n % (k + 1) == 0 else m + 2


def main(path):
    seen, bad = {}, []
    with tarfile.open(path) as tar:
        for member in tar:
            g = re.fullmatch(r'witness/k(\d+)_n(\d+)\.json', member.name)
            if not g:
                continue
            k, n = int(g[1]), int(g[2])
            seen.setdefault(k, set()).add(n)
            if not check(n, k, json.load(tar.extractfile(member)), layers_needed(n, k)):
                bad.append((k, n))
    for k in sorted(seen):
        note = ''
        if k in RANGES:
            lo, hi = RANGES[k]
            missing = sorted(set(range(lo, hi + 1)) - seen[k])
            bad += [(k, n) for n in missing]
            note = ', every n in %d..%d present' % (lo, hi) if not missing else ', MISSING n = %s' % missing
        print('k = %d: %d certificates%s' % (k, len(seen[k]), note))
    for k in set(RANGES) - set(seen):
        bad.append((k, None))
    print('CERTIFICATE CHECK', 'FAILED at (k, n) = %s' % bad if bad else 'PASSED')
    return 1 if bad else 0


if __name__ == '__main__':
    default = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'witness.tar.gz')
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else default))
