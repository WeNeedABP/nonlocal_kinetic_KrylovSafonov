# Audit of actual arrival-clock concentration

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.
Source: `kinetic_arrival_clock_concentration_20261026b.md`,
Git blob ac79d8e401adc29292e317b63693d21d5793398c.
Verdict: NO_GAP_FOUND for KAC1--KAC5 in its stated exit-law scope.
This is a written mathematical review, not formal verification.

Provenance: I authored the earlier BEO/TBO exit geometry and KTP
fixed-clock focusing comparison. I did not derive KAC's reciprocal
arrival phase or its thin-layer error estimate. This review independently
checks that new calculation with inherited context. It uses the already
reviewed finite-shell IM2 concentration/mixing input and does not claim
a new independent audit of IM2 itself.

I read the complete KAC source and reread TBO's precise tube and killing
conventions. Finite-N smooth cutoffs phi_N follow from regularity and
the concentrating sets; their semigroup C2 bounds follow from an
additive stable generator plus a finite-shell bounded C2 perturbation.
All constants may depend on N and the finite mixing clock A_N before
epsilon is chosen. The order of these choices is material.

The proposed physical kernel is even in its increment, has a fixed
positive stable ellipticity tuple, and uses the literal X'=-V motion.
Below the displayed positive microscopic radius every modulation shell
vanishes uniformly over the thin layer. The remaining state-dependent
small kernel a(v)a0 is realized by bounded time change of additive
truncated stable noise, while the outer jumps have a finite deterministic
dominating proposal rate. Thus the process construction is individual
and explicit, not an appeal to an unconstructed rough limit.

In spatial clock, x=ell-s and r'=1/v. The phase r+x/v cancels the
deterministic transport. Its exact jump is -xw/[epsilon v(v+w)], and
its first derivative mark is -xw/(epsilon v^2). Since a(v)/v=v^(2sigma),
the linear change of increment gives exactly epsilon^(-sigma)x^sigma L_N.
The signs in b_N agree because it is increment-even.

The compensation issue is harmless for a precise reason: the actual
composite test and the linear-mark comparison have the SAME first
velocity derivative, so their linear compensated terms cancel in the
difference. On a fixed symmetric small-w range, the remaining error is
bounded by C||g||_C1 min(1,(epsilon/x)|z|^2). Its stable integral is
C(epsilon/x)^(sigma/2). On the complementary w range both uncorrected
test increments are bounded; the odd linear terms cancel by evenness
on symmetric annuli. A smooth cutoff away from v=0 therefore adds only
a structural bounded tail contribution. No reciprocal drift or exit
overshoot term has been silently removed.

The time-dependent test g_s=Q_(A(s))phi_N cancels the leading operator
because A'(s)=-epsilon^(-sigma)(ell-s)^sigma. Its absolute accumulated
error is precisely C_N[ell+epsilon^(-sigma/2)ell^(1+sigma/2)]. Substituting
ell=[(sigma+1)A_N epsilon^sigma]^(1/(sigma+1)) gives the positive error
exponent sigma/[2(sigma+1)]. At successful exit x=0, the phase is the
actual physical clock r_exit/epsilon, without a residual velocity term.
The nonnegative bounded velocity-exit test and the O(ell) exit probability
justify discarding unsuccessful paths with the stated error.

For TBO's fixed inflow, the event of reaching the layer with the stated
velocity margin BEFORE velocity/tube killing is measurable at entry and
has probability at least 7/8 by the original maximal bound. Strong Markov
restart is therefore legitimate; no future-good-event conditioning is
used. Before and after entry a successful path remains in J, so its
total arrival time obeys the retained 35L/19<2L speed bound. The level
set phi_N>=1/2 has Haar measure tending to zero, and the period count
on [0,2L] yields the stated vanishing Lebesgue measure of arrival times.
Integrating the uniform per-launch lower probability gives mass >=3L/4.

The result concerns only the spatial-boundary arrival-time projection.
The layer shrinks with epsilon, and neither fixed-width interior overlap
nor any near-extremal solution-color constraint is addressed. Those
scope limits are explicit and necessary; the target remains unresolved.
