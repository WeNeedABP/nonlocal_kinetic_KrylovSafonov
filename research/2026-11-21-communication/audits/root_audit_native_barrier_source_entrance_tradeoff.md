# Independent audit of BST36 version 2

21 November 2026. Reviewer: `/root`. Source read in full:
`../notes/particle_native_barrier_flattening_source_entrance_tradeoff.md`,
Git blob **12c27ff337d148f419a16a584e12ff0fe668a13b**. The original NCI
and HNU interfaces had already been recovered; the present audit checks
the proposed scaling and its entrance/nonnegativity bookkeeping.

**Verdict: NO_GAP_FOUND for the displayed barrier construction and its
tradeoff.** This is not a no-go theorem for every possible native barrier.

The explicit inherited range `0<alpha<=alpha0<q<min(1,sigma)` is needed:
it makes the full stable receiving integral finite and the exponent
`alpha-sigma` negative. With the stated fixed ceilings the derivative
constants are uniform as alpha decreases. Kinetic dilation gives degree
`alpha-sigma` to both the centered transport derivative and the velocity
generator. Changing variables in the full mark integral retains the
original measurable coefficient bounds; no finite-tail truncation has
been substituted.

At the unit normalized anchor, dilation by R>=4 places the argument in
the constant core of B_alpha. Thus its value is EXACTLY R^alpha and
the normalized own entrance is `(R^alpha-1)/alpha`. The lower bound
`log R` follows from `exp(z)>=1+z` with z=alpha log R, including arbitrary
joint limits of R and alpha. The comparison on a fixed time strip uses
oblique parameter at most T/R^sigma, as stated. This cannot be quoted
with a small source and the old zero entrance at the same time.

Subtracting the constant R^alpha-1 changes no derivative but makes
the barrier equal to one throughout its enlarged core. It then lies
strictly below the required `d_0^alpha` on `1<d_0<R/4`. Positivity in
the saved native construction was obtained using that global majorant;
it has not survived the subtraction merely because the local source
bound did. The lower bound for the repair cost follows by approaching
the outer end of that interval.

Finally the finite-strip correction `h+A(T-t)` is valid and preserves
nonnegativity and the weaker quantitative pair gap expressed in the
larger heights. Its initial value grows by AT. Subtracting the same
deterministic term from the optional inequality recovers exactly the
original source ledger. It therefore supplies a legal zero-source
reformulation, but no smaller resource and no zero-height birth.

The surviving possibility is explicitly limited: a new profile-dependent
barrier would need a new global positivity proof, source estimate,
entrance control, and native gap together. This review does not replace
any of those obligations by a generic scaling assertion.
