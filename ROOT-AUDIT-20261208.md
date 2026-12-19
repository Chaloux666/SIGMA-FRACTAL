# ROOT SIGNATURE — evidence snapshot 2026-12-08

Attribution: Michael Chaloux Stark / CSU–Ω Research Lab.

Scope: GitHub metadata and selected CI job summaries observed on 2026-12-08, before this audit branch. Base commit: `a9a113729bb92565ac867499fb9ebe9e127a501f`. The branch API reported main as unprotected. This is a documentary audit receipt, not a cryptographic signature, a fresh local code execution, an independent review, or a release approval.

## Observed evidence
- Main is documentary; executable reference is proposed in draft PR #3, head 5a8d3793f3851a615eeb36cdf926ebc129385219.
- [Run 48191287550](https://github.com/Chaloux666/SIGMA-FRACTAL/actions/runs/48191287550) passed unit-test discovery and the depth-5 JSON CLI invocation. Documentation runs on the same head also succeeded. Review list for #3 was empty.
- Open PRs at capture: #3 and #4. No releases returned. No general license grant declared by README.

## Acceptance gates
Review exact arithmetic and finite-depth box-counting limitations; distinguish estimated dimension from proof of asymptotic dimension. Compare against analytically tractable reference geometries and enforce depth, node and memory bounds. Independently review documentation changes in #4; do not present code from #3 as already on main. Qualify licensing before distribution.

## Review policy
Do not merge based only on a green status. Require an exact-head review, relevant CI for the proposed commit, dependency and rights checks, and a reproducible evidence record. Preserve historical failures. This receipt makes no new scientific proof claim and changes no runtime code or license.
