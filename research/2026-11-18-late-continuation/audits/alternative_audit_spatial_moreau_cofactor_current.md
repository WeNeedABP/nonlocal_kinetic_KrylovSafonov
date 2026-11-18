# Independent audit of SMF31: smooth full-Moreau cofactor source work

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Reviewed source: `notes/communication_spatial_moreau_weighted_fan_source.md`,
SMF31 v2, blob **9a9f6cdb777bab068a06433387de8bbd9e3ad9cb**.
Verdict: **NO_GAP_FOUND under its stated globally smooth unique
actual-minimizer and justified differentiation/integrability hypotheses**.
No rough or nonunique-contact passage is certified.

## 1. Exact source and the ordinary weighted fan

At the joint minimizer, the envelope first derivatives are precisely
the first derivatives of h at (Y,V). Therefore
`U_t+V U_x=Th(t,Y,V)` has no displacement commutator. Nonnegativity
of h supplies both gradient-square bounds, and semiconcavity gives
`U_cc<=2b`. Holding Y fixed in the minimizing comparison retains
every velocity receiver and gives the stated full negative-curvature
bound. Thus the new actual fan's ordinary height and source estimates
are derived on its own law rather than transferred from the old fan.

The polynomial height estimates follow from the sublinear upper
drift and `U_c^2<=4bU`. Conditional moment bounds at each initial Z
also justify the prior-weighted estimates. In the J-height equation,
the mixed term is bounded by `sqrt(2/(b delta)) JU`. The original
parameter Stein identity pays EJ using only the endpoint's ordinary
height moments. Gronwall consequently gives SMF11 at each fixed
delta, with its displayed exponential cost. All these identities
are interpreted with the smooth-stage integrability assumptions;
there is no differentiation of a parameter-dependent stopped map.

The time-dependent-radius term has sign `-delta' U_x^2/2`.
Completing its square gives SMF16, and Cauchy gives SMF17.
The matrix semiconcavity determinant gives exactly
`Y_x V_c>=2b delta V_x^2`, including the possibly degenerate case
Y_x=0. The two initial-parameter derivatives of Y are correctly
distinguished: `Y_x J+Y_c` without conditioning and `Y_x W` when
the terminal center is held fixed.

## 2. True minimizing-position floor

On the freshly specified Gaussian-prior law, ordinary polynomial
moments remain finite from the anchor competitor. The bridge
conditioning is the same paid drift as in BRF31, already audited.
At the two remote endpoints its height bound is independent of
delta, so the mean displacement from X to Y is at most
`C sqrt(delta) R`. Choosing one sufficiently small fixed delta and
then a sufficiently large finite R preserves the outward endpoint
probability. The conditional map from the initial center to Y has
derivative `Y_x W>=0`; its ordinary smooth area formula therefore
gives SMF25 with the full Gaussian price. This is a true minimizing-
position current at the smooth stage. It is not a claim about a
completed nonunique map in a native limit.

## 3. Complete cofactor algebra

I reconstructed the source identity directly. Write
`q=U_x`, `p=U_c`, `A_*=1-delta U_xx`,
`D_*=U-delta q^2/2`, and `F_*=U+delta q^2/2`.
Spatial Stein integration applied to Uq and q gives SMF27--28.
The bounds use `delta q^2<=2U`, so the resulting weighted true-Y
mass and height are finite at fixed delta.

Differentiating the exact material equation gives the displayed dq.
Applying Ito to `W F_*` leaves, before the two Stein integrations,

    W(H+delta q H_x)
      +a^2 W(U_cc+delta q q_cc+delta q_c^2)
      +V_x W D_*+Q F_*/t.

The first two terms transform exactly as SMF30 because
`q_cc=partial_x U_cc`. The last feedback term satisfies SMF32,
since `V_x=-p_x/(2b)` and `partial_x D_*=A_*q`.
Combining them gives SMF33 with the signs shown. In particular the
ordinary grouped term is `delta E[s q(H+a^2 U_cc)]`; no separate
absolute estimate for H or U_cc is needed.

The semiconcavity determinant is equivalently

    A_*(2b-U_cc)>=delta U_xc^2.

This proves the crucial UPPER diffusion bound SMF31, the direction
required when estimating the negative receiving source. No division
by A_* and no hidden nondegeneracy assumption is used.

## 4. Grouped score work and the receiving estimate

For `G=H+a^2 U_cc`, the available pointwise bound is
`G_+<=C(1+U)`. In the Ito formula for
`(1+U)^m(1+Z^2+C^2)^n`, the G coefficient is positive. All other
terms contain only polynomial U,Z,C factors and U_c, whose square
is bounded by 4bU. Their absolute expectations are bounded by the
already established higher moments. Nonnegativity of the terminal
Lyapunov function bounds the negative weighted G integral by its
initial moment, positive G integral, and these remaining terms.
For sufficiently large fixed m,n this pays SMF34 because the warm
time score s is a fixed linear function of Z and C.

Now integrate SMF33 from t_0 to T. The terminal `E[W F_*]` is
nonnegative and is discarded with the correct sign. SMF27--28 pay
the weighted height and mass, SMF31 pays the diffusion from above,
and SMF34 pays the grouped score work. The remaining term
`Q F_*/t` is at most `2JU/t_0`. This proves SMF35 at a single fixed
delta, with the original actual receiving integral at (Y,V).

## 5. Scope and an optional compact-prior refinement

The conditional same-Y native decoder comparison would indeed
contradict the positive current floor using SMF35, if all its native
and selector hypotheses were supplied. Section 9 correctly excludes
the unproved rough/nonunique-contact passage and any source-box
extension. GPU31 separately identifies why EVERY-center global
uniqueness is already a strong semiconvexity condition for a
complementary pair; it cannot be inferred from smooth native data.
The completed contact gap must retain its true receiving defect.

There is a harmless optional simplification of the prior in SMF34.
On the original compact cos-squared prior one may instead use

    (1+U)^2 [1+zeta(Z)^2+C^2]

as the ordinary Lyapunov function. Z is frozen, so no derivative of
its score is taken in Ito. Its finite second moment and the uniform
conditional-in-Z height moments pay all other terms. On a warm
strip its G coefficient dominates `|s|sqrt(U)`. Thus a compact-prior
version is available by the same proof, but this audit verifies v2's
fresh Gaussian law exactly as written and does not transfer laws
silently.
