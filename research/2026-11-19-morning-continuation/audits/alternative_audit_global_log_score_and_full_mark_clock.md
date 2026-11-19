# Independent audit of the global score increment and full-mark clock

Date: 19 November 2026 UTC. Reviewer: `/root/alternative`.

Candidate: GSI32, `notes/root_global_log_score_increment_and_full_mark_clock.md`,
frozen blob `c8a39c5babd390fd6c587c8fe13705981fc08d17`.
Read completely, together with the complete HLS32 source
`45888cc3a772c172f21c440acb256128158c01d1` and the previously checked
HLC32/NQF32 inputs named in the candidate. The inherited Fourier
bounds are used in their actual all-tilt scope.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.**

## 1. Uniformity in the original tilt

A finite nonzero-mark restriction with positive definite covariance
exists for the causal measure: two separated slope intervals and a
velocity annulus already span the full phase space. The covariance
argument in Section 2 gives a positive lower bound on the measure of
the set where the projection onto any unit direction has magnitude
at least `a0`. Both `a0` and this mass are independent of that direction.

For arbitrary real theta and Delta, the hyperbolic subtraction in
GSI2 is exact. Its integrand has nonnegative sign before the factor
`cosh((theta+Delta/2).y)` is removed, including marks with negative
Delta.y. Near the zero mark the expression is quadratic and is
integrable. The finite restriction gives the quadratic lower bound
for all Delta and the exponential lower bound for large Delta.
Dividing the Cauchy--Schwarz upper bound
`|Delta| |z'-z|/t` then proves both inverse-gradient estimates. This
is uniform in theta; no estimate of theta's absolute location is
substituted for an increment estimate.

HLS32 Section 3 had proved only a ray estimate starting at theta=0.
Thus the uniform translated increment is an additional conclusion,
with its source and mechanism accurately distinguished.

## 2. Paired log differences and all physical marks

The bounded Fourier-score remainder need not have its own logarithmic
increment modulus. For large increments its two endpoint magnitudes
suffice, and for small increments the complete HLC logarithmic
Hessian supplies the required Lipschitz estimate. Integrating the
score difference along the two opposite segments gives the stated
uniform bound by `r^2` at small r and `r(1+log(1+r))` at large r.

Under the exact kinetic scaling, a physical vertical mark has
normalized length `|w|/(c h^(1/sigma))`; the density determinant
cancels. The full stable integral therefore has the factor
`c^(-sigma)/h`. Its inner radial integral is finite for sigma<2,
and its outer integral is finite for sigma>1, with precisely the
two displayed powers of `(sigma-1)^(-1)`. An arbitrary even bounded
original row can be included by absolute domination. No omitted
outer annulus, density of the original prior, or exchange symmetry
is required.

## 3. The order-one boundary is correctly scoped

The upper contour estimate used for the negative divergence is valid
at the explicitly chosen vertical tilt, whether or not that tilt is
the saddlepoint of the evaluated spatial point. The all-tilt absolute
Fourier bound controls the integral by a constant times
`det(D2 C(theta))^(-1/2)`, and the fixed lower Hessian bound prevents
positive growth from this factor. The bounded-jump estimate
`C(theta)<=C |theta|^2 exp(R|theta|)` then makes the choice
`|theta|=epsilon log|w|`, with `R epsilon<1`, give
`log p_t(z+/-D0w)<=-c |w|log|w|+C_z` uniformly in the direction of w.

For a fixed positive constant stable row the paired tail is consequently
negative infinite at sigma<=1. This proves divergence only of the
isolated logarithmic term. The candidate explicitly preserves possible
cancellation with the positive Fenchel term in the complete bounded-label
current; it does not claim that the complete current diverges, or that
the desired regularity theorem fails in this range.

The application retains the actual causal endpoint regret. GSI32 pays
the full logarithmic kernel term for sigma>1 and does not assert the
unproved source/reserve absorption needed to close the native current.
