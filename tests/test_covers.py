"""Fast tests, including controls that must fail. Run `python3 -m pytest` from the repository root."""
import os, subprocess, sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from eqsat import solve
from tight import tight_sets
from verify_witness import check, layers_needed


def run(*args):
    r = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout


def test_stored_certificates():
    assert 'CERTIFICATE CHECK PASSED' in run('verify_witness.py')


def test_number_of_tight_sets():
    assert [len(tight_sets(m)) for m in (2, 3, 4)] == [4, 36, 1764]


@pytest.mark.parametrize('n', range(8, 25))
def test_k3_exact_value(n):
    t = layers_needed(n, 3)
    sat, layers = solve(n, 3, t)
    assert sat and check(n, 3, layers, t)
    assert not solve(n, 3, t - 1)[0]


def test_checker_rejects_bad_covers():
    t = layers_needed(9, 3)
    good = [set(L) for L in solve(9, 3, t)[1]]
    assert check(9, 3, good, t)
    assert not check(9, 3, good, t - 1)                             # wrong number of layers
    used = [e for e in good[0] if not any(e in L for L in good[1:])]
    assert not check(9, 3, [good[0] - set(used)] + good[1:], t)     # an edge is left uncovered
    assert not check(9, 3, [good[0] | {(0, 4)}] + good[1:], t)      # (0, 4) is not an edge of C_9^3
    path = {(0, 1), (1, 2)}                                         # a path is not a union of cliques
    assert not check(9, 3, good[:-1] + [path], t)


def test_transfer_graph_k3():
    out = run('satscan.py', '2', '24', '8')
    assert 'states found 12 ' in out and 'cyclic SCCs by period: {4: 3}' in out
    assert 'valid windows 150' in run('layerscan.py', '2')
