# Finite stationary flux sweep: final numerical record

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.

All 24 preplanned parameter combinations were attempted. Point-mass LPs completed at every combination. The specified entropy-ascent procedure completed at 23 combinations; the last combination, N=512, sigma=1.5, contrast=16, retained three successful seed solves and then reached the 90-second limit of its next LP. No additional parameter cases or retries were added.

## What the numbers establish

The state space is the finite cycle Z/NZ. Every nonzero jump offset has a positive periodized-stable reference weight; the weights are evaluated by the recorded 20-point quadrature and symmetrized. A separate state-dependent coefficient is allowed on each dyadic distance band. The point objective is a linear program, and HiGHS reported an optimal floating-point solution for all 24 point objectives. These are solver-optimal diagnostics, not rational or interval-certified optimum bounds.

Entropy ascent maximizes successive linearizations of a convex function. Its best values are feasible numerical lower diagnostics for the entropy maximum, with the residual tolerances reported below; they are not globally optimal entropy certificates. The exact finite-group theorem FSE26 supplies the independent mathematical ceiling theta log N, theta=((Lambda-lambda)/(Lambda+lambda))^2. No continuum limit, kinetic occupation conclusion, or target counterexample is inferred.

## Saved numerical values

Each entropy value is the best retained candidate from the completed search, except the explicitly partial final row.

| sigma | contrast | N | Point LP mass | Retained entropy | Entropy/log N | theta | Search status |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0.5 | 4 | 64 | 0.1163319672 | 0.3343258989 | 0.0803883861 | 0.3600000000 | completed |
| 0.5 | 4 | 128 | 0.0771758617 | 0.3562310217 | 0.0734189612 | 0.3600000000 | completed |
| 0.5 | 4 | 256 | 0.0511767410 | 0.3976929993 | 0.0717187147 | 0.3600000000 | completed |
| 0.5 | 4 | 512 | 0.0339474730 | 0.4206425861 | 0.0674287748 | 0.3600000000 | completed |
| 0.5 | 16 | 64 | 0.4268534383 | 1.3637175982 | 0.3279047693 | 0.7785467128 | completed |
| 0.5 | 16 | 128 | 0.3526125970 | 1.4432290110 | 0.2974484767 | 0.7785467128 | completed |
| 0.5 | 16 | 256 | 0.2911366510 | 1.5285305798 | 0.2756504359 | 0.7785467128 | completed |
| 0.5 | 16 | 512 | 0.2400799766 | 1.6965042836 | 0.2719487019 | 0.7785467128 | completed |
| 1 | 4 | 64 | 0.1189041098 | 0.3477910031 | 0.0836260593 | 0.3600000000 | completed |
| 1 | 4 | 128 | 0.0790387418 | 0.3916776244 | 0.0807244809 | 0.3600000000 | completed |
| 1 | 4 | 256 | 0.0524899567 | 0.4118905507 | 0.0742790569 | 0.3600000000 | completed |
| 1 | 4 | 512 | 0.0348516271 | 0.4471797573 | 0.0716826687 | 0.3600000000 | completed |
| 1 | 16 | 64 | 0.4167842695 | 1.2557233365 | 0.3019376384 | 0.7785467128 | completed |
| 1 | 16 | 128 | 0.3363941633 | 1.4466741260 | 0.2981585125 | 0.7785467128 | completed |
| 1 | 16 | 256 | 0.2700901350 | 1.6003817258 | 0.2886078474 | 0.7785467128 | completed |
| 1 | 16 | 512 | 0.2166125988 | 1.6575925075 | 0.2657111656 | 0.7785467128 | completed |
| 1.5 | 4 | 64 | 0.1016021718 | 0.3165095683 | 0.0761044641 | 0.3600000000 | completed |
| 1.5 | 4 | 128 | 0.0630938482 | 0.3521023614 | 0.0725680472 | 0.3600000000 | completed |
| 1.5 | 4 | 256 | 0.0389597171 | 0.3687499715 | 0.0664992194 | 0.3600000000 | completed |
| 1.5 | 4 | 512 | 0.0239655229 | 0.3870842796 | 0.0620493967 | 0.3600000000 | completed |
| 1.5 | 16 | 64 | 0.3530427703 | 1.1290670893 | 0.2714832484 | 0.7785467128 | completed |
| 1.5 | 16 | 128 | 0.2593000311 | 1.2330473145 | 0.2541301780 | 0.7785467128 | completed |
| 1.5 | 16 | 256 | 0.1863067429 | 1.3254377301 | 0.2390253050 | 0.7785467128 | completed |
| 1.5 | 16 | 512 | 0.1312318908 | 1.3298226614 | 0.2131698399 | 0.7785467128 | partial: 3 seed solves |

The retained entropy fractions remain well below the sector ceiling in these searches. This does not show that the ceiling is unattainable: the entropy objective is convex and the ascent can stop at a local exposed face. PGE26 separately supplies an exact product-group stationary benchmark, whose reference geometry differs from this cycle.

## Residual checks and incomplete solve

Across retained completed point/best vectors and the resumption partial vectors, the largest reported normalization error is 1.5943e-13, stationary-equation residual is 2.7924e-12, and linear ellipticity-constraint violation is 1.9222e-10. No negative primal variable was recorded. Dividing flux by very small state masses amplifies numerical error: across all retained vectors q_min=0.06249962537460731 and q_max=1.0000005195263162. These small violations are disclosed; the arrays are not represented as exactly feasible measures.

The final incomplete LP reported Time limit reached (HiGHS status 13, intermediate primal_status Infeasible). This is NOT a proof that the flux model is infeasible: the uniform constant-row state is feasible, and three earlier solver-optimal vectors at this same combination are saved. The entropy-ascent attempt was stopped after that error; no failure output was silently replaced by a successful claim.

## Execution and provenance

The first sweep process handle became unavailable before an exit report. Its exact partial output retains 19 completed cases and a last recorded elapsed time of 1851.328923408 seconds. The reason for the handle loss is unknown. Only the five missing preplanned cases were resumed. The resumption ran for 708.717067056 seconds, from system UTC 21:31:39.576435 to 21:43:28.293505 on 2026-11-16, with a 600-second per-case cap and the original 90-second per-LP limit. The per-case cap did not cause the final error; its individual LP time limit did. Unrecorded time after the original last checkpoint is not included in those measured durations.

- Original solver: experiments/fourier_stationary_flux_entropy_lp.py, blob b503fcea23146eab1ae3162bc436b7e6362021d4.
- Resume driver: experiments/fourier_stationary_flux_entropy_lp_resume.py, blob a38deb49f11228edcff990dbfadccb88460aaaa9.
- Preserved original partial JSON: fourier_stationary_flux_lp_sweep.json, blob 5f723931171e653eb8dba7baede0ef63157c80cc.
- Preserved original partial arrays: fourier_stationary_flux_lp_sweep.npz, blob 5921211dc1d8e0470982f2518fd7c9760196a9ca.
- Final combined JSON: fourier_stationary_flux_lp_sweep_resumed.json, blob a463a3f31e097c821d03c761d812036ecdb487c4.
- Final combined arrays: fourier_stationary_flux_lp_sweep_resumed.npz, blob 9016091661ead93ff23d74917da59fd029984642.

The JSON also retains source SHA256 values, numpy/scipy versions, exact arguments, the original analytical self-checks, each entropy-ascent history, all stated primal residuals, and complete resumption attempt status. The NPZ retains the final point/best flux vectors and the partial successful vectors. No numerical process from this sweep remains running.
