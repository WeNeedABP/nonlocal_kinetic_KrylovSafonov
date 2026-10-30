# Independent audit: existing-law infinite-activity clock lift

Date: 2026-10-30. Auditor: `/root/matrix_pressure_trace`.
Verdict: **NO_GAP_FOUND in the stated canonical existing-law scope.**

Frozen source: `clock_same_law_infinite_activity_lift.md`, Git blob
`0ac7846692123919dd33a0fde7ac3a9e86608b18` (SLC).
Its frozen kernel input is `root_all_dimensional_gaussian_tilt_clock.md`,
Git blob `86fa7af3b306a4043b5df81885b1d35ffba045de` (GTC).
The audit reconstructs SLC's coupling, Palm identity and stated
consequences. It does not claim physical-position regularization.

## ASC1. Marking and the fixed clock

For an original jump `w!=0`, the inverse-gamma mark
`u=|w|^2/(2G)`, with `G` of shape `(d+sigma)/2`, has the required
conditional density `g_u(w)nu(du)/|w|^(-d-sigma)`. The normalizing
constant is exactly GTC4. Independent progressive marking therefore
gives joint compensator `k_t(w)g_u(w)dw nu(du)dt` without changing the
original path law or its martingales.

The predictable tail map then sends the `(u,w)` measure to
`nu(dq)P_(t,q)(dw)dt`. Positivity and uniform bounds on `k` give
continuous strictly decreasing tail functions and measurable inverses;
no inversion of a rough spatial map is involved.

On each finite clock band the exponential counting test in SLC2 is a
bounded true martingale. Its conditional Laplace functional identifies
future Poisson increments independently of the FULL current filtration.
Exhaustion gives the statement for the infinite-intensity clock. Strong
future independence at stopping times follows first for finite-band
Laplace tests by right-continuous stopping-time approximation, then for
the whole clock by a monotone class. The continuity of `dt nu` rules
out fixed-time atoms in each finite band.

This stronger filtration statement is necessary. Merely checking the
mean clock intensity would not justify the later conditional product.

## ASC2. Conditional tensorization preserves every original marginal

Let `K(n,dx)` be the regular conditional original-history law given the
complete clock, on the canonical standard-Borel realization stipulated
in SLC1. Future-clock independence gives, for each past test `a`,

    K(n,a(X through s))

as a function of `n through s` only. Countable generators supply common
versions, and bounded monotone classes extend them. Thus the measure
`Pi(dn) product_i K(n,dx_i)` is a causal conditional product.

For a coordinate martingale increment `M_t-M_s`, a product of other
coordinate past tests integrates to a function of the clock through s.
The remaining expectation is an original martingale test, so it is
zero. Marginal integrability is unchanged. Likewise, integrating
coordinate past tests before testing a future clock increment proves
that the clock remains Poisson in the joint filtration.

This proves preservation of marginal characteristics. It does not yet
determine simultaneous jump correlations; SLC correctly supplies an
additional Palm calculation for that purpose.

## ASC3. Reconstruction of the inserted-atom identity

The delicate assertion is SLC7:

    K(n+delta_(t,q), d history_<t, Delta V_t in dw)
       =K(n,d history_<t) P_(t,history_<t,q)(dw)

for `dt nu(dq)Pi(dn)` almost every `(t,q,n)`.

Restrict to a finite-intensity clock band. For a predictable history
test F, jump test f, and arbitrary bounded full-clock test H, enumerate
its clock events as stopping times. At each event the future clock is
independent of the complete current information, including its velocity
jump. Hence H may be replaced by

    h(t,q,n_<t)=E H(n_<t+delta_(t,q)+independent future clock).

This is predictable as a function of strict clock history and the
current mark q. Marked compensation now gives SLC8 exactly. Applying
Mecke to its left side after disintegration gives SLC9.

On the compensated right side, causality makes the conditional history
integral a function of strict clock past. Averaging over clock future
can therefore be undone, giving SLC10 with the SAME arbitrary inserted
full-clock test `H(n+delta_(t,q))`.

Allowing H also to depend measurably on `(t,q)` is legitimate. Outside
a `dt nu Pi` null set the uninserted configuration has no atom at the
distinguished time; deleting the inserted atom recovers n. Thus these
tests separate the underlying `(t,q,n)` variables. Countable history
and endpoint generators identify the measure-valued kernel equality.

Version dependence is paid rather than ignored: after integration over
one finite band, the law of the inserted configuration is absolutely
continuous with respect to Pi, with Radon--Nikodym density equal to the
number of clock atoms in that band. This is precisely Mecke's formula.
A Pi-null modification of K is consequently harmless. Countable band
exhaustion handles all clock sizes. No arbitrary pointwise evaluation
of K on a single exceptional configuration is required.

## ASC4. The actual joint compensator

Under the conditional product, Mecke inserts the same clock atom in
every factor. ASC3 applies to each factor separately, turning their
joint strict-past/endpoint law into

    product_i K(n,d history_i,<t)
       product_i P_(t,history_i,<t,q)(dw_i).

Testing this identity against arbitrary bounded joint predictable
functions proves the joint compensator

    dt nu(dq) product_i P_(t,history_i,<t,q)(dw_i).

It is the full GTC kernel, not just a coupling with the right marginals.
Each copy has exactly its original law and jumps at all the common
clock atoms; the finite product preserves this almost-sure property.
Independent sign symmetry pays the truncation-drift change. Joint
continuous covariance is zero because its positive semidefinite
continuous covariance matrix has all diagonal blocks zero.

No weak convergence, continuity of the original row, martingale-problem
uniqueness, or strong-solution construction is used. The row can retain
its own original canonical history, provided it is predictable there.

## ASC5. Velocity inverse spread and the random-hyperplane quantifier

At fixed epsilon, the inverse-radius test has bounded derivatives.
The joint Levy bound therefore permits Dynkin's formula. GTC's frozen
bridge proof is a pointwise kernel calculation and applies to this
actual joint compensator. Jensen gives

    y'<=-c m^(sigma/2) y^(1+sigma/beta).

Its scalar solution gives SLC12 without dependence on the initial
inverse moment. Monotone convergence in epsilon proves SLC13. No large
jump second moment enters; the bridge's second moment is used only at
one fixed finite clock size before integrating the bounded test.

For a fixed unit normal e, projection to centered scalar replica
velocities has rank `N-1` and the same ellipticity constants. Its
small-ball estimate is uniform in e. On a bounded replica matrix, a
net of the unit sphere has `O(r^(-(d-1)))` points. Choosing
`beta>d-1` makes the rank-deficiency probability zero. Exhaustion of
the matrix-norm bound needs no moment assumption.

Finally, conditional iid replicas with almost surely full affine rank
exclude positive conditional mass on ANY affine hyperplane. This is a
pathwise implication for each conditional measure whose N-fold product
assigns zero mass to the rank-deficient set. It does not require a
measurable selection of a clock-dependent normal. Thus SLC16's
quantifier over all affine hyperplanes is justified.

## ASC6. Scope retained

The proved conditional law is conditioned on the common clock, not on
physical position. Position-dependent hyperplane fibers can average to
a velocity law charging no affine hyperplane. The auxiliary continuous
bridges occur inside jumps with position frozen, so their ellipticity
cannot be substituted for physical-time kinetic Brownian ellipticity.
The result upgrades GTC to an exact existing-law construction and its
velocity-spread consequences; the spatial trace/communication step for
the unrestricted research target remains open.
