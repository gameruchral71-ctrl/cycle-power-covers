# Equivalence covers of powers of cycles, k = 2^m − 1

[![checks](https://github.com/gameruchral71-ctrl/cycle-power-covers/actions/workflows/checks.yml/badge.svg)](https://github.com/gameruchral71-ctrl/cycle-power-covers/actions/workflows/checks.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Problem: Yang, arXiv:2610.15635 (11 Oct 2026). It leaves eq(C_n^k) undecided between m+1 and m+2 when k+1 = 2^m and n is even but not divisible by k+1.

Result (this repository): for k = 3 and k = 7 and every n ≥ 2k+2, eq(C_n^k) = m+1 if (k+1) | n, and m+2 otherwise. A weight lemma valid for all m gives the structure of optimal covers. The general case is a conjecture.

Proposed by Uchral Nyam-Osor; mathematics and computations by Claude (AI). Not peer reviewed.

## Rerunning the checks

You need Python 3.10 or newer.

```bash
git clone https://github.com/gameruchral71-ctrl/cycle-power-covers && cd cycle-power-covers
python3 verify_witness.py                          # stored covers; standard library only, seconds
pip install -r requirements.txt pytest
python3 -m pytest                                  # all fast tests, seconds
python3 satscan.py 2 24 8                          # transfer graph for k = 3, seconds
python3 satscan.py 3 48 20                         # transfer graph for k = 7, about a minute
```

`verify_witness.py` checks every stored cover from scratch, without a SAT solver: the right number
of layers, each layer a disjoint union of cliques, every edge covered, and no `n` missing in
8..163 (k = 3) or 16..440 (k = 7). GitHub Actions runs all of this on every pull request and every
push to `main`.

## Files

| file | role |
|---|---|
| `paper/main.pdf`, `paper/main.tex` | the readable write-up |
| `tight.py` | weights and tight sets |
| `satscan.py` | transfer graph via SAT: `satscan.py m P c` |
| `layerscan.py`, `c/layerscan.cpp` + `scc.py` | direct window enumeration, feasible for k = 3 only |
| `eqsat.py`, `upper.py` | SAT covers: `eqsat.py k nmax`, `upper.py k nmin nmax` |
| `verify_witness.py`, `witness.tar.gz` | the certificates and their independent checker |
| `tests/` | fast tests, including inputs that must be rejected |
| `logs/` | output of our own runs |
| `EVERY_K_NOTES.md`, `relaxed.py`, `relaxed_lib.py`, `reduce_test.py` | notes and scripts toward a proof for every k (unfinished) |
| `dual.py`, `frac.py`, `localscan.py`, `structure.py`, `classtypes.py`, `show.py`, `invariant.py`, `local4.py`, `run7.py` | older exploration scripts |

The archive also holds 25 covers for k = 15 from a run that did not finish. No claim rests on them.

## Licence

Code in this repository is released under the [MIT License](LICENSE). To cite it, see
[CITATION.cff](CITATION.cff). Bug reports are welcome as GitHub issues.
