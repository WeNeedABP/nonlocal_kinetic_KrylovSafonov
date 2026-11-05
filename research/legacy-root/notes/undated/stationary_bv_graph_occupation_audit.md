# Separate review of stationary BV graph occupation

Review date: 2026-10-24. Complete source reviewed:
`stationary_bv_graph_occupation.md`, frozen Git blob
`ee7b38800dfc404a48a983d88df683e6c45fcb7a`.
No source changes were made during review.

**Verdict: NO_GAP_FOUND for BVO1--BVO5 in the stated actual cutoff-law
scope.** BVO2 holds for every 0<sigma<2. The vanishing graph-tube bounds
are asserted for 1<=sigma<2 only. This review does not establish the
full projected occupation or target Holder estimate.

## Load-bearing reconstruction

1. **Weighted spatial measure.** For H=Phi(x)psi(v), with psi equal to
   v on the stopped velocity range, the transport term is exactly
   v^2 b(x). The collision term is Phi Lpsi and is bounded by
   C_R||b||_1: the even centered difference uses the bounded Hessian of
   psi at small increments and its bounded value at large increments.
   Stopped endpoints, including velocity overshoots, are bounded by
   the globally bounded psi. This proves the distributional domination
   Q<=C_R dx and hence its extension to every nonnegative Borel weight.
   No velocity first moment is used.

2. **Positive graph hinge and signs.** For g>=c and epsilon<c/2,
   phi_epsilon' is supported where v>=g-epsilon>=c/2. Consequently
   |v g' phi_epsilon'|<=2|g'|v^2/c. The transport sign is
   -v g' phi_epsilon'; rearranging Dynkin therefore gives the upper
   collision budget in BVO3.3. Nonnegativity lets one discard the
   initial test value. The velocity cutoff leaves all |w|<1 centered
   differences unchanged at every pre-exit base and bounds the negative
   large-increment contribution uniformly. Large graph values cause
   no endpoint or tail problem: (v-g)_+<=v_+ when g>=c.

3. **Exact singular potential.** The one-half centered-difference
   normalization cancels the two symmetric w half-lines, leaving
   integral_(|y|)^1 (w-|y|)w^(-1-sigma)dw. Direct integration gives
   precisely the displayed power formula for sigma>1 and the logarithm
   at sigma=1. Both singularities are locally integrable, the mollified
   values tend to infinity at zero, and the nonnegative potentials
   allow Fatou. The global power bound follows from J_sigma>=
   c_sigma |y|^(1-sigma)-C_sigma, including |y|>=1. Reflecting the hinge
   gives the negative-graph case with the same transport estimate.

4. **BV representatives.** Standard positive mollification preserves
   the one-sided value bound and does not increase total variation.
   It converges at Lebesgue-almost every spatial point. For each fixed
   microscopic cutoff, the full-law deterministic-time endpoint is
   absolutely continuous: conditional on the entire independent finite
   proposal configuration, the final interval after the LAST PROPOSED
   time has independent additive stable kinetic noise with integrable
   characteristic function. The accepted state at that last proposal
   depends only on previous noise and marks. Thus the argument does
   not confuse last acceptance with last proposal and does not need a
   uniform density bound. Tonelli and domination by full occupation
   justify ignoring every spatial Lebesgue-null representative set
   also for stopped occupation. Fatou then passes the graph potentials
   to BV functions. This limit is taken separately for each cutoff;
   the final constants remain uniform.

5. **Arbitrary signs and optimization.** The clamped graphs max(g,c)
   and min(g,-c) have variation at most M. Away from |g|<=2c the correct
   clamp equals g; in the remaining region a tube of radius r<=c/2
   lies in |v|<3c. The checked terminal velocity barrier integrated in
   time gives C c^(sigma alpha), since alpha<1. Combining it with the
   power or logarithmic potential gives exactly BVO4.2--BVO4.3.
   Substitution of the stated c choices yields zeta=
   sigma alpha(sigma-1)/(sigma alpha+1) and the logarithmic exponent
   kappa/(kappa+1), with the stated treatment of larger radii.

## Scope and review provenance

The reviewer read the whole frozen candidate and reconstructed every
step above. The cutoff-law existence/last-proposal density and terminal
velocity barrier are previously reviewed project inputs. The reviewer
also checked the source's use of stopped bounded tests rather than an
unjustified unbounded-velocity Dynkin formula.

This is not a blind review: before the source was written, root proposed
the hinge route, the reviewer checked its sign and positive-velocity
localization, and the reviewer supplied the bounded-velocity-test
observation underlying BVO2. Root then wrote the complete proof; the
present separate review reconstructs that frozen proof and discloses
the shared discussion. No formal proof certification is claimed.

The stationary receiving graph and bounded total variation are extra
hypotheses. No regularity or uniform BV approximation of the actual
conditional mean is obtained. The proof correctly excludes arbitrary
time-dependent BV graphs and does not claim a sigma<1 graph-tube
conclusion from its nonsingular hinge potential. A rough limiting
martingale law is not silently substituted for the explicit cutoff
process used in the representative argument.
