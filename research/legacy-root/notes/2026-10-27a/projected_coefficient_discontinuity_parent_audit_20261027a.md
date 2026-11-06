# Parent audit of projected occupation discontinuity under kernel changes

Date: 2026-10-27. Reviewer: /root.
Frozen source: projected_occupation_coefficient_discontinuity_20261027a.md,
9d38b368a022afdbb60f60ebd46220b0a90b94b2 (VPO).
Input retained: variable_reference_stability.md,
88f7f8ba2e73634805bc5db12243e4e862e49b84 (VRS), particularly its
microscopic invariant-law bias/core statement and finite nested gate.

Verdict: NO_GAP_FOUND in VPO1--VPO6, within that named saved microscopic
input. The reviewer read the complete new proof and reconstructed the
kinetic two-scale passage, projected observable, cutoff and localization.
This is a scoped written review, not a full fresh audit of every VRS
argument or a formal verification. No target counterexample is certified.

## 1. Admissibility and the microscopic gate

The fine increment annuli are disjoint and avoid the coarse annulus.
Thus their number does not enter the pointwise multiplier difference:
0<=k1-k0<=2 eta. On a fine shell the additional amount is at most
2 eta<kappa, and on the coarse shell the amount is at most kappa.
The fixed strict bounds lambda<Lambda therefore contain both kernels
after the common cutoff repair. Every frequency list is finite before
the actual process is constructed.

The microscopic bias is the saved VRS input. Its sign can also be
checked directly from the stationarity identity at cos(y): writing
m=-E cos(y), the identity gives

    [a c_sigma+eta q(1)] m
        = eta q(1) [1+E cos(2y)]/2.

The identity at cos(2y) bounds |E cos(2y)| by C eta for small eta.
Hence m>=c eta. The finite product gate separates the two invariant
product laws by Chebyshev after N is chosen much larger than eta^-2.
N may diverge as eta decreases; the pointwise kernel difference still
does not sum over N because of increment-shell disjointness.

## 2. Why the kinetic two-scale proof does not need E|V|

The coordinate Y=X-tV has jump vector (-tw,w) and no continuous
transport. A slow Fourier test has jump frequency zeta-t xi, uniformly
bounded on each fixed time strip. Its generator is uniformly bounded
by the stable symbol bound; increment evenness removes the sine term.
This gives equicontinuous characteristic moments without a first
velocity moment.

A fixed r<min(1,sigma) supplies uniform supremum moments by splitting
small compensated jumps and finite larger jumps. It yields tightness
of the one-time laws. A countable Fourier extraction therefore gives
a continuous weak limiting probability curve, uniformly on compact
time intervals.

For a time-tested fast Fourier mode ell n+zeta-t xi, dividing the
identity by n^sigma leaves exactly the microscopic generator.
Every old finite shell and the coarse gate has a fixed bounded total
rate while the new n tends to infinity, so those terms disappear.
The time-test derivative also disappears. Varying slow frequencies
and the time test identifies the conditional fast invariant law
almost everywhere with respect to the slow spacetime law.

For the slow equation the newest shell has size
C n^(sigma-2)|zeta-t xi|^2 and vanishes. The gate is averaged against
the identified microscopic law, while old terms pass by continuity.
The limiting additive kinetic evolution plus a fixed bounded jump
perturbation has a unique mild measure equation: the convergent
variation-of-constants series, or total-variation Gronwall, supplies
uniqueness. Smooth Fourier inversion and cutoffs justify passage from
the weak Fourier identities to this mild equation. Thus no selection
between nonunique rough limiting laws enters.

## 3. Fixed projected source and exact repair

After the iterated finite two-scale choices, the two additive limits
differ only in the coarse jump rate kappa p_i. For the common initial
velocity law, integrating the Levy exponent for X_t gives exactly

    rho_hat(t) exp[-a c_sigma t^(1+sigma)/(1+sigma)
                  -kappa p_i integral_0^t q_M(r) dr].

Evenness of the initial law makes this the cosine expectation.
Because its support is [-1,1], rho_hat(t)>=cos(1)>0 for t<=1.
The coarse annular symbol is strictly positive for every nonzero
frequency, and p1-p0>=3/4. The displayed uniform positive separation
on [1/2,1] follows from the mean value formula for the exponential.
A single fixed nonnegative smooth time weight therefore detects it.

For each already fixed finite list, changing the common baseline from
a to lambda below delta removes only an additive small-jump process
whose squared supremum tends to zero like delta^(2-sigma).
Its integrated-position difference is bounded by time times velocity
supremum. Strong convergence of the additive kinetic semigroups on C0
passes through the fixed bounded perturbation series. Tightness extends
this to the bounded cosine occupation observable. Delta is chosen
after the list, so no false uniform finite-rate assertion is needed.

The same uniform r-moment bound permits killing in one fixed large
phase box and, separately, applying a fixed compact position cutoff.
Each lost bounded occupation contribution is at most the exit
probability. The selected margins leave a strictly positive gap.

## 4. Exact scope of the obstruction

The result excludes a uniform modulus of projected occupation
potentials in the multiplier sup norm, even for a fixed smooth
projected source and a common full-dimensional initial velocity law.
Its cosine gap also lower-bounds the bounded spatial transport cost
of every same-clock full-mass coupling of the two un-killed occupations.

The two kernels vary together with the index. They do NOT converge
uniformly to one fixed limiting kernel, and their rapidly oscillating
coarse gate is essential. Starting-point regularity for each one
operator is a different assertion; the examples lie in the
position-independent subclass where that regularity is already proved.
The example neither defeats same-kernel overlap in CSO nor invalidates
the separate viscosity proof of order openness. It rules out one
uniform changing-kernel homotopy step.
