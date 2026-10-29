# Root audit of autonomous phase-singularity extensions

Date: 2026-10-28. Reviewer: `/root`.
Sources:

- AVS: `row_autonomous_velocity_singularity_smooth_space.md`, blob
  `5f78f1e140f75db3cb166590e10f0c04935012a6`.
- TIP: `row_time_independent_pure_phase_singularity.md`, blob
  `b7abc78b0803bb0f6ae612749905890055a0ba1b`.

VERDICT: NO_GAP_FOUND, conditional only on the already separately audited
HPS/SSP shell-resonance and actual-law construction used by these notes.
The reviewer supplied TIP4's critical-order idea; the check below is a
root reconstruction, not an independent authorship claim.

AVS is the simplest all-order corollary. A null carrier of dt Law(V_t)
lifts by the unrestricted x coordinate to a full-phase Lebesgue-null
carrier. Taking an independent smooth compact X_0 preserves the entire
velocity martingale problem and gives X_t=X_0+integral V. Cadlag paths
make the integral pathwise finite without a first moment. Conditioning
on the whole velocity path yields rho(t,x)=E h(x-integral V); bounded
convergence gives each stated spatial derivative and its joint
continuity. Probability mass and the uniform bound give all finite Lp
claims. No time differentiability of rho is asserted.

Marking an original annular channel with deterministic intensity J
does not replace the actual law. Conditional integration over X_0 and
the increment change of variables give its smooth full-phase receiver
E[h(x-integral V)J(u-V)]. The carrier has zero receiver mass, yet has
full ordinary time occupation. These statements are compatible because
the carrier is Borel, with no closedness assertion. Restricted future
occupation after each marked time still has the same carrier, by
nonnegativity and the original full-occupation identity.

For TIP1, a finite flux costs O(n^(1-sigma)), hence vanishes when
sigma>1. For TIP4, it is instead retained as a locally bounded
oscillatory coefficient at sigma=1. Compact test support bounds v;
finite total occupation mass on the time strip pays the nonlocal
product-commutator tails outside that support. The normalized generator
commutator tends uniformly to zero by the HPS even-increment estimate.
Uniform boundedness on each compact allows extension to fixed Borel
tests in L1(eta). Removing the singular part by such a fixed test,
Riemann--Lebesgue in Y=x+cv annihilates both the shell remainder and
the additional v-weighted critical transport term on the AC part.
The positive constant resonance then annihilates that AC part itself.

This proves full-phase singularity at sigma>=1 in TIP, without a global
velocity moment. It does not prove singularity of the Y marginal at
sigma=1. AVS separately supplies autonomous examples at EVERY order,
including sigma<1, by placing the shell resonance directly in velocity.
Neither note constructs a nontrivial spatially readable immutable tag,
and neither refutes the exact classical Holder target.
