# Root audit: GMC37 actual Gaussian mean and critical mark window

Date: 2026-11-23. Auditor: `/root`.

**Verdict: PASS, within the stated localization scope.** The full source
`../notes/repair_gaussian_mean_clock_and_critical_mark_window.md`, exact
Git blob `d13bcae38cfbea6a9c0877eacfcbd97a9e4e6ec5`, was read and its
estimates reconstructed against the complete SMR37 source,
`3e7b87fd599ed4f6ff4447963bf4e29df4ccc220`. This audit does not certify a
sign for the remaining selected critical mean or the unrestricted target.

## Checked weighted estimate

Let `C=gB`, `nu=g mu`, and retain the exact old conditional Gaussian
source `rho_z`. Holder at a fixed output gives

    K[g exp(lambda p |xi|^2)mu]
       <= A^(1-p) K[g exp(lambda |xi|^2)mu]^p.

Multiplication by `R^(p-1)` cancels the power of A. Holder in the output
then gives exactly

    int C E_rho exp(lambda p|xi|^2)dmu
       <= G^p M (1-2lambda)^(-np/2),  0<lambda<1/2.

This uses the actual Gaussian noise conditional on the original source,
not a moment bound for source positions. All preliminary integrals are
nonnegative, so Tonelli applies without a prior-position moment.
Conditional Jensen gives the asserted exponential moment for `m_z`.

The Gaussian translation formula gives

    T_+ + T_- <= 2 exp(epsilon r^2/2) cosh(epsilon m_z.hat_h).

After subtracting two, the prefactor costs `C p r^2 exp(C p r^2)`.
For the cosh term, `epsilon^2 r^2 |m_z|^2` and Young's inequality in
`epsilon r |m_z|` leave a Gaussian exponential moment with strictly
smaller exponent than the available one. Absorbing `p|m_z|^2` consumes
one factor `1/p`; the remaining factor is at most `C p r^2`.
This proves G6 for every r, with exactly the original C-weight.

## Checked reassignment and all-mark accounting

SMR's small-mark formula is an algebraic paired identity/inequality at
every finite mark. Its base entropy error is at most `p Q G^p M r^2`.
The mean is adverse only when `T_++T_->2`; G6 controls precisely that
positive part. Thus G7 is valid without an unstated restriction `r<=1`.

In the radial stable integral, the subcritical cost is

    p kappa^sigma int_0^(eta/sqrt(p))
                     r^(1-sigma) exp(C p r^2)dr
       <= C p^(sigma/2) kappa^sigma
                     eta^(2-sigma) exp(C eta^2).

The opposite region uses the exact mass inequalities
`int C M_+ <= G^p M`, `int C M_- <= G^p M`, and `int C <= G^p M`.
They bound the signed large-mark mean by an absolute constant times
`Q G^p M`, without asserting a pointwise bound on either M. The tail
from `R_big/sqrt(p)` therefore costs
`C p^(sigma/2) kappa^sigma R_big^(-sigma)`.

On the retained critical annulus the SMR fluctuation is at most `Cp`
per mark. Its integral is the stated
`C p^(1+sigma/2) kappa^sigma eta^(-sigma)`. These three regions are
disjoint and exhaustive. The same full BRH constant-floor reserve is
retained on all three, and the actual receiver and source/map resources
have not been spent.

## Scope and limits retained

The normalized outside-window error can be made arbitrarily small
uniformly in the original bounded row, finite prior, and feature rarity.
It is not automatically zero at fixed eta and R_big. A complete
contradiction argument must either choose these after the fixed
geometric budgets or supply the displayed slow diagonal and check the
remaining parameter order.

The critical `Mean_large` still contains the actual posterior row
difference and actual amplified Euler weight. Its sign is unresolved.
Neither this estimate nor a compactness argument for the original
unweighted law removes it. The unrestricted regularity target remains
open.
