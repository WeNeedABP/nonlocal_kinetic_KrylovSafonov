# High safe contrast forces normalized angular curvature to diverge

Date: 2026-10-29. Author: /root/coupling.
Status: written proof, awaiting separate review. This is a necessary condition
for the PCS/PSR safe projective generator criterion, not a PDE obstruction.

Dependencies: `coupling_fixed_shape_full_obstruction.md`, especially the
fixed-ratio favorable-control estimates, and the exact PCS/PSR definitions
in `../2026-10-28-continuation/coupling_pair_strict_log_power_equivalence.md`.

## NCO. Statement

Fix sigma in (0,2), lambda>0 and K<infinity. There is a finite constant
C(sigma,lambda,K) such that, if Lambda-lambda>=C, no periodic C2 angular
function psi with

    0 < M:=osc(psi),        ||psi''||_infinity <= K M

can make the PCS/PSR safe log-generator strictly negative at every finite
ratio, with any of its admitted state-dependent actions. The same assertion
holds for a non-strict negative uniform margin formulation.

Equivalently, along any sequence of successful strict profiles with
Lambda_n/lambda tending to infinity at fixed sigma,lambda,

    ||psi_n''||_infinity / osc(psi_n) -> infinity.       (NCO1)

The amplitudes themselves must also tend to infinity, by the inherited
global-minimum oscillation bound. Thus arbitrary safe contrast would require
both amplitude growth and increasing curvature relative to amplitude. This
is stronger than ruling out any one fixed shape.

## Proof

Suppose otherwise. Choose successful profiles psi_n at contrasts
c_n=Lambda_n-lambda tending to infinity, with M_n=osc(psi_n)>0 and
||psi_n''||<=K M_n. Add constants so min psi_n=0 and put

    e_n=psi_n/M_n.

Then min e_n=0, max e_n=1, and ||e_n''||<=K. Since the periodic derivative
has zero mean, it vanishes somewhere; the period length is two, so
||e_n'||<=2K. Arzela--Ascoli supplies a subsequence converging in C1 to a
periodic C1 function e, still with minimum zero and maximum one. No C2
regularity of the limit is needed.

The function g(z)=e(theta(z)) is bounded, continuous and nonconstant.
By the midpoint-concavity argument in FSO, it has a strictly positive
centered increment at some finite z0 and nonzero mark. Continuity then
supplies a compact mark interval E away from zero, of positive length, and
delta>0, such that

    [g(z0+S0 eta)+g(z0-S0 eta)-2g(z0)]/2 >= 2 delta

on E, where S0=S(z0). Uniform convergence of e_n implies that the same
centered increments of g_n=e_n composed with theta are at least delta
there for all sufficiently large n. In particular there is a fixed P>0
with

    integral (Q_(g_n))_+ |eta|^(-1-sigma) deta >= P.    (NCO2)

At this one fixed z0, C2 norms of g_n on bounded mark sets are uniformly
bounded; their global values are in [0,1]. The small-mark Taylor estimate
and the bounded large-mark estimate therefore give uniform constants for
both favorable-control quantities used in FSO:

    sup_(r!=0) (-q_(g_n)(r))_+ / |r/S0|^sigma <= C,
    integral (-Q_(g_n))_+ |eta|^(-1-sigma) deta <= C.

The deterministic angular derivative is uniformly bounded as well. The
fixed baseline H0=log S has finite corresponding constants at z0. Thus,
for every admitted action and every sufficiently large n,

    L_(H_n)(z0,action)
             >= c_n(M_n P-J)-C0-C1 M_n,                (NCO3)

where H_n=log S+M_n g_n and J,C0,C1 are independent of n and of the action.

Finally the global-minimum calculation gives the necessary inequality

    c_n < C_sigma exp((1+2sigma)M_n),
    C_sigma=sigma^2 2^(sigma-1)/(1+sigma).

Since c_n tends to infinity, M_n must tend to infinity. For large n,
M_n P-J >= M_n P/2. The right side of (NCO3) is then positive because
c_n tends to infinity. This contradicts success of the profile at z0 and
proves the finite ceiling for each K.

To obtain the full limit assertion (NCO1), if the normalized curvature did
not tend to infinity it would have a bounded subsequence, to which the
proved ceiling applies.

## Exact limitation and next action

This result does not forbid profiles with narrowing angular layers and
contrast-dependent geometry. It also does not assert a numerical rate for
the required curvature growth. It identifies an essential design feature
that previous fixed Fourier-resolution/amplitude searches cannot supply
uniformly: normalized curvature must become unbounded.

The next analytic test is a family with layer width tending to zero, retaining
the full stable mark integral and the glued projective tail. Numerical
collocation at a fixed angular resolution cannot certify that family.
