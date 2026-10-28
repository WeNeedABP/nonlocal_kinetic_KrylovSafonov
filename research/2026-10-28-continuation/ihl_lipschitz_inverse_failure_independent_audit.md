# Independent audit of failure of reverse normality

Date: 2026-10-28. Author: /root/ihl_audit.
Verdict: NO GAP FOUND in ELB's deterministic countertest, conditional
only on the already independently audited HLG construction as stated.

Source: `entropy_compatibility_lipschitz_inverse_boundary_failure.md`,
Git blob `9235f49f20c0f41a7ff236c653c19bc168c60b89`.
HLG source `6b68770293120371608fd2a75f6ead2ab6d948e6` was inspected
directly, especially its conclusion and sections 8--9.

## A. CDF and sign-current identification

The conserved total CDF satisfies H_x=rho and H_t=-m. The possible
spatially constant integration term is zero: finite total mass,
bounded-speed currents, and cutoffs at spatial infinity justify the
distributional identity. The spacetime Lp densities/currents put H
in W1,p locally. Bounded-speed coupling brackets a later CDF between
two translated earlier CDFs; nonatomicity gives joint continuity.
Full support makes every spatial CDF strictly increasing.

After swapping coordinates, p=-rho b and r=rho. Segregation and
the separated velocity signs imply exactly

    1_{p>0}(p,-r)=(-m_-,-rho_-).

This is a whole conserved color current, so its divergence is zero.
No product rule for a moving color indicator is assumed.

## B. The inverse is genuinely Lipschitz and one-to-one

For F=H+epsilon s, bounded H and the positive linear term make each
vertical map proper, continuous, and strictly increasing. Its inverse
T has weak derivatives T_h=1/(rho+epsilon) and
T_y=rho b/(rho+epsilon), so |T_y|<=B and T_h<=1/epsilon.
Consequently G=(T,y) is a Lipschitz homeomorphism. Its inverse has
the triangular null-set property by vertical absolute continuity and
Fubini, and G has it by Lipschitz regularity. The exact vector-current
pushforward follows from the paid vertical area formula.

## C. The assumed finite boundary leads to a contradiction

If div Ctilde were a locally finite signed Radon measure, compact
smooth physical tests pulled back by G would be admissible: mollify
the compact Lipschitz pullbacks, use uniform convergence for the
measure term and bounded-gradient convergence for the L1 current.
Properness on compact substrips ensures that the supports remain
compact. This proves G_#div Ctilde=0. Injectivity of G then forces
div Ctilde=0 as a measure, with no hidden fiber cancellation.

The transformed Hamiltonian is Lipschitz and bounded. Its exact
orthogonality to Ctilde permits the product identity
div(Htilde Ctilde)=0. The same normal-current push argument gives
div(HC)=0 in physical coordinates. Spatial cutoff errors are at
most a constant times B/R because H is bounded and the minus law
has total mass one. Thus its total-CDF rank mass is constant in
time; joint continuity of H and bounded-speed paths promotes this
from almost-everywhere to every-time constancy.

For independent plus and minus paths, the rank mass is
1/2+P(X_+<=X_-). The relative displacement increases at speed at
least 2a. Independent full-support marginals give positive mass to
(-2a Delta,0) at the initial time of every interval of length Delta,
and all these pairs reverse order by its end. No positive-order
pair can reverse back. This gives a strict decrease, the required
contradiction. Fixed-time ties have zero probability by nonatomicity.

Hence the canonical lifted current fails to have a locally Radon
boundary somewhere, despite a Lipschitz inverse and Hamiltonian,
bounded lifted current, and zero physical boundary. This is a genuine
failure of reverse normality, stronger than failure of lifted positivity.

## D. Scope

The omitted Airy compatibility is precisely the original momentum
equation. HLG supplies mass conservation but not conservation of
rho b with flux rho b^2, and it supplies no unpredictable stable
compensator or positive actual hinge source. ELB therefore refutes
an inference from generic inverse-coordinate regularity alone; it
does not refute the Airy/source-specific lifting conjecture or the
authoritative Holder target.
