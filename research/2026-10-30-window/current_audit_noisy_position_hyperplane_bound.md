# Independent audit of the noisy-position arbitrary-hyperplane estimate

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Status: **NO_GAP_FOUND** in NGB's stated actual-law estimates.

Source read in full:
`scalar_noisy_position_arbitrary_hyperplane_bound.md`, frozen blob
`4c9f15064d9f5327c4c54b5ef6d42d48163d9508`.
I also fetched and read the full PTC source
`research/2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, and full PWI source
`projected_weighted_compensated_integrability_20261027a.md`, blob
`1d762b3b0f152ea96e8d4ef8a0125599f144223c`.
Their separately established original-law projection and compensated-
integrability theorems remain inherited inputs, not new proofs here.

## ANG1. Actual displacement and joint observation comparison

The centered kinetic displacement over h is bounded pathwise by h
times the maximal velocity increment. PTC2's original-law stable
maximal bound, valid conditionally under the predictable even row,
therefore gives the tail C h^(1+sigma)u^(-sigma). Integrating this
tail at beta=sigma/(1+sigma) is legitimate: 0<beta<min(1,sigma).
The moment is exactly O(h), without any moment of the incoming
position or velocity, because their entire free flight was subtracted.

Conditioning on the actual future pair (V_t,X_t) leaves only the
independent Gaussian to compare. Its translated L1 densities give
C min(1,|X_t-X_s-hV_s|/epsilon). Since min(1,z)<=z^beta,
the conditional total-variation error is C epsilon^(-beta)h.
This is a JOINT comparison retaining V_t, so arbitrary dependence
between terminal velocity and displacement has not been discarded.

Under the comparison observation, its Gaussian randomness is
independent of future velocity conditionally on the actual past.
The conditional PTC slab estimate can therefore be integrated over
that Gaussian for arbitrary Borel normal and center. A precise way
to eliminate any exceptional-parameter concern is to enlarge the
initial sigma field by this independent Gaussian: all future stable
martingale characteristics are unchanged, and the normal and center
are now initially measurable. Equivalently one obtains a common
full-measure conditional-law set by countable dense normal/center
approximations and then integrates. No regularity of the observed
fields is needed.

## ANG2. Critical exponent and bounded reset interface

Write gamma=1/(1+sigma), beta=sigma/(1+sigma) and
zeta=theta sigma/(theta+sigma). With r=epsilon^gamma rho and
h=epsilon^beta rho^zeta, the two terms are exactly bounded by
C rho^zeta: beta/sigma=gamma and
theta-zeta theta/sigma=zeta. The prescribed epsilon range ensures
h<=t_0/2; rho>1 is handled by the probability bound one. This checks
both the scale and the structural constants in NGB1.3.

For bounded-rate uncompensated resets, the stable component remains
an actual adapted semimartingale with the same predictable stable
bounds even though its row reads reset history. Subtracting the
finite reset process defines the proxy; it is not a law conditioned
on no reset. On the no-reset event the paths agree over the comparison
interval, while the complementary probability is at most Qh. At the
chosen h this is at most Qrho^zeta. Arbitrary reset marks require no
moment in this argument, and no drift has been silently absorbed.

## ANG3. Stopped covariance and complete-current convolution

On the determinant-small set, a measurable minimum-eigenvalue normal
has conditional variance at most kappa^(1/d)epsilon^(2gamma).
The slab radius sqrt(2)kappa^(1/(2d))epsilon^gamma captures at least
one half of EACH such conditional fiber. The stopped observation
slab is a subevent of the corresponding full-law slab for the SAME
Borel fields, so NGB1.3 applies without assigning elliptic
characteristics to the stopped process. This gives the exponent
delta=zeta/(2d), with no premature loss from replacing the fiber
mass by the total mass.

Spatial-only convolution commutes with every distributional row
divergence of the COMPLETE stopped moment matrix. Its total variation
therefore cannot increase. The initial and actual stopped endpoint
terms remain included. The bounded pre-stop velocities compare the
weighted matrix to the unweighted block moment matrix by a fixed
positive factor; determinant monotonicity gives NGB5.2. Restricting
the resulting estimate to the observation strip incurs no new trace.

Set z=|A|/epsilon^(2d gamma). Minimizing
kappa^delta+z^(1/(d+1))kappa^(-1/(d+1)) at
kappa=z^(1/((d+1)delta+1)) gives NGB5.4 in the nontrivial range.
For its strong Lq consequence, the exact splitting parameters are
a=d(q-1) and b=a/[d(1-a)]. They give the required f power q and
cancel the determinant powers. The normalized determinant tail pays
its negative b moment exactly when b<delta, equivalent to
q<1+delta/(1+d delta). The epsilon exponent is
2d gamma b(1-a)=2d gamma(q-1), as stated.

## ANG4. Scale limitation

NGB's natural observation scale is substantive:

    P(noisy slab of width r)<=C(r/epsilon^gamma)^zeta.

A generic bound C epsilon^(-a)r^theta does not imply it unless the
exponents and their balance are verified. In particular, the easy
bound C epsilon^(-1)r^theta for a compact free Cantor velocity law
does NOT pay this critical scale. It must not be cited as a
counterexample satisfying NGB.

The conditional covariance scale still vanishes as epsilon^(2gamma),
and the Lq bound still contains the exact inverse power of epsilon.
Thus the source correctly refrains from claiming unsmoothed density,
uniform integrability or communication. Dini binary uncertainty alone
does not remove an inverse power of the observation scale; the
inherited NPI analytic countertest makes that interpolation debt
explicit. Whether the exact NGB estimate together with additional
actual-law identities supplies a stronger closure remains open.
