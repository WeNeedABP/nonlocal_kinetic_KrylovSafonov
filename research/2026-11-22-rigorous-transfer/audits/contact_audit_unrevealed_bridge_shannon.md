# Audit of the unrevealed bridge-clock Shannon estimates

Date: 22 November 2026 UTC. Reviewer: `/root/contact_envelope`.
Identifier: **NBS35 independent deduction audit**.
Verdict: **NO GAP FOUND in the stated auxiliary scope**.

## Frozen material and independence

The complete candidate reviewed is
`../notes/communication_unrevealed_bridge_clock_shannon_and_spatial_purity.md`,
exact Git blob **a0620388323922da7b00e60b7ef0ff134a50977c**.
I also read the complete NBI35 source, exact
**f2bd80ea5438b2838049394bce81cf357374372a**, and checked its actual
source/receiving convention against the kernel used in NBS.

GSV35, exact **bafd2578d265ddf4b6f76d3f7e2b7a497c53d15e**, is my own
antecedent theorem. Accordingly this is an independent reconstruction
of the new unequal-scale, hidden-mixture, and spatial deductions; it
does not claim independent authorship or a fresh-origin audit of GSV.
The Gaussian reverse hypercontractive input has the separate audit
**8e38c7a1be2a211733da5e9284a72bb0d6ce3664**.

## 1. Pointwise logarithm and unequal Gaussian scales

The estimate `g_(r^2)(w) <= C r^sigma |w|^(-d-sigma)` proves S2 with
no receiving continuity assumption. If `C R^sigma D_f <= 1/2`, the
elementary logarithm bound proves S1. Otherwise the chosen radius
`rho=(2 C D_f)^(-1/sigma)` is less than R, the Gaussian comparison
`g_(R^2) >= (rho/R)^d g_(rho^2)` has the stated direction, and
`log 2 + (d/sigma) log(2 C R^sigma D_f)` is bounded by a structural
multiple of `R^sigma D_f`. The cases `D_f=0` and `D_f=infinity`
are respectively immediate and vacuous. No Gaussian-scale
monotonicity of `P_r f(v)` is needed.

For S3, write `s^2=R^2+r^2`, `rho=r/s`, and `p=R^2/s^2`.
The OU correlation condition is exactly `rho^2=1-p` at output
exponent zero. Applied to `g(xi)=f(v+s xi)`, its output is
`P_R f(v+r xi)`. Since `g^p >= g` for `0<=g<=1`, the two inequalities
have the stated directions. Taking negative logarithms yields the
factor `1/p=1+r^2/R^2`. Regularizing by
`(f+epsilon)/(1+epsilon)` and decreasing epsilon to zero gives
monotone convergence of all nonnegative logarithms. Combining with
S1 at radius s proves S4 uniformly for `r<=R`.

## 2. The hidden-clock mixture is treated honestly

NBI's exact added occupation has the source kernel S5. In particular,
the original frozen sender row is evaluated at `y/sqrt(s)`; no row
is conditioned on the bridge receiver. The single decoder
`P_sqrt(A) X` depends only on the observed base and velocity.
It is selected before integrating either the variance mark or bridge
fraction. Thus the true phase Shannon entropy is bounded by this
decoder's cross-entropy without an invalid appeal to conditioning on
an unobserved clock.

The upper row bound and S4 pay each integrand by
`C A^(sigma/2) D_(X_I)(z)`. The remaining clock mass is
`int_0^A a^(-sigma/2) da`, finite precisely because `sigma<2`.
Its product is a structural multiple of A. This reconstructs S7
with the complete unnormalized prior and its actual terminal-jump
receivers. Tonelli is legitimate throughout because the logarithms
and kernels are nonnegative. The finite source cost means the
pointwise estimate is available at almost every actual sender.

## 3. Minorant, base mass, and spatial Shannon purity

On the stated rectangle, `as` lies in `[A/4,A]`; direct Gaussian
comparison gives `g_(as) >= 4^(-d/2) g_(A/4)`. Restricting a and s
therefore proves S8 with the displayed clock power. Integrating the
full kernel gives its exact mass involving `bar_q(z,a)`, so the two
base inequalities in S9 hold at the original calendar time and
spatial position, including atoms in those variables.

For S10 disintegrate the source with respect to its base marginal.
On `|y|<=R`, every Gaussian centered at a source `|v|<=R` is bounded
below by `c R^(-d)`. The degree-one Shannon perspective is increasing
in each nonnegative coordinate; hence its observed density is at
least `c R^(-d) h(theta)`. Integrating this ball gives the lower
comparison with spatial Shannon entropy. The same fixed decoder,
S3 at `r=R`, and S1 at `sqrt(2)R` supply the upper comparison.
There is no normalization by a rare color and no Fano logarithm.

Restriction to `|v|<=R` is correctly stated as a statement about that
unnormalized restricted prior. Restoring its complement would require
paying the complement's entropy; the candidate does not omit it.

## Scope of the verdict

These are genuine original-field information estimates on the actual
added bridge carrier, with all hidden variance/fraction indices
integrated out. They supply no transport equation on that carrier.
The inserted bridge still freezes physical calendar time and space,
and its positive velocity covariance cannot be substituted into a
physical kinetic current without another identity. The candidate
states this limitation explicitly and makes no claim to resolve the
repository's unrestricted Holder problem.
