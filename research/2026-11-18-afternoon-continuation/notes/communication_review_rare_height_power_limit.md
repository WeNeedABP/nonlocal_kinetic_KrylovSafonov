# COM-RHM30-A1 — Independent audit of the rare-height power limit

Date: 2026-11-18. Reviewer: `/root/communication`.

**Verdict: NO_GAP_FOUND in the stated auxiliary counterexample.**

Reviewed source: `root_small_power_rare_height_moment_obstruction.md`,
exact Git blob `8175b4f45b0c4fea4d8116ff7aaf6de31e4d2b6c` (the local
hash was checked). This is a two-site moment and first-variation test;
it is not an example of the kinetic PDE or of an actual native law.

For `P(y)=y/c+(y/L)^m`, `m>=2`, set
`y_p=L p^(-1/m)` and `b_p=1/y_p`. Then the minority input's ordinary
height mean is exactly one, whereas the rare weighted mass is

`z_p=L^(-1)p^(1/m)exp[-1/p-(L/c)p^(-1/m)]`.

Thus it tends to zero faster than any power of p and both color mass
floors tend to one. Under the identity channel the only mixed output
has risk `z_p^p`, and direct logarithms give

`log(z_p^p)=-1-(L/c)p^(1-1/m)+(p/m)log p-p log L -> -1`.

The actual backprojected minority dual at that same rare input has
weighted mass exactly `z_p^p`. Since
`pP(y_p)=1+(L/c)p^(1-1/m)->1`, the first-variation-weighted height
entropy tends to `exp(-1)`, as claimed.

The strictly positive common channel with
`tau_p=exp(-p^(-2))` has `tau_p/z_p->0`. Its first mixed output
therefore retains the same limit. The other output's risk is bounded
by a constant times `tau_p^(1-p)` and tends to zero. In the exact
backprojection, the rare input's contribution from that second output
is nonnegative and bounded by a vanishing multiple of its risk; its
first-output contribution is `F(A)[1+o(1)]`. All optimized duals are
finite in this version. No undefined derivative at a zero density is
used to obtain the obstruction.

The conclusion is correctly restricted: an ordinary first-height
moment, positive weighted color floors, and a super-polynomially small
weighted flag do not imply a vanishing weighted height entropy as the
minority power tends to zero. Complementary common-field heights,
kinetic geometry, clocks, and a future equation are not tested. The
example prevents changing the fixed-power limit order using only
those moment hypotheses.
