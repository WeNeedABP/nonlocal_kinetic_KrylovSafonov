# Compact-start controlled fidelity for the same native Bellman fields

Date: 2026-11-15 UTC. Author: `/root`.
The question whether compact deterministic restarts are available was
raised by `/root/spatial_trace` while testing the QSD adjoint current.
Abbreviation: **CRF**, version 1.
Status: new pointwise restart lemma; independent audit requested.
This is near-bit domination by the ORIGINAL clipped profile. It is not
a uniform modulus for the Bellman field and does not close QSD20.

## 1. Exact statement and order of limits

Retain the same CPB/GSM classical field W_j, clipped profile
f_j=clip_[0,1] W_j, all-mark smooth baseline q_s, NLA ground g,
decoder theta_j, future reward Y_j, and NGB fields U_j,F_j,F_j^-.
Here F_j is the limiting NGB upper Bellman envelope, not the original
clipped profile f_j. All times in the assertion precede the common
reward strip (T1,T2); its nonnegative time weight a has integral one.
Set

    H_(j,0)=F_j,       H_(j,1)=1-F_j^-.

For any fixed compact phase set K and fixed pre-reward time strip
0<=s<=T1, there are C_K independent of the classical index and a
nonnegative error e_(j,K)->0 at each fixed alpha such that, for EVERY
(s,z) in that strip times K and i in {0,1},

    H_(j,i)(s,z)
      <= C_K[ |f_j(s,z)-i|+alpha+e_(j,K)+e_theta ].    (CRF1)

The reward smoothing error is e_theta from NLA. The same estimate
holds for |U_j(s,z)-i|. Constants may depend on the fixed horizon,
compact set, structural tuple, ground and reward weight, but not on
individual phase/mark derivatives, a control cutoff, or a control.

More precisely, before taking the Bellman envelope, EVERY actual
NGB finite-annulus, tag-blind predictable original-even control b,
|b|<=lambda/8, satisfies

    E_(s,z)^(g,b)|Y_j-i|
      <= C_K[ |f_j(s,z)-i|+alpha+e_(j,K)+e_theta ].    (CRF2)

The initial law here is the deterministic state z, with fixed bit i.
It is not a conditioning on a zero-mass fiber of the old birth family.
The controlled law is reconstructed from that state by GSM's actual
all-birth construction. Its complete future, all marks and true exits
are retained. The SAME control margin is used once; it is not renewed.

## 2. Which old inputs are pointwise, and which must be restarted

The following exact sources have been reopened for this lemma.

- CPB: `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- RRP v2: `../../2026-11-10-transport/notes/pointwise_folded_comparison_uniform_row_perturbations.md`,
  `af4902ae2fb3a7182a5275638cf8fa503bb8298c`.
- GSM v2: `../../2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`,
  `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`, and its complete root
  audit `e3d268529c3fbc7d441cb5040415586d7461d2a2`.
- AHB: `../../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  `1f03dfed40ed048469ae409ca9921d6bc36be82c`, especially AHB2--3.
- NLA v2: `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
- NGB v2: `../../2026-11-13-continuation/notes/natural_bellman_envelope_and_linear_recent_fidelity.md`,
  `2c07b3240b5265ba83bfe59e03f373e114d57ef8`.

RRP's coercivity is pointwise before the original true box exit.
GSM approximates the same folded selector uniformly over ALL marks
at good senders. Thus on the good set its q_s+b is within the same
lambda/4 total margin. No old occupation measure is needed for this
comparison. GSM constructs each finite-annulus predictable control
from every birth, so the deterministic restart is an existing actual
law and not an unproved martingale-problem selection.

The overshoot and exit bounds must be recomputed for the restarted
law. This is permitted by their actual proofs. AHB2 uses only the
structural upper row bound and the initial phase moment. A deterministic
z in K has a uniform such moment. The pointwise two-anchor range
envelope in AHB3 likewise applies to every path, with its initial
position, velocity and bounded start time entering a structural
C_K. On the fixed strip its first overshoot moment is C_K alpha.
No near-bit initial condition is used in AHB2--3.

For the actual CPB approximant, stop at its OWN original box exit.
Inside the larger approximation box use the uniform error delta_j;
at the true overshoot use the actual global bound
M_j<=C(1+R_j)^alpha. Uniform stable maximal moments give, for all
compact starts and all these controlled rows,

    E O_j <= C_K alpha+e_(j,K),
    P(tau_box<=H) <= e_(j,K).                       (CRF3)

Here O_j is the full stopped raw overshoot. For example the positive
error may contain fixed multiples of delta_j, H h_j and
R_j^(alpha-beta), together with the box probability R_j^(-beta).
The inherited restriction on alpha makes all these powers vanish.
Enlarging e_(j,K) to include any retained original cutoff errors is
harmless. Its uniformity is in s,z,b at fixed K and fixed alpha;
the passage j->infinity still precedes alpha->0.

## 3. Restart the stopped fold with its actual initial error

Fix one start, control and bit. Write

    e=|f_j(s,z)-i|,       D_K=e+C_K alpha+e_(j,K).

Let tau be the minimum of this law's box exit and first gray entry,
including any exit-causing receiving jump. On an initial gray state
e>=1/4; its immediate stopping cost is already bounded by 4e.
Otherwise the exact RRP/GSM stopped fold gives

    H_W(t cap tau)=H_W(s,z)+martingale-K_t
                       +int_s^(t cap tau) a_j(r)dr,
    dK>=c A_W 1_(r<tau)dr,                          (CRF4)

where a_j<=h_j+C alpha^2 and H_W=min(W_j,1-W_j). For either bit,
H_W(s,z)<=e. At a gray exit its actual terminal value is at least
1/4, and at every other stopped endpoint it is at least -O_j.
Consequently the SAME expectation argument now yields

    E K_H + P(tau_gray<=H, tau_gray<=tau_box)
        +E int_s^(H cap tau) A_W dr <= C D_K.        (CRF5)

Only the original initial near-bit number has changed; it is e.
The pointwise original comparison also gives
|T W_j|+|L_(q_s+b)W_j|<=h_j+C A_W before tau. Therefore the total
variation of the stopped raw drift has expectation at most C D_K.
No derivative norm or inverse control cutoff multiplies this bound.

## 4. Uncounted clipping and full product receiving cost

This application needs no count-weighted estimate. In particular it
does not incur a square-root loss from a count/exit product.

The raw drift identity, multiplied by 1-2i, and the raw overshoot
bound imply for the stopped clipped field

    sup_(s<=t<=H) E|f_j(t cap tau,Z_(t cap tau))-i|<=C D_K.       (CRF6)

To check the curvature input, apply the two convex Tanaka formulas
to W_j^- and (W_j-1)^+. Their expected nonnegative compensators are
bounded by the terminal overshoot plus the raw drift variation, hence
by C D_K. Pointwise at a sender, the centered increment of each
convex composition is its slope times delta_w^2 W_j plus the two
nonnegative jump remainders. Since
clip(W)=W+W^--(W-1)^+, this gives

    A_(f_j) <= 3 A_W + R^-+R^+.

The original controlled row has a fixed positive lower bound, so its
actual convex compensators pay the full nu integrals of these two
remainders. Thus

    E int_s^(H cap tau) A_(f_j)(r,Z_r)dr<=C D_K.     (CRF7)

These are original even paired actions; no classical derivative of
the clipping map is presumed. Localized Tanaka formulas and positive
remainder limits have exactly the same scope as CPB/RRP.

Retain NLA's genuinely marked product half
J(v,dy)=g(v)r(y)dy and its even companion. Choose its original small
constant once below the common lower bound for every q_s+b. Its
whole even channel is

    K_even(v,dy)=g(v)[r(y)+r(2v-y)]dy.

For f_i=|f_j-i|, binary affinity gives the exact identity

    int K_even(v,dy) f_i(t,x,y)
       =2g(v)f_i(t,x,v)+(1-2i)L_(K_even)f_j(t,x,v).

The left side is nonnegative and dominates the product-half integral.
The even channel's multiplier relative to nu is structurally bounded,
so |L_(K_even)f_j|<=C A_(f_j). Equations CRF6--7 yield

    E int_s^(H cap tau) int J(V_r,dy)
                    |f_j(r,X_r,y)-i|dr <= C D_K.    (CRF8)

Every receiving velocity is included. A time-integrated statement is
sufficient because the one future reward is integrated against a.

## 5. Deterministic-start natural transform and controlled reward

For this actual original controlled row, let

    V_g^b=L_(q_s+b)g/g,      |V_g^b|<=C.

The full relative Student estimate is uniform in the even row. The
deterministic-start natural prefix density is

    Z_t^(g,b)=g(V_t)/g(v)
                    exp[-int_s^t V_g^b(r,Z_r)dr].    (CRF9)

This is the usual exact ground transform, with initial value one.
It is a true density on the fixed horizon: bounded g, its fixed
positive starting value and the bounded potential make the localized
martingale bounded, so localization can be removed. Since z is in K,
g(v) has a fixed positive lower bound and Z_t^(g,b)<=C_K globally.
The transformed canonical drift and every physical mark are retained.
No comparison of two differently controlled path laws is asserted.

Before the actual stop, keep the endpoint g(V_t), rather than first
bounding it by its maximum. NLA8 is the pointwise receiving inequality

    g(v)|theta_j(t,x)-i|
                  <= C int J(v,dy)|f_j(t,x,y)-i|.

Together with CRF8--9 this gives

    E^(g,b) int_s^H 1_(t<tau)|theta_j(t,X_t)-i|dt <=C_K D_K.

After tau the decoder is bounded by one. Its contribution is at most
C_K H times the original exit probability, which CRF3 and CRF5 pay
by C_K D_K. Thus the COMPLETE unstopped transformed law satisfies

    E^(g,b) int_s^H |theta_j(t,X_t)-i|dt<=C_K D_K.    (CRF10)

Multiplication by the fixed bounded reward weight a and addition of
its uniform smoothing error prove CRF2. This argument is uniform over
all of NGB's finite-annulus controls. It does not require a product
initial receiver, a positive old birth-fiber mass, or a change to the
old control margin.

## 6. Passing to the unchanged Bellman fields

Before reward, NGB's upper cutoff value is the supremum of the same
controlled reward minus a NONNEGATIVE control penalty. Its lower
companion is the infimum of that reward plus the corresponding
nonnegative penalty, equivalently one minus the upper envelope for
the complementary reward. The baseline U lies between them.

For bit zero, CRF2 bounds every controlled reward, hence bounds the
upper value. For bit one it bounds every complementary controlled
reward, hence bounds one minus the lower value. The cutoff-independent
bound passes to NGB's locally uniform monotone limits. This proves
CRF1 for the SAME fields used by GSL/GBC/QSD; no new value field is
defined and no original theta modulus is assigned to F_j.

The conditional full future-work potentials already proved in NGB/GBC
can now be bounded at any compact start by the right side of CRF1.
For example F_j-U_j, the future native curvature, and the pre-reward
jump-bracket potential have this bound, with their original constants.
They remain FUTURE potentials, not instantaneous curvature densities.

## 7. Safe use on a changed compact measure

Because CRF1 is pointwise, it may be integrated against ANY finite
positive measure on the stated compact start set and bit space:

    int H_(j,i)(s,z)dmu
       <=C_K[int |f_j(s,z)-i|dmu
                    +(alpha+e_(j,K)+e_theta) mu(total)].         (CRF11)

This is not an occupation comparison. The raw-profile error on that
changed measure must still be proved. If the measure is obtained by
a small compact spatial translation of a population whose original
f_j error is known, the inherited sharp same-time modulus of the
ORIGINAL profile may pay that change. For a displacement at most rho,
its term has the actual scale

    C rho^(alpha/(1+sigma))+2 delta_j,

on a compact set where the classical approximation to the sharp field
is uniform. This cost tends to zero as rho->0 at fixed alpha; it does
not tend to zero at fixed rho as alpha->0. Its order must be kept.
Other shifts must use their exact inherited kinetic/spacetime modulus.

CRF11 does not give a modulus of F_j at arbitrary gray states, bound
its derivatives, identify an adjoint density, or pay regularization
constants that diverge as rho shrinks. In particular it does not
establish QSD20. It provides the previously unrecorded compact-start
near-bit comparison needed to test such a regularization honestly.

Fixed authorized window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC. The unrestricted target remains unresolved.
