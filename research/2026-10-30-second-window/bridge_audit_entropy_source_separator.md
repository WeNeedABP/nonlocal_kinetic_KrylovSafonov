# Independent audit: entropy-budget separation by one smooth source

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `geometry_entropy_budget_source_separator.md`, corrected frozen
Git blob `d0575f35bc9fef3e9cda27090731bcdd3b743b9d`.
Status: **NO GAP FOUND after repairing the compact-phase FPS interface.**

## ENSA1. Smooth mismatch and the uniform scalar overlap

Scalar tagged spatial densities are strictly positive for positive
time: their position noise is a scaled isotropic stable density, which
is a positive Gaussian mixture. The prescribed nonzero tagged initial
measures preserve positivity. On an interior time band, initial compact
containment gives a uniform positive overlap for the inherited family.
Thus kappa=integral eta min(h_0,h_1)>0.

Finite Radon occupation measure approximation, or ULC, produces smooth
0<=g_j<=eta with baseline mismatch A_j tending to zero in mean.
The mismatch is bounded by L=integral eta. Under the scalar law,
g_j h_0+(eta-g_j)h_1>=eta min(h_0,h_1) pointwise, so its mean b_j is
at least kappa for EVERY soft classifier. No convergence under the
scalar law is required.

The backward-source potential fixes the initial conditional scalar
expectation. For every law with the same initial tagged distribution,
E_Q F_j=E_Q A_j-b_j. Its payoff norm is at most L, independently of
the source complexity.

## ENSA2. Quantitative entropy and density lower bounds

For 0<a_j<L, convexity on [0,L] gives
E_P exp(theta A_j)<=1+(exp(theta L)-1)a_j/L. Entropy duality with
theta=log(L/a_j)/L then has a logarithmic normalization at most log 2.
Approximate scalarization |E_Q F_j|<=epsilon<kappa forces

    H(Q|P)>=[(b_j-epsilon)/L]log(L/a_j)-log 2.

For a_j=0, no absolutely continuous Q can have the required positive
mismatch expectation. Rearrangement proves that one sufficiently large
fixed j separates the entire same-initial-law entropy ball H(Q|P)<=H_0.
The choice of j is uniform over that ball.

Holder gives E_Q A_j<=||Z||_p L^(1/p)a_j^(1-1/p), and a density upper
bound gives E_Q A_j<=B a_j. Thus the stated norm and barrier lower
bounds follow with b_j-epsilon. These are not lower bounds for enriched
research costs, which cannot be inferred by reversing a one-sided
likelihood cost-transfer estimate.

## ENSA3. Repaired compact-phase interface

The original FPS theorem only accepts compact phase probes, while a
backward spatial-source potential is generally noncompact. The initial
ENS draft applied FPS directly; this audit identified the scope gap.
The corrected source now uses the following explicit repair.

Take zeta_R(t,x,v)=zeta((x-tv)/R,v/R). Its kinetic transport derivative
vanishes exactly. Stable scaling gives

    ||L_m zeta_R||<=C R^(-sigma),
    integral |Delta_w zeta_R|^2 nu(dw)<=C R^(-sigma).

For psi=zeta_R phi, the product formula is

    A_m psi=-zeta_R d+phi L_m zeta_R
                      +m integral Delta zeta_R Delta phi nu.

BSP's uniform first-increment square energy bounds the cross term by
C R^(-sigma/2), uniformly in j. Hence both ||psi|| and ||A_m psi||
are uniformly bounded, although derivatives need not be. Each fixed
j,R is smooth with compact phase support and falls within FPS.

The omitted initial and source pieces have expected absolute value
at most C R^(-beta), by the common maximal phase moment. The kinetic
cutoff is paid since |X_t-tV_t|<=|X_t|+T|V_t|. Thus, for all actual
structural laws under consideration,

    E|F_(j,R)-F_j|<=C[R^(-beta)+R^(-sigma/2)].

One fixed large R makes this at most any chosen epsilon<kappa/2,
independently of j. Exact FPS scalarization of the compact tagged pair
then gives approximate scalarization of F_j. Its bounded continuous
path payoff passes to the fixed-family limit, so the corrected density
barrier bound is (b_j-epsilon)/a_j. That is enough for both the barrier
and entropy divergence conclusions. No direct noncompact FPS use
remains in the frozen corrected source.

## ENSA4. Consequences and limits

FME's full-mark variations have uniform relative entropy and preserve
the baseline initial law, so one fixed source has negative residual
under all their limiting laws. ULC gives the analogous uniform negative
residual inside any one fixed enriched-cost class by matching-law
approximation directly. FPS may still scalarize each fixed source at a
source-dependent cost. The note therefore identifies a necessary growth
of likelihood entropy/barriers, not a contradiction to FPS or a full
kinetic regularity conclusion.
