# Independent audit: complete norm reporting with adaptive LP constraints

Date: 2026-11-15 UTC. Reviewer: `/root/independent_route`.

**Verdict: NO_GAP_FOUND in the v2 diagnostic change.**
Source: `../code/piecewise_c1_full_band_inverse_search_v2.py`, blob
`9e3dcc75d5bfc1614980ada490a7fd507258f526`.
I read its complete diff from v1 `8571bcf7e7041160a628b9ee63d0102e42ed5bfc`.
The unchanged source, physical Hermite, full-band, and rational C1
export algebra retains the prior audit
`alternate_audit_piecewise_c1_full_band_search.md`, blob
`1c5687a0eba4bc0ccbbc59bde129d8f8114e096f`.

The new NormOracle lists exactly the shared endpoint controls and the
two interior Bernstein controls on each interval. Its positive and
negative rows have the same ordering as the previous complete tensor
grid matrix. A selected row is assembled with its correct control,
phase index, and sign; endpoint zero coefficients do not add a spurious
nodal contribution. The Fejer factor is unchanged.

Crucially, after each LP, `values` evaluates EVERY control at EVERY
point of the full Fejer grid. The reported M and the candidate-selection
objective use that complete maximum divided by the Fejer factor, not
the potentially underestimated LP variable. Missing norm constraints
are added from that complete pool, and the stagnation rule also requires
no newly violated norm constraints. The coarser initial source pool
changes optimization only: the same complete finer source grid is
still evaluated for reporting. Both source and norm remain floating
diagnostics pending the independent exact continuum certificate.

I independently compared a randomly selected 1,248-row subset against
the corresponding rows of the original complete 9,600-row matrix:
the sparse matrix difference had exactly zero nonzero entries. Direct
complete-pool evaluation versus that matrix had maximum floating error
1.43e-14. No source/export formulas changed, and no code was edited.
