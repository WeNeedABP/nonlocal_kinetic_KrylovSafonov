# Independent audit of repeated actual stable receiving cohorts

Date: 2026-11-17 UTC. Auditor: `/root/material_time`.
Identifier: **ARAC28**, version 1.
Verdict: **NO_GAP_FOUND in the counterexample to a generic total-mass-power debit bound.**

Audited source: `../notes/receiving_repeated_stable_cohorts_defeat_mass_power_debit.md`,
RAC28 v1, exact blob `52f50677d54392159186a21ec925c4d30cadb197`.
The complete source was read. The construction uses one actual additive
full stable kinetic law and one fixed balanced compact initial prior.
The observation and stop vary as explicitly declared. This audit does
not promote the example to a native gray-stop or target counterexample.

## 1. Fixed law, density bounds, and deterministic boundary choice

Conditional on the complete stable noise path up to t, the map from
initial phase to final phase is a determinant-one shear followed by
a translation. It preserves the initial density supremum, proving
RAC2. A fixed event on which the stable velocity noise stays in a
small interval has positive probability uniformly for t<=H: omit
all marks above a fixed cutoff, then apply Doob to the independent
small-jump martingale with sufficiently small quadratic rate.
The original increment symmetry makes its compensation zero.
The finite initial plateaus and their fixed buffers then give the
claimed lower bounds for the original color-zero phase density.

For sigma<1, the velocity path has finite variation almost surely
and no continuous variation. The finitely many large jumps have
finite total size on each sample path; the sum of absolute small
jumps is finite. Retaining finitely many jumps and bounding the
remaining total variation by epsilon covers the range between
retained jumps by intervals whose total length is at most epsilon,
plus finitely many endpoints. The argument also covers the closure
of the range, so no measurability or missing left-limit issue is
needed in applying Fubini. Almost every deterministic level avoids
that random closed range with probability one. Choosing eta_N in
the prescribed interval to avoid both signs is therefore legitimate.

A first entrance into the open interval, when neither boundary
can be hit, occurs at an actual jump. Right continuity prevents
the infimum entrance time from lying strictly outside the interval;
absence of a boundary value prevents a continuous entrance at an
endpoint. The initial color-one support is outside the interval.
This verifies the first-entry premise used by the compensator.

## 2. Total mass and the same stopped population

The delayed grid stop is adapted: at each grid time it uses only
whether the first entry has already occurred. It is fixed
independently of the later observation horizon T. Selecting the
initial velocity class does not alter the common physical row.
Color zero is not removed and every selected color-one path is
removed once at its actual phase, after its actual short evolution
from the entry point.

All first entries are bounded by the count of original-law jumps
from outside I_N to inside. The original velocity density has a
uniform upper bound, and direct integration gives

    integral_(-eta)^eta integral_(|v|>=eta)
        |u-v|^(-1-sigma) dv du
      =2(2eta)^(1-sigma)/[sigma(1-sigma)].

Thus RAC6 is exact and K_N tends to zero. This argument uses the
original process, including all receiving marks, without normalizing
the killed or selected population.

Immediately before a grid deletion, paths whose entry occurred in
earlier grid intervals have already been deleted; paths that have
not entered form mu_1^D; and the only additional alive paths are
those whose entry occurred in the current interval. There are no
fixed deterministic jump-time atoms in the stable process. This
gives the two identities in RAC10 with the actual current cohort
nu_j^N. After deletion the remaining color-one population is
supported outside I_N.

## 3. Actual receiving source and descendant lower bound

For the source box near velocity two, condition on the same fixed
small-noise event used for the original density lower bound. The
inverse shear sends the final point into the initial color-one
plateau and the entire path remains above velocity one. It has
therefore survived the immediate entry kill. This gives the lower
density for mu_1^D uniformly in N and t, rather than a lower bound
conditioned on a future survival event.

Jumps from this source box into the inner receiving interval have
mark size bounded above and below by fixed positive constants.
Their full stable receiving kernel consequently has a structural
positive lower bound. The actual compensator of the immediately
killed population gives the positive first-entry submeasure
`c ds dx dv` in RAC8.

After each such entry, the process until the next grid point is
the original additive stable process. Over age at most 1/N, the
probability of a velocity deviation larger than eta_N/8 is at most
`C/(N eta_N^sigma)`, tending to zero. Conditional on the complementary
noise event, the inverse shear maps final points with |v|<eta_N/2
and x in a smaller fixed interval into the receiving source box
with |v|<3eta_N/4. The initial-to-final determinant is one. Thus
the evolved source density remains bounded below by a structural
constant; integration over its whole birth interval of length 1/N
gives RAC9. This uses the true same-law descendants, not a frozen
flight, fresh reset law, or normalized cohort.

## 4. Covariance scaling and leakage

For the genuine kinetic covariance after reconstruction into the
physical coordinates at time s, velocity scale is R=(T-s)^(1/sigma)
and position scale is R^(1+sigma). The normalized two-dimensional
covariance is fixed positive definite. Its Gaussian determinant
factor is therefore R^(-2-sigma), and its exponent dominates a
positive constant times the squared velocity displacement/R^2.
This proves the two bounds in RAC11 with the actual convention.

On the selected horizon band R is between R_N and a fixed multiple
of R_N. The ordinary color-zero and incoming cohort density lower
bounds hold on fixed x neighborhoods and velocity neighborhoods
larger than the observation width by a factor comparable to
sqrt(log N). Their Gaussian convolutions consequently give RAC13
uniformly on the stated output box.

After the deletion, the color-one support is at velocity distance
at least 3eta_N/4 from that output box. Its total mass is at most
1/2. The full Gaussian kernel bound thus gives

    P_1^+<=C R^(-2-sigma) exp[-c eta_N^2/R^2].

With R_N=eta_N/sqrt(A log N), the prefactor is a fixed power of
log N and the exponential is a negative power of N. A sufficiently
large FIXED A makes it at most N^(-3), uniformly throughout the
horizon band. No covariance is sent to zero before specifying the
finite N construction, and no receiving point is moved back to
the entry phase.

## 5. Exact atoms and accumulated horizon debit

For 0<p<=1/2, both density first variations of the degree-one
binary power are nonnegative. Therefore the exact removal difference
is nonnegative pointwise on the entire output space. On U_N, the
pre-removal integrand is at least c N^(-p), while the post-removal
integrand is at most C N^(-3p). At fixed p and sufficiently large N,
their difference is at least c_p N^(-p). The output box has volume
comparable to eta_N, proving RAC16.

This is an actual finite entropy difference at each time atom.
It equals the integral of the first variation along the decreasing
density segment, and does not substitute the final posterior or
discard an infinite derivative at an axis.

There are a structural multiple of N grid times whose entire
selected horizon bands lie inside [T_a,T_b]. Each band has length
r_N. Positivity permits Tonelli even though those bands overlap.
The resulting lower bound is

    c_p N^(1-p) eta_N^(1+sigma) (A log N)^(-sigma/2)
       >=c_p N^(1-p)/(log N)^(1+3sigma/2).

It tends to infinity, whereas `K_N<=C(log N)^(-(1-sigma))` tends
to zero. RAC8 also makes K_N positive for large N, so the quotient
in RAC18 is well defined. A nonnegative fixed additional horizon
power can only strengthen the lower bound at these small positive
ages. In particular an integrable exponent below one does not
restore a bound by C K_N^p for this summed receiving debit.

## 6. Scope and practical implication

The counterexample satisfies the full even lower row, one common
law, balanced fixed initial masses, compact fixed supports, true
post-entry continuation, a horizon-independent adapted stop and
the genuine Gaussian covariance. Thus those conditions alone do
not justify nonlinear aggregation of all receiving debits into
the p-th power of the total removed mass.

The positive conservative physical current replenishes entropy
between deletions. The theorem does not estimate the combined
physical-minus-removal current by the large receiving sum. Its
delayed first-entry stop also differs from the native immediate
gray/box stop, and no classical almost-bit field with the paid
CPB temporal budgets is supplied. A native first-passage theorem
or a signed cancellation using its simultaneous physical source
remains outside the scope of this diagnostic.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
