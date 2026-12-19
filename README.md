# SIGMA-FRACTAL · Geometric Research

![SIGMA-FRACTAL — Tapis de Sierpiński · grille entière](assets/research-cover.svg)

[Reproduire](#reproduce) · [Reçu de qualification](docs/audits/2026-12-19-test-receipt.md) · [Licence MIT](LICENSE)

**Executable bounded reference: exact Sierpiński-carpet construction on an integer 3-adic grid.**

This repository started as historical documentation. The new reference implementation gives the project one explicit, falsifiable fractal mechanism without transferring claims from unrelated historical systems.

## What is implemented

`src/sigma_fractal.py` constructs the finite depth-`d` Sierpiński carpet. At each ternary digit position, a cell is removed when both coordinate digits equal 1. Therefore the depth-`d` construction has exactly `8^d` occupied cells in a `3^d × 3^d` grid.

For aligned box scales `epsilon = 3^-k`, the construction has exactly `N(epsilon)=8^k` boxes, giving the reference dimension

`log(8) / log(3) ≈ 1.8927892607`.

This is an exact property of this reference construction. It does not establish a fractal dimension for SIGMA's separate angular random walk, nor any quantum, sentient, cosmological or cognitive property.

## Reproduce

```bash
python -m unittest discover -s tests -v
python -m src.sigma_fractal --depth 5 --json
```

Depth is deliberately bounded to 0–6. The implementation uses only the Python standard library.

## Qualification

The tests verify exact cardinality, grid bounds, central-hole removal, exact multiscale box counts, the analytical dimension, summary consistency, and invalid-input rejection.

## Publication status

Experimental public reference. The original SIGMA-FRACTAL implementation is licensed under [MIT](LICENSE). Third-party material keeps its original terms; no release is implied.

## Independent finite-grid qualification

The measured counts now come from occupied cells at every aligned scale rather than evaluating the analytic formula directly. An independent recursive constructor checks exact sets through depth 5. At depth zero no slope is identifiable; the estimate is null. This is a known Sierpiński carpet reference, not an original mathematical discovery or a dimension estimate of SIGMA random walks.

## Reproduction receipt

The candidate commit `a708bb6ab8c392d61640dafdd0dd2ad002cc423a` passed [reference qualification run 48139989447](https://github.com/Chaloux666/SIGMA-FRACTAL/actions/runs/48139989447) and [documentation run 48139989267](https://github.com/Chaloux666/SIGMA-FRACTAL/actions/runs/48139989267). Reproduce from that commit or replay tests on any later revision. Scope: finite aligned Sierpiński grids, independent recursive construction and bounded depth. No claim about the separate angular random walk or physical systems. Release remains contingent on review and explicit licensing.

The optimized finite-grid summary was qualified on main at `6bc891199f293ab956cafe29e51b3cfb7580006e` by the [reference run](https://github.com/Chaloux666/SIGMA-FRACTAL/actions/runs/48840632162) and the [documentation run](https://github.com/Chaloux666/SIGMA-FRACTAL/actions/runs/48840632028).
