# A spatial receiver bridge improves the finite-core gate in every dimension

Date: 2026-11-04. Author: /root/counterexample.
Status: complete conditional auxiliary theorem; independent audit requested.
Abbreviation: FSR.

FCS rebuilds common-feedback fidelity for the raw full-phase profile
once its NEW-law positive core response is paid. OJC has a stronger
one-jump communication component for SPATIAL readouts in every
dimension. This note connects those exact scopes by a growing
receiver average. The coarse curvature transfers by equality of
uncolored marginals, and the excluded core costs only a finite
receiver-volume term. No old-law curvature budget is inserted into
a new population.

## FSR1. Exact normalized classical premises

Retain FCS's classical all-source interface, fixed compact initial
tagged law with balanced immutable bits, and finite horizon [0,T_+].
The original common field U_alpha and row k satisfy

    (partial_t+v dot grad_x)U_alpha+L_k U_alpha=h,
    lambda<=k<=Lambda,       k(w)=k(-w).

The explicit FCS assumptions on full receiving formulas, class-D
range envelopes, and all true sources/exits remain in force. In
particular this is NOT asserted merely for the continuous limiting
MRP profile without its separate classical/extended-generator
justification.

Use the full normalized AHB/STE deterministic range envelope

    o_alpha(t,z):=dist(U_alpha(t,z),[0,1])
       <=C alpha[1+log(2+|z|)](2+|z|)^alpha,            (FSR1)

on the fixed horizon, as well as a uniform positive phase beta
moment for every actual upper-stable law below. Fix
0<beta<min(1,sigma), and take alpha<=min(beta/8,sigma/4).
The compact initial data and fixed upper stable bounds give that
moment independently of the core radius. FCS's initial and source
range errors are then bounded by C alpha.

For 0<r<=1, let Q^r be FCS's actual tagwise sign law with constant
core l=lambda/2 on |w|<=r and extreme sign control outside it.
Let P^r be its literal common-feedback Markovization, with the
SAME uncolored one-time marginals and the same initial tagged law.
Both rows are in [l,Lambda+l]. Their finite potential proposal rate
is

    M_r=C_(d,sigma) Lambda r^(-sigma).

Retain the positive core response on Q^r itself,

    H_r=E_(Q^r) integral_0^(T_+)
       (e_I h+(1/2)integral_(|w|<=r)
                    (l-k)e_I delta_w^2 U_alpha nu(dw))_+ dt,
    e_I=1-2I,
    Delta_r=alpha+H_r.                                  (FSR2)

If H_r is infinite the lower bounds below are immediate. Assume
it is finite in the proof.

## FSR2. What is already paid on the SAME common law

FCS12--16 and its raw-profile Jensen transfer give

    sup_(t<=T_+) E_(P^r)|clip U_alpha(t,Z_t)-I|
                                               <=C Delta_r. (FSR3)

FCS13 gives on Q^r

    E_(Q^r) integral_0^(T_+) integral_(|w|>r)
                         |delta_w^2 U_alpha(t,Z_t)|nu(dw)dt
                                               <=C Delta_r.

The integrand here is a deterministic NONNEGATIVE function of the
uncolored current phase and the mark. Equality of the uncolored
one-time marginals therefore transfers this integral exactly to
P^r, by truncation and monotone convergence:

    E_(P^r) integral_0^(T_+) integral_(|w|>r)
                         |delta_w^2 U_alpha(t,Z_t)|nu(dw)dt
                                               <=C Delta_r. (FSR4)

This transfer uses no tagged identity and no likelihood comparison.
It would not transfer an I-dependent signed curvature in the same
way. The tagged fidelity (FSR3) has its separate FCS proof and is
not obtained by declaring the tagged marginals equal.

## FSR3. Rescaled finite receiving kernel and the core-hole cost

Put q=1+sigma and nu(dw)=|w|^(-d-sigma)dw. For R>=1 choose

    J_R(w)=j_0 R^(-d-sigma)(1+|w|/R)^(-d-sigma)
          =j_0(R+|w|)^(-d-sigma),
    q_R=integral J_R=C_J R^(-sigma),
    a_R(v)=(1+|v|/R)^(-d-sigma),                        (FSR5)

with fixed j_0>0 below l. The kernel is even, finite, and satisfies
J_R(w)<=j_0|w|^(-d-sigma). Define the common spatial proxy

    m_(alpha,R)(t,x)=|B_R|^(-1)
                         integral_(B_R) clip U_alpha(t,x,y)dy.

For |y|<=R,

    J_R(y-v)>=c R^(-d-sigma)a_R(v).

Binary linearity of absolute deficit hence gives at EVERY source
velocity v,

    integral J_R(w)|clip U_alpha(t,x,v+w)-i|dw
       >=c R^(-sigma)a_R(v)|m_(alpha,R)(t,x)-i|.        (FSR6)

Apply UCT's deterministic even-pair identity on P^r, using its own
source deficit (FSR3). Writing d=|clip U_alpha(t,Z_t)-I|, it reads

    integral J_R(w)|clip U_alpha(t,X_t,V_t+w)-I|dw
       <=q_R[d+o_alpha(t,Z_t)]
         +(1/2)integral J_R(w)|delta_w^2 U_alpha(t,Z_t)|dw
         +integral J_R(w)o_alpha(t,X_t,V_t+w)dw.        (FSR7)

The coarse part of the paired-curvature term is <=C Delta_r after
expectation and time integration, by J_R<=j_0 nu and (FSR4).

Inside the uncharged core |w|<=r, use the true clipped range:

    |delta_w^2 U_alpha|
       <=4+o_alpha(t,X_t,V_t+w)+o_alpha(t,X_t,V_t-w)
                                                    +2o_alpha(t,Z_t).

The fixed-horizon phase moment and (FSR1) pay all these overshoots
uniformly for |w|<=1. Since J_R<=C R^(-d-sigma), this core contributes

    E_(P^r) integral_0^(T_+) integral_(|w|<=r)
                          J_R(w)|delta_w^2 U_alpha|dw dt
                                <=C R^(-d-sigma)r^d.  (FSR8)

Thus the core is charged by its FINITE receiver volume, not by its
singular nu mass. After normalizing (FSR6), its cost will be (r/R)^d.

## FSR4. The full growing receiver overshoot is retained

For clarity, the last term of (FSR7) is not replaced by a fixed-ball
O(alpha) bound. Set w=Ry in its full integral. The elementary estimate

    2+|z+(0,Ry)|<=(2+|z|)R(1+|y|),       R>=1,

together with the phase beta moment and alpha<=beta/8 gives

    E_(P^r) integral_0^(T_+) integral J_R(w)
                    o_alpha(t,X_t,V_t+w)dw dt
          <=C alpha R^(alpha-sigma)[1+log(2+R)].       (FSR9)

Indeed the y density is C R^(-sigma)(1+|y|)^(-d-sigma),
and its alpha moment with one logarithm is uniformly finite for
alpha<=sigma/4. The analogous source overshoot is <=C alpha q_R.

After multiplying by R^sigma as required by (FSR6), the cost in
(FSR9) becomes C alpha R^alpha[1+log(2+R)]. Uniformly for R>=1
and alpha<=sigma/4,

    R^alpha[1+log(2+R)]<=C_sigma R^sigma.

Since Delta_r>=alpha, that whole normalized true-tail cost is
absorbed in C R^sigma Delta_r. Combining (FSR3)--(FSR9) proves
the SAME common-law, time-INTEGRATED spatial fidelity estimate

    E_(P^r) integral_0^(T_+) a_R(V_t)
                    |m_(alpha,R)(t,X_t)-I|dt
                <=C[R^sigma Delta_r+(r/R)^d].          (FSR10)

This holds for every R>=1, with constants independent of r,R,alpha
in the stated range. It is not an endpoint curvature estimate.

## FSR5. OJC's spatial component can retain bounded endpoint speed

Fix a positive terminal interval [T_-,T_+] of nonzero length.
The common-feedback law P^r has a deterministic additive baseline
l and the independent finite potential proposal clock of rate M_r.
As in OJC3, choose

    s_r=c_0/(1+M_r),

with c_0 fixed to fit the common compact incoming phase set and
T_-/2. Uniform upper-stable moments give that compact set for
each tag at every time T-s_r, T in [T_-,T_+].

Refine OJC1's independent additive remainder event to

    sup_(0<=u<=s_r)|R_v(u)|<=1/s_r.

Its probability is still >=1/2 by the same maximal estimate.
It implies |R_x|<=1, so OJC1's inverse-mark and common spatial
density argument is unchanged. The selected annular jump is of
size at most C/s_r, and the incoming velocity is in the fixed
compact set. Therefore this spatial component additionally has

    |V_T|<=C_v/s_r.                                     (FSR11)

Conditioning on no POTENTIAL proposal during that LAST interval
costs exp(-M_r s_r)>=exp(-c_0) and does not bias the independent
additive baseline. No dynamics follows the component. For each
tag its spatial projection has density at least c s_r^q on the
same fixed ball D, and it lies within (FSR11). Full-phase overlap
is neither asserted nor required in d>1.

Choose one fixed K>=max(1,C_v) and put

    R_r=K/s_r.                                          (FSR12)

On the component, a_(R_r)(V_T)>=(1+C_v/K)^(-d-sigma), a fixed
positive constant. For every common Borel spatial readout F in
[0,1], balanced binary linearity now yields

    E_(P^r)[a_(R_r)(V_T)|F(X_T)-I|]>=c s_r^q             (FSR13)

at EVERY deterministic T in [T_-,T_+]. In particular it holds for
the time-dependent common readout F=m_(alpha,R_r)(T,.).

Integrating (FSR13) over this fixed terminal interval and comparing
with (FSR10) gives the exact inequality

    R_r^sigma Delta_r+(r/R_r)^d>=c s_r^q.               (FSR14)

This integration is essential. The coarse-curvature budget (FSR4)
was not incorrectly inserted at a specially chosen endpoint.

## FSR6. Improved all-dimensional core-response exponent

Since M_r=C r^(-sigma), for sufficiently small r one has

    s_r comparable to r^sigma,
    R_r comparable to r^(-sigma).

Formula (FSR14) therefore implies

    r^(-sigma^2) Delta_r+C r^(d(1+sigma))
                                      >=c r^(sigma(1+sigma)). (FSR15)

Whenever d>sigma, the second term is of strictly smaller order
than the right side. Absorbing it for sufficiently small r proves

    Delta_r=alpha+H_r>=c r^(sigma+2sigma^2).              (FSR16)

In particular d>sigma holds for EVERY d>=2 because 0<sigma<2.
This improves FCS's original full-phase exponent
2sigma(1+sigma)=2sigma+2sigma^2 by sigma in those dimensions.

For d=1, OJC already supplies the stronger full-phase conclusion
Delta_r>=c r^(sigma(1+sigma)), so (FSR16) is not presented as an
improvement there. The receiver bridge also applies when d=1 and
sigma<1, but that consequence is dominated by the existing one.

Thus in d>=2 a sufficient closing estimate for this CLASSICAL
finite-core route would now be

    alpha+H_(r_alpha)=o(r_alpha^(sigma+2sigma^2)).       (FSR17)

No such estimate for the positive core response on Q^(r_alpha)
is proved. Classical realization and every original source/exit
must also remain paid as required by FCS. The unrestricted target
is still unresolved.

## Exact dependencies and novelty boundary

- FCS, defect_finite_core_sign_control_source_gate.md,
  2a9c626655b5929c81a4107d760de85779d94f20: the actual Q^r/P^r
  construction, common-law raw source and tagged fidelity, and
  coarse raw curvature on Q^r.
- OJC, defect_one_jump_common_feedback_spatial_overlap.md,
  666f7db8ca258d4d48e317c5272a918585fd1b8a, with independent audit
  counter_audit_one_jump_common_feedback_overlap.md,
  97b941c6be843f195061787ad78cd7c67b41e682: the LAST additive
  one-jump spatial component and exact no-potential-proposal scope.
- UCT, defect_controlled_curvature_uncapped_spatial_trace.md,
  1efa64a567829cba3b575c59c958dcdd58a5fbd6: deterministic even-pair
  receiver identity, reconstructed with the new kernel in (FSR7).
  Its OLD TSC occupation budget is not imported here.
- AHB, ../2026-10-30-window/current_ancient_horizon_curvature_budget.md,
  1f03dfed40ed048469ae409ca9921d6bc36be82c: deterministic range
  envelope and actual upper-stable moments used in the full tail.

The new step is a paid receiver bridge from a full-phase common
profile to a spatial terminal readout on the SAME common law,
using transferred uncolored coarse curvature, a finite core-hole
cost, and a velocity-weighted one-jump component. It does not
provide a core response bound or new full-phase density theorem.
