# Independent audit of the critical calibrated focal test

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_critical_calibration_focal_test.md`, Git blob
`becc2e68438099209d7a0c751abed8cc5f42b7bb`.

**Verdict: PASS on the source text read for this audit.** The single
negative-cosine coefficient has a nonvanishing positive Fourier
subsequence at its terminal focus, while satisfying both critical mark
calibrations and the critical CMS growth relation. This refutes a
pointwise critical CMS extension, not an occupation estimate or the
requested Holder theorem.

Writing `h=T-s`, the active positive phase is
`R_j x+R_j h v`. Its negative Fourier branch is precisely
`(-R_j,-R_j h)`. The free backward incoming state from `(R_j,0)` is
`(R_j,R_j h)`, so this branch lands exactly at `(0,0)`. The remaining
initial-point free characteristic is one. The sign is therefore correct.

On the shell `1<|M_j w|<2` and time window
`c M_j^(-sigma)<h<C M_j^(-sigma)`, one has

    |m||w| <= R_j C M_j^(-sigma) 2/M_j = 2C,
    |n||w|^(1+sigma) <= 2^(1+sigma),
    |m| >= c M_j,   hence |n| <= c^(-(1+sigma))|m|^(1+sigma).

The incoming free heat exponent is
`a0 c_sigma R_j^sigma h^(1+sigma)/(1+sigma)`. With
`R_j=M_j^(1+sigma)` and `h=z M_j^(-sigma)`, every power of `M_j`
cancels. The shell jump integral is `M_j^sigma Q(z)`, canceled by
`dh=M_j^(-sigma)dz`. Thus the displayed positive lower bound in CCF3
is exact and independent of `j`. A nonzero smooth nonnegative profile
supported on an open shell gives `Q(z)>0` for every `z>0`, so the
integral over `(c,C)` is strictly positive.

Disjoint mark shells preserve the per-mark variation budget and the
lower stable floor. The summable `M_j^(sigma-2)` tail is the correct
velocity-C2 generator tail; the large spatial frequency does not enter
that estimate. Within the already established interlacing/existence
framework, the law used in the lower bound is actual. Negative Fourier
perturbations make every term of its positive Neumann expansion
nonnegative, so no other word cancels the selected one.

Finally, decompose the spatial probability into its absolutely
continuous and singular parts. The former has Fourier transform tending
to zero; the modulus of the latter's Fourier transform is bounded by its
mass. The uniform lower bound along `R_j` therefore forces singular
mass at least `c_* epsilon`. A singular focal marginal is consistent
with the cited single-focus occupation and backward Holder results.
