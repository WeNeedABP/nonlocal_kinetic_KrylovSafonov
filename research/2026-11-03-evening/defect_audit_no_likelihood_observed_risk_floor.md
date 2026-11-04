# Independent audit of the Gaussian observed-risk floors

Date: 2026-11-04. Auditor: `/root/defect`.
Verdict: **NO_GAP_FOUND** in the stated compact-tagged actual-law scope.

Exact candidate read in full:
`root_no_likelihood_observed_risk_floor.md`,
Git blob `50b680b3380d645af154b5e7ff7656c2e63df26c`.

## 1. The observed loss is defined consistently

R_a(h) is Bayes MISCLASSIFICATION error for the binary tag, not the
posterior variance. A measurable optimal binary classifier B_a has
expected absolute error exactly R_a(h). Gaussian smoothing gives
`F_a(y)=E B_a(y+aG)` with range [0,1] and
`||D^2 F_a||_infinity<=C a^(-2)` by the L1 norm of the Gaussian's
second derivatives. Since loss against a binary label is linear in
the [0,1] prediction, the identity
`E|F_a(Y_h)-I|=R_a(h)` is exact. No extra factor 2 is missing.

## 2. The paid error belongs to the actual completion

SOC keeps the original path and adds missing core intensity through
an independent driving Poisson measure, with predictable acceptance
depending on the original history. Conditional on the complete old
history, the added small-jump martingale is centered. Its outgoing
phase displacement has second moment at most `C_(T,H)r^(2-sigma)`.
Taylor's formula therefore pays the difference of expectations of
the smooth readout by `C a^(-2)r^(2-sigma)`. The argument neither
bounds the absolute pathwise test difference quadratically nor
transfers an old rough-profile budget to the completed law.

The baseline is Lambda below r and lambda above r; its complement
is nonnegative, uniformly bounded, and supported on a finite-nu
set. The separate tagwise CFB mimics thus exist by finite-proposal
construction and have exactly the required deterministic endpoint
marginals. Unbounded mark support and an infinite first absolute
tail moment do not invalidate a finite Poisson jump construction.

## 3. The common observation component does not require equal feedbacks

The OJC/OAI final quiet-slab proof is uniform over every incoming
phase in one compact set. Stable moments put at least 3/4 of each
tagwise prefix in that set. The absence of POTENTIAL proposals has
the same independent exponential probability for either row, and
the remaining future is the same deterministic additive baseline.
Consequently the two distinct feedback rows have the SAME spatial
or outgoing observation submeasure. No later dynamics follows that
observation. This proves ORF3 without a common-feedback likelihood
change.

Only deterministic endpoints are passed through the tagwise mimics.
The candidate correctly excludes transfer of arbitrary joint
stopping-time/state laws. It also leaves CFB's separate close-anchor
common-semigroup hypotheses intact.

## 4. Powers and thresholds

For h=0 the communication power is p=sigma(1+sigma). Balancing the
quadratic error against r^p requires
`2-sigma-p=2-2sigma-sigma^2>0`, equivalently
`sigma<sqrt(3)-1`. Setting
`r=kappa a^(2/(2-sigma-p))` gives the SAME power of a in both terms.
The ratio of the error coefficient to the communication coefficient
is a fixed constant times `kappa^(2-sigma-p)`, so a sufficiently
small structural kappa absorbs it. The resulting exponent is
`2sigma(1+sigma)/(2-2sigma-sigma^2)`, as stated.

For fixed positive outgoing age, the communication power is p=sigma.
The balance requires sigma<1 and gives
`r=kappa a^(1/(1-sigma))`, hence exponent `sigma/(1-sigma)`.
The constant may depend on the positive lower age bound h_*.
Monotonicity under additional independent Gaussian noise extends
the small-a bound to 0<a<=1 after reducing its constant.

## Scope of the verdict

These are genuine polynomial lower bounds for the ORIGINAL law's
Gaussian-observed binary prediction error under the stated compact
initial conditions. They do not assert unobserved overlap or absolute
continuity, and are compatible with the much larger inherited
logarithmic upper trace bounds. The absence of an optimization at
or above the displayed order thresholds is a limitation of the
quadratic completion estimate, not an impossibility theorem.

The exact unrestricted kinetic Holder target remains unresolved.
