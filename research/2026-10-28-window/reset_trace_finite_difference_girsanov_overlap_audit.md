# Independent audit of finite-total-rate Girsanov overlap

Date: 2026-10-28. Auditor: `/root/entropy_approximation/square_dini_audit`.
Candidate read in full: `reset_trace_finite_difference_girsanov_overlap.md`,
FDG1--5, blob `58483b2c8a38aed7e6c931d1e51c304f8ab0a0f3`.

Verdict: **NO_GAP_FOUND** in the qualitative exclusion of an exact all-time
spatial tag for an actual predictable kinetic law satisfying the stated
finite-total-rate difference from a constant isotropic stable kernel.
The theorem supplies no uniform overlap constant as that difference budget
grows, and does not prove that an arbitrary limiting failure law has the
required finite-difference premise.

Provenance: the auditor independently derived this likelihood and free-law
contradiction while examining the proposed sparse-annulus MRP/LSP route,
then read all of the written FDG source. The main sparse-annulus theorem
ultimately used the separate fixed-exponent restricted-viscosity route;
FDG is an auxiliary result, not an unstated premise of that theorem.

## 1. Absolute convergence and true-martingale property

Put `h=a0/k`. Positive lower and upper bounds on k keep h in a compact
subset of `(0,infinity)`. The finite-difference assumption gives

    int |h-1| K_t = int |a0-k_t| nu <=C_D.

On that compact range, `|log h|<=C|h-1|`. Compensation therefore gives
finite expected total absolute jump sum of log h on a bounded horizon.
The compensator term is also absolutely integrable. Consequently the
displayed exponential is strictly positive and finite almost surely.
It is the stochastic exponential of the compensated integral with
relative jumps h-1; no finite total stable jump rate is assumed.

For any p>1,
`0<=h^p-1-p(h-1)<=C_p|h-1|` on that range. Apply the jump formula to
the localized L^p. Its drift is at most `C_p C_D L_(t-)^p dt`, so
conditional Gronwall gives a uniform stopped p-moment bound. After a
stopping time the stopped process is constant, which makes the same
Gronwall estimate valid with the stopped process on its right side.
Uniform integrability removes the localizations and yields
`E[L_t|F_0]=1`. Multiplying throughout by arbitrary F_0 indicators
justifies the conditional statement. Thus the entire initial joint law,
including the tag, is preserved. Strict positivity gives equivalence on
the finite terminal sigma field, not merely one-way absolute continuity.

## 2. Characteristics and independence after changing the law

The new compensator is exactly `h K_t=a0 nu`. Its truncation drift
correction is `int w 1_(|w|<=1)(a0-k_t)nu`, an absolutely convergent
integral under the finite-difference assumption. Evenness makes it zero.
There is still no continuous velocity covariance, and the pathwise
transport identity for X is unchanged.

Deterministic stable characteristics relative to the full filtration
give the conditional characteristic identity in FDG3.1. One direct check
uses the exponential generator test: after multiplying by the deterministic
exponential compensator, the resulting local martingale has bounded
modulus on every finite horizon, hence is a true martingale. Conditional
expectation then identifies the characteristic function of each velocity
increment given the full past. Iteration gives independent stable increments
and independence from all initial information, including I. No Markov
selection or uniqueness assertion for the original rough kernel is used.

The stochastic integral `int_0^t(t-s)d(V_s-V_0)` has exponent
`a |xi|^sigma int_0^t(t-s)^sigma ds`, yielding exactly the displayed
position-noise scale `a t^(sigma+1)/(sigma+1)`. This formula does not
require a first absolute stable moment.

## 3. Strictly positive densities and all-time label scope

The position noise at every t>0 is an isotropic stable random variable
with strictly positive density. Gaussian subordination verifies positivity:
the positive stable clock is finite and strictly positive almost surely,
and every Gaussian density in the mixture is strictly positive. Mixing
translations of this density over any conditional initial phase law
preserves strict positivity at every spatial point. Thus both changed-law
tagged spacetime occupations are equivalent to `dt dx` on `(0,T) x R^d`.

An exact original-law classifier can be expressed by the almost-sure
vanishing of `int_0^T 1_(I!=chi(t,X_t))dt`. Equivalence on the terminal
sigma field preserves that statement. It would make the two changed-law
occupations mutually singular, contradicting their positive densities.
This is exactly a time-retaining occupation argument, not a pointwise
claim about an arbitrary exceptional time. Arbitrary distinct initial
tagged laws and arbitrary initial velocity tails are allowed.

## 4. The removed channel is genuinely finite

For a limiting kernel `a0 nu-J(w)dw+R_t(w)1_E nu`, the total-rate difference
is at most `||J||_1+||R||_infinity nu(E)`. A finite annulus has finite
nu measure, even if its inner radius is very small but fixed. Thus the
single likelihood pays both the annular perturbation and the globally
supported integrable removed channel. There is no need to assert that J
vanishes off the annulus. Empty E and finite unions of finite annuli are
included.

The potentially large value of this budget is harmless for qualitative
equivalence of the ONE resulting law. It would be insufficient for a
uniform quantitative overlap or for an uncontrolled changing-law limit;
neither is claimed. The upstream class-preservation premise remains
separate and was the reason the main sparse-annulus theorem instead used
restricted viscosity approximation.

No gap was found in the actual-law change of measure or tag-preservation
argument. The unrestricted stable-kernel target remains unresolved.
