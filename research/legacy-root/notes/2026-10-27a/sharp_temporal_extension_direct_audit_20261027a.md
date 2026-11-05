# Independent reconstruction of the sharp temporal extension

Date: 2026-10-27. Reviewer: `/root/direct_hitting`.
Candidate: `sharp_temporal_extension_of_same_time_profiles_20261027a.md`,
frozen hash `a1de247bcedcfc1a67087f94cacc7252ab3a76b2` (STE).
Verdict: **NO_GAP_FOUND in STE1--STE6, conditional on the stated STF
same-time sharp profile and viscosity-sandwich inputs.**

I read the complete candidate and re-read LNM1--LNM3 for the record
extension. The original version was `51959a1bfbaea41ebf186465cfcb74afd9202554`.
The author then explicitly restored LNM's fixed compact record region
and uniform total-mass upper bound in STE5, as requested below. This
was a scope clarification, not a defect in the temporal penalty proof.

## STE2--3: the alpha prefactor and globally bounded collision source

For q>alpha, concavity gives R^alpha<=1+(alpha/q)(R^q-1) on R>=1.
The ratio of R^q-1 to phi_q(V)+phi_(q/p)(X) is uniformly bounded
there: the denominator is positive on the unit gauge sphere and has
the two required powers at infinity. Hence STE2.1 keeps the initial
envelope error exactly r^alpha with only an alpha-sized penalty.

I checked the global second-difference estimate without requiring
q<=1. For every gamma<2, phi_gamma has bounded Hessian. For large
increments, if |z|<=2|w|, bounded growth gives C|w|^gamma; if |z|>2|w|,
the Hessian is at most C|z|^(gamma-2), which gives the same upper bound
after multiplication by |w|^2. Thus gamma<sigma makes both stable tails
integrable, for q and q/p alike.

The two velocity scales in STE2.2 are 1/r and |tau|/r^p. The latter
contributes

    alpha r^alpha (|tau|/r^p)^sigma
      = alpha r^(alpha-sigma) (|tau|/r^sigma)^sigma.

This reconstructs STE3.2 globally in X,V. Also T(X-tau V)=0 and TV=0,
so T Pi_r=0 exactly. No uncontrolled transport derivative is paid at
distant maximizing points.

## STE4: scalar envelope, actual tails, and sharp final evaluation

On a compact time interval, u(t,0,0) is bounded by continuity. The
same-time modulus then bounds global phase growth. Since q>alpha,
the characteristic penalty dominates that growth uniformly on the
interval. Thus both phase extrema exist in one compact set and their
scalar envelopes are continuous. The compact may depend on alpha,r,
which causes no problem because STE3's source bound is already global.

At an upper scalar contact, the scalar test plus Pi_r touches u at an
actual global phase maximum. At that time every velocity receiver at
the same x is bounded by the same global test. A local viscosity patch
retaining u in the exterior can therefore be bounded above by Pi_r at
all receivers; monotonicity gives the asserted M^+ inequality. The
lower envelope uses the reverse argument. The penalty's q<sigma
growth makes all remote tails finite. This verifies the nonlocal
interface rather than replacing a local test by an unjustified global
one.

Ordinary scalar viscosity comparison supplies the time-integrated
source bound. At the final point the chosen radius simultaneously
dominates T_0^(1/sigma), |V| and |X-T_0V|^(1/p). Thus both penalty
arguments are bounded by one, and T_0 r^(alpha-sigma)<=r^alpha.
Only one initial r^alpha error is incurred. Adding two independent
Holder comparisons would lose this feature, but the candidate does
not do so.

Undoing the Galilean translation gives the final-velocity spatial
increment. Its difference from the symmetric increment is
(dt)(dv)/2, bounded by rho^(1+sigma)/2. The resulting fixed gauge
factor is raised to alpha and is 1+O(alpha). The source remains
H|dt|. Reversing which point is earlier gives the stated symmetric
absolute-value estimate. A continuous upper-time trace is handled by
an interior limit.

## STE5: unequal-time records retain the exact mass hypotheses

For common absolute velocity |v|<=R_v and
l=|dt|+|dx|<=1, the symmetric gauge is bounded by C_(R_v) l^(1/p).
The time term is harmless because 1/sigma>1/p. Raising the fixed
constant to alpha preserves 1+O(alpha), and any fixed nonexpansive
clipping/affine range map preserves the comparison.

A receiving-compact approximation error o(alpha) is an ADDITIVE error;
it need not be absorbed into a multiplicative modulus at very small
l. LNM explicitly permits that additive term, so the transfer is valid.
The author now explicitly retains the fixed compact record region and
mass bound mu_alpha(1)<=M0. They are needed to pay the O(alpha) debit.
With these hypotheses the LNM proof applies verbatim with
l=|dt|+|dx|: truncated logarithmic moments, the Dini scale restriction,
and the fixed-mass bounded transport lower bound are all preserved.
Spatial overlap after erasing time leaves |dt| present, as the text says.

## STE6: direct anchor range and clipping

The low anchor gives u<= (1+C alpha)R^alpha and the high anchor gives
u>=1-(1+C alpha)R^alpha. Therefore the excess outside [0,1] is at most
C alpha(1+log R)R^alpha. On a fixed time/space compact, both anchor
gauges are bounded by C(2+|v|); this yields the stated velocity growth
with constants independent of alpha.

Choose a constant clipping interval containing [0,1] and the whole
prescribed |v|<=R receiving neighborhood. For base velocities in a
fixed inner ball, all modified receivers are at comparable or larger
distance than R. The absolute alteration is bounded by the excess
outside [0,1], so the stable tail is

    C alpha integral_R^infinity (1+log s)s^(alpha-sigma-1) ds
      <= C alpha(1+log R)R^(alpha-sigma),

uniformly for alpha<=alpha_0<sigma. Both extremal inequalities pay this
same absolute tail bound. Clipping within the actual equation region
is not being asserted.

## Scope of the verdict

This is a sharper modulus and range consequence of the existing
failure-profile hypotheses. It does not supply positive same-clock
occupation overlap, a controlled selector/trace theorem, or a
quantitative TVA cutoff. I did not independently re-prove STF's
profile extraction in this audit. The review checks the complete STE
argument against its stated inputs and the repaired explicit record
mass hypotheses.
