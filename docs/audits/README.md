# Finite-grid qualification · 12 December 2026

The [8 December report](../../ROOT-AUDIT-20261208.md) and [9 December observations](2026-12-09-github-evidence.json) describe an earlier documentary version. [Main at 6674c05](https://github.com/Chaloux666/SIGMA-FRACTAL/commit/6674c0524420cca4620a8714f4d0920a2fb3410c) includes the executable carpet and reuses its measured box counts. [Reference CI](https://github.com/Chaloux666/SIGMA-FRACTAL/actions/runs/48892437774) and [documentation CI](https://github.com/Chaloux666/SIGMA-FRACTAL/actions/runs/48892437680) passed on that commit.

Run `python -m src.sigma_fractal --depth 6 --json` at the supported maximum. The grid has side 729 and 262,144 occupied cells. At every aligned scale the measured count should match the exact count. At depth zero the fitted slope is undefined. A finite fit alone does not establish an asymptotic dimension.

## Verification checkpoint · 2026-12-19

[PR #9](https://github.com/Chaloux666/SIGMA-FRACTAL/pull/9) aligned the workflow versions and was merged; [the overlapping dependency PR #10](https://github.com/Chaloux666/SIGMA-FRACTAL/pull/10) was closed without a separate merge. Neither changes the mathematics. The independent recursive comparison is bounded to depth 5; the supported depth-6 case checks the exact occupied count and the aligned box sizes. At depth 0, report no fitted slope rather than a numeric dimension. Record which of those checks ran when quoting a result.
