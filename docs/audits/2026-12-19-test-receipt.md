# SIGMA-FRACTAL — receipts and replay · 2026-12-19

- PR #5 head `f64c17b0c2160e2e290a6fb5a67765fde309095d`: [docs 50537325684](https://github.com/Chaloux666/SIGMA-FRACTAL/actions/runs/50537325684) and [reference 50537325698](https://github.com/Chaloux666/SIGMA-FRACTAL/actions/runs/50537325698) passed against its recorded base. Do not transfer these receipts to a later base with a changed workflow.
- MIT candidate `b59ca27fa849c8d6ac4e2e9ab4404d56559e2092`: 10 finite-reference tests and nine documentation tests passed locally. The tracked-link checker reported zero errors after LICENSE was tracked.

```sh
python -B -m unittest discover -s tests -v
python -B -m unittest discover -s tools -v
python -B tools/check_docs.py
python -B -m src.sigma_fractal --depth 6 --json
```

The independent recursive set comparison covers depths 0–5. Depth 6 is supported for the exact occupied count and aligned box scales; depth zero has no fitted slope. This is a finite Sierpiński reference, not a qualification of the separate SIGMA angular-walk model.
