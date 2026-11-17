# A geometric-density Hellinger score payment in one physical direction

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **HSC27**, version 1.
Status: complete scalar auxiliary identity and inequality; independent
audit requested. No full nonlocal rectangle or target theorem is claimed.

BSC refutes one Brier coefficient-bit completion. The geometric density
sqrt(P_0 P_1) has an additional Gaussian property that the Brier ambiguity
density does not: its log-Hessian has the same lower bound as the two
colored densities. This gives a full scalar score payment without a
logarithmic risk loss. The resulting leverage clock, covariance directions,
and any physical exits must still be priced.

## 1. Same-prior positive Gaussian mixtures

Let an arbitrary finite prior of mass at most one carry its original
bit I, latent state Z and a bounded positive scalar coefficient label
lambda<=a_lat<=Lambda. The coefficient can depend on retained latent
history. Add independent Gaussian noise with positive covariance Gamma.
Set

    P_i=mu_i*p_Gamma, N_i=(a_lat mu_i)*p_Gamma,
    A_i=N_i/P_i, i=0,1,
    h=sqrt(P_0 P_1), H=int h,
    D=(A_0+A_1)/2, G=sqrt(A_0 A_1), Delta=A_1-A_0,
    Q=int h(D-G), H_a=int hG=int sqrt(N_0 N_1).       (HSC1)

Zero-mass colors make every displayed affinity zero and can be omitted.
Otherwise the Gaussian mixtures are strictly positive. We have

    lambda<=A_i<=Lambda, Q>=0,
    lambda H<=int hD<=Lambda H,
    0<=Q<=Lambda H, H_a<=Lambda H.                  (HSC2)

All priors and labels in these definitions are the SAME ones. No
coefficient is sampled independently of the actual phase or color.

Let a prime denote one fixed physical derivative direction
`partial=L^T grad_y`, and put

    kappa=L^T Gamma^(-1)L,
    d=(log P_1-log P_0)',
    g=(log h)'=(log P_0+log P_1)'/2,
    l=(log A_1-log A_0)'.                            (HSC3)

The auxiliary unit heat acts in that same direction on all FOUR linear
numerators P_i,N_i, holding the latent prior and label fixed.

## 2. Geometric-density Fisher estimate

Gaussian posterior differentiation gives

    (log P_i)''>=-kappa,
    (log N_i)''>=-kappa.

Both N_i are positive Gaussian mixtures because a_lat is positive.
Taking the arithmetic mean of the first two log-Hessians gives

    (log h)''>=-kappa.

Since h is integrable, cutoff integration by parts yields

    int h g^2=-int h g'<=kappa H.                   (HSC4)

No prior spatial or velocity moment is required. One precise cutoff
justification takes chi_R=psi_R^2, bounds the boundary term
`int chi_R' h g` by half the truncated Fisher integral plus
`C R^(-2)int h`, and then lets R increase. This first proves Fisher
integrability. Repeating the identity with that integrability removes
the boundary term and gives the displayed sharp coefficient.
The same argument applies to sqrt(N_0N_1).

The absence of a binary-risk logarithm in HSC4 is specific to the
geometric density. In particular h is not being replaced by P U.

## 3. Exact physical and coefficient-heat identities

Suppose at the observed level the physical colored diffusion flux is
N_i=P_i A_i in this direction. The backward copy subtracts theta P_i,
where 0<=theta<=lambda/4. Let J_H be copy-minus-physical Hellinger
current. Two integrations by parts give exactly

    J_H=-(1/4)int h[(Delta'+Delta g)d+(D-theta)d^2]. (HSC5)

For clarity this is a local scalar flux identity. Applying it to a
small-mark reduction of the original nonlocal row requires keeping
that reduction's remainder and EVERY other physical mark.

The auxiliary coefficient-potential derivative is

    -partial_tau Q
       =(1/4)int h[G l^2+2d(G l-Delta')-(D-G)d^2]. (HSC6)

Here the coefficient fields are posterior means of fixed latent labels;
one must not differentiate an unrelated physical coefficient in time.
An explicit reconstruction is useful. For general beta in (0,1), let
alpha=1-beta, h_beta=P_0^alpha P_1^beta, G_beta=A_0^alpha A_1^beta,
f_beta=alpha A_0+beta A_1-G_beta, and
g_beta=alpha(log P_0)'+beta(log P_1)'. Then

    J_beta=-alpha beta int h_beta[
           (Delta'+Delta g_beta)d
                       +(beta A_0+alpha A_1-theta)d^2],
    -partial_tau int h_beta f_beta
       =alpha beta int h_beta[
           G_beta l^2+2d(G_beta l-Delta')-f_beta d^2]. (HSC7)

The Hessian of f_beta contributes
`alpha beta G_beta l^2`; its first derivatives give the cross term.
At beta=1/2 this is HSC5--6. No sign is inferred by subtracting two
separate upper bounds for powers.

Subtracting half of HSC6 from HSC5 gives the exact completion

    J_H-(-partial_tau Q)/2
       =-(1/8)int hG(l+d)^2
        -(1/4)int h(D/2-theta)d^2
        -(1/4)int h Delta g d.                    (HSC8)

Unlike the Brier coefficient-bit completion, the remaining total score
is directly controlled by the geometric-density Fisher estimate.

## 4. An all-contrast scalar score bound with retained energies

Since D/2-theta>=lambda/4, Young's inequality in the exact form

    |Delta g d|<=lambda d^2/8+2 Delta^2 g^2/lambda

and HSC4 imply

    J_H <=-(1/2)partial_tau Q
          -(1/8)int hG(l+d)^2
          -(lambda/32)int h d^2
          +[(Lambda-lambda)^2/(2lambda)] kappa H.  (HSC9)

This inequality permits every fixed ellipticity contrast. It contains
an explicit leverage clock, not an unpriced small error. No smallness
of the density exponent or of the original coefficient oscillation
has been assumed.

The two negative squares are exact positive-channel heat energies:

    partial_tau H_a=(1/4)int hG(l+d)^2,
    partial_tau H=(1/4)int h d^2.                  (HSC10)

Therefore HSC9 can equivalently be kept as

    J_H <=-(1/2)partial_tau(Q+H_a)
                  -(lambda/8)partial_tau H+C kappa H,
    Q+H_a=int hD.                                (HSC11)

The Fisher matrices of H and H_a under all constant observation
directions are positive semidefinite. The potential Q need not be
heat-monotone. HSC10 is useful for orientation bookkeeping; it does
not justify an arbitrary covariance-order substitution for Q.

## 5. Fine faces, original populations, and what remains

If B=int P_0P_1/(P_0+P_1) is the SAME observation's Brier risk, then
Cauchy--Schwarz and total mass at most one give

    H=int P sqrt(u(1-u))<=sqrt(B).                 (HSC12)

All three bounded-label affinities in HSC1 consequently have a
vanishing fine face whenever that actual Brier risk vanishes.
There is no division by a density exponent p-1 in this degree-one
calculation. It can be used on the full continued q_s population
with its own same-phase fine estimate. No new expanded gray killing
is intrinsic to HSC1--12.

If a hard stop IS introduced, its color-i first variation is
`(1/2)sqrt(P_(1-i)/P_i)`. Total killed mass does not bound this
unbounded derivative. A bounded soft hazard gives a risk-proportional
loss by homogeneity, as in BCC17, but its own fine-face and physical
clock costs must then be retained. Neither kind of stopping is free.

The remaining closing obligations are substantial:

1. The true small-mark matrix is tensor-valued, and the kinetic copy
   covariance changes in multiple directions. HSC9 is a scalar fixed-
   direction theorem. A positive decomposition must preserve the exact
   same-prior labels and account for all resulting directions.
2. The normalized cutoff coefficient changes with the mark scale.
   Its full derivative and all original medium/large marks remain.
3. The explicit kappa H clock becomes critical under the kinetic
   physical/noise scaling. It has NOT been telescoped to a single
   fine edge or absorbed by the native width budget.
4. Fine/coarse physical faces, original source records and any exit
   debit must be checked in one complete actual-law rectangle.

Thus this resolves a scalar density-score payment that fails for the
specific Brier potential in BSC. It is not a resolution of the exact
repository problem.

## Provenance

- BSC27 v1, `alternative_coefficient_bit_score_gaussian_overlap_countertest.md`,
  `e75cb8bc2feddc02a91a5f5df781fd7a7b57de7f`, supplied the reason to
  change the entropy and potential together.
- BCV27 v1, `alternative_centered_coefficient_bit_and_semiconvex_score_identity.md`,
  `26a80737e803e717c29fc3b48f445d21c3d0dee7`, for the distinction between
  positive Gaussian channel densities and a signed potential derivative.
- BCC27, `root_binary_coefficient_centering_and_exit_payments.md`, for
  the general concave-risk transform and bounded-hazard scope.

Root derived HSC4--9. alternative_route independently reconstructed
HSC7--9 before this freeze and identified the exact positive heat
energy HSC10. A separate written audit is requested at these bytes.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
