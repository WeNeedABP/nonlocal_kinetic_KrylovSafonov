# Audit of GST34's single space-time source constraint

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate read in full: `notes/root_single_spacetime_own_height_constraint.md`,
exact Git blob **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**.
Outcome: **NO_GAP_FOUND in the stated finite-stage construction,
occupation-height and passive-wedge scope.** The surviving global
dual sign is not resolved by this audit.

The auditor authored PTS34/GOT34, which are declared dependencies,
and therefore this is an independent review of GST's new global
space-time constraint and noncausal fixed-point extension, not an
independent re-audit of the complete dependency graph. Complete
GOT34, PTS34, TDP34, TNF34, QFF34 and SWQ34 were read, with the
matching prior audits and original ODP/ZDH sources as recorded there.

## 1. The exact dual and penalty factors

For `b=(T-t)s_M delta^2 W_j`, both admissible interval margins are
at least lambda/2. Thus the scalar support-function dual in G5 is
coercive whenever b is nonzero in the actual space-time source L1
space. Its right derivative at zero gives the inequality constraint;
a positive minimizer permits the zero-constraint tie interpolation.
The multiplier is one NONNEGATIVE number. No source- or time-dependent
multiplier remains in this dual. Adding an allowance d contributes
exactly tau*d, as in G6.

The derivative of the objective is c/2, that of the quadratic
regularizer is eta*r0*u, and that of `(beta/2) A_+^2` is
`beta A_+ b/2`. Hence G8 has exactly the displayed denominator
`2 eta r0` and scalar `tau=beta A_+`. Comparison with zero gives
`A_+ <= sqrt(2 C_J/beta)`; comparison with a hard-feasible maximizer
gives the first G11 estimate. No limit of selected controls is needed.

The posterior continuity estimate is applied on the actual source
carrier: `s_M M=M_0-M_1`. Splitting this signed measure difference
before the row difference gives G9--10. The monotone scalar root
has slope at least one after moving its right side to the left, so
the displayed root Lipschitz comparison is valid even at A=0.
All constants may diverge as finite-stage regularizations are removed.

## 2. Compactness of the noncausal positive map

The closed convex domain is the L1 space-time class of positive pairs
supported in the fixed phase box with slice masses at most p_i.
It is closed: from L1 convergence, a subsequence converges in spatial
L1 for almost every time, retaining the mass bounds. It is bounded
by T(p_0+p_1). The positive uniformized bracket in G12 and

    exp(-L0 t) p_i + int_0^t exp[-L0(t-s)]L0 p_i ds = p_i

show that G13 preserves this domain. Integrated rate-measure
Lipschitz continuity, followed by positive-propagator contraction,
gives continuity of Phi in the required L1 space-time norm.

The compactness argument does not require continuity of a rough
killed heat kernel. For a uniformly tight bounded family of source
measures, its FREE kinetic stable evolution at elapsed ages at least
epsilon has a compact L1 space-time family. On compact source
parameters this follows from L1 continuity of the explicit positive-age
free kernels, including the moving time indicator. Finite L1 nets
and bounded measure mass give total boundedness of their integrals.
The omitted ages below epsilon have integrated L1 norm at most
epsilon times the input total variation. This estimate remains valid
for time atoms, including an exit-time atom.

For the killed immigration evolution, the exact strong-Markov
representation is free evolution minus free evolution of its TRUE
exit measure. The total exit mass is bounded by all initial and
immigrant mass. These exit measures are uniformly tight: the spatial
exit lies on the bounded spatial boundary, while an arbitrarily large
velocity overshoot requires a baseline jump exceeding the overshoot
minus the fixed velocity box radius. The original stable compensator
bounds its mass by C V^(-sigma) times the bounded live mass-time.
Continuous exits have bounded phase coordinates. Thus both signed
pieces have the compactness just proved. The possible total variation
discontinuity of the initial atom at time zero is irrelevant in the
space-time L1 topology.

Schauder therefore applies to the actual map G13. Once its deterministic
flow and scalar are frozen, the row is an ordinary common Borel row
with additive constant baseline and finite annular proposals. The
linear interlaced killed law is unique and satisfies the same mild
equation, identifying the fixed point with its actual live cohorts.
The global fixed-point dependence is not conditioning on future
random outcomes.

## 3. Native occupation, fine face, and exits

The `(T-t)` factor in G4 is exactly the Fubini factor obtained by
integrating stopped Dynkin from zero to each deterministic t and then
integrating t over [0,T]. Thus the source allowance has cost d/alpha
in integrated height. The literal stopped height is nonnegative, so
discarding its post-exit frozen contribution gives the LIVE occupation
height bound G16 with the correct coefficient A T^2/2.

QFF's deterministic good-core separation is pointwise in time; only
its bad mass uses the own-height source. It can therefore be integrated
using G16 without any pointwise-in-time height estimate. The additional
allowance contributes exactly the fine cost in G18. The live exit
measure is retained, and the bounded first variations/global L1
Lipschitz property of quadratic overlap give G19 even for a time atom.
The SWQ initial face needs only the original two anchors. No later
compact-mass assertion is borrowed from the old ODP law.

## 4. A useful scope observation, not an extra inherited resource

One can choose the SWQ closing time at most T/2. On the conservative
continuation of the SAME frozen row, the raw passive quadratic
uncertainty is nondecreasing by Markov data processing. If its
occupation is bounded by C alpha plus the true exit error, then

    M_raw(T/2) <= (2/T) int_0^T M_raw(t)dt.

The integrated native classifier error gives that occupation bound.
This may support a separately justified passive-posterior energy
estimate on the whole shorter wedge. It is NOT a pointwise native
height estimate and does not restore the old W square-work or
inverse-power source ledger. Those statements remain outside GST.

The exact tail comparison still contains the single global positive
parallel mode. This audit supplies no sign or multiplier bound for it.
