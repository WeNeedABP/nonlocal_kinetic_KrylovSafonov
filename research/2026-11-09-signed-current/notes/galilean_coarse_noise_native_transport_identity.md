# Fixed coarse noise is an exact random Galilean change of the native path

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: GCN.

Status: **written auxiliary identities; independent audit requested**.
The construction preserves the actual law on an enlarged state space.
It does not identify the hidden-parameter mixture with a common Markov
law on the observed phase, and it does not pay the remaining current.

## 1. Exact same-path realization on one physical-mark diagonal

Fix a diagonal terminal parameter `L`, the unchanged actual kinetic law
`Z_t=(X_t,V_t)`, and an independent vector `R` with fixed density `r_H`.
The multiplier `q(t,z,w)` is the same full pointwise row as before.
For `t<L`, put `tau=L-t` and

    Zhat_t=(X_t+(t-L)R,V_t+R),
    Rhat_t=R.                                         (GCN1)

Pathwise,

    dXhat_t=Vhat_t dt,       Delta Vhat_t=Delta V_t.

The enlarged phase `(Zhat,R)` therefore has the exact jump row

    qhat(t,xhat,vhat,R,w)
       =q(t,xhat-(t-L)R,vhat-R,w).                    (GCN2)

It remains increment even and has the original structural lower and
upper bounds. The jump variable and its symmetric truncation convention
are unchanged. `R` is a fixed independent coordinate; it has no jumps
or drift. Conditioned on that coordinate, this is a deterministic
time-dependent bijection of the original path. The same transition rule
on the enlarged state is used for both immutable initial tags.

For the standard reflected kinetic stable noise `N_tau`, independent of
everything else, observing `Zhat_t+N_tau` is exactly the channel

    O_(t,tau)=Z_t+N_tau+D_(-tau)R,
    D_(-tau)R=(-tau R,R),
    k_tau=g_tau * (D_(-tau))_# r_H.                    (GCN3)

The fixed-parameter kernel PDE and its fine face are treated separately
in TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
blob `68c81526cb857e6d7cbc8a123e24260e9ea595f0`. GCN1 does not condition
on `R` in the observation. The coefficient posterior in the copied
current must continue to average the actual `q(t,Z_t,w)` over the full
conditional latent law.

In particular, the phase mixture `Zhat` need not itself be a common
Markov process: its hidden `R` can have different conditional laws under
the two tags at the same observed phase. Erasing this coordinate from
the generator would be an additional unproved step.

## 2. The native classical transport cost is unchanged exactly

For a classical prelimit `W_j` of CPB, define the transformed field

    What_j^R(t,xhat,vhat)
       =W_j(t,xhat-(t-L)R,vhat-R).                    (GCN4)

Let `That=partial_t+vhat dot grad_xhat`. A direct chain rule gives

    That What_j^R(t,xhat,vhat)
      =(partial_t+v dot grad_x)W_j(t,x,v),
    (x,v)=(xhat-(t-L)R,vhat-R).                       (GCN5)

The `-R dot grad_x W_j` from the time derivative cancels the additional
`R dot grad_x W_j` from the transport velocity. Likewise

    delta_w^2 What_j^R(t,xhat,vhat)
       =delta_w^2 W_j(t,x,v),
    L_qhat What_j^R=L_q W_j.                          (GCN6)

At the actual transformed state, `What_j^R(t,Zhat_t)=W_j(t,Z_t)`.
Consequently, stopped at the ORIGINAL true exit `zeta_j`, CPB yields

    E int_0^(T wedge zeta_j)
       (|That What_j^R(t,Zhat_t)|
        +|L_qhat What_j^R(t,Zhat_t)|
        +int|delta_w² What_j^R(t,Zhat_t)|nu(dw))dt
       <=C Delta_j.                                  (GCN7)

No moment of `R`, derivative norm of `W_j`, or derivative of the copy
kernel multiplies this bound. For each fixed finite `R`, the coordinate
change is well defined; GCN5--6 are pointwise identities and their
nonnegative integrals are identical before averaging over `R`.
The original exit is retained with its original overshooting value;
it is not replaced by exit from a fixed box in `Zhat` coordinates.

Every bounded predictable test of `(original path,R)` against the
transport integrand in GCN7 is paid by its supremum norm. The field
`What_j^R` still depends on the hidden coordinate. GCN7 is not a bound
for the untransformed field `W_j(t,Zhat_t)` or for any independently
copied receiving evaluation.

The same no-count observation strengthens FPC's first-source cohort.
Select `E={S<=b,S<=zeta_j}` and retain the prebirth alive indicator
`1_(zeta_j>=s)` in FPC's incoming measure `m_s`, with the predictable
left convention. This selection is made before reading the mark, so
the genuine product receiver factor survives. If the source jump itself
causes exit, set its subsequent pre-exit integral to zero. Write `nu_s`
for this selected receiver measure, retaining the original alive record
and its future exit rule. Then

    int_a^b E_(nu_s) int_s^(T wedge zeta_j)
                    |T W_j(t,Z_t)|dt ds
      =E[1_E int_S^(T wedge zeta_j)|T W_j(t,Z_t)|dt]
      <=C Delta_j,                                   (GCN8)

Raw curvature and actual collision drift obey the same identity. A cohort is a
subpopulation of the original law, so its total nonnegative cost is
bounded without an event-count factor or a division by a time-fiber
mass. For optional normalization the selected cohort mass is at least
FPC's original mass minus `P(zeta_j<=b)`; CPB pays this exit probability.
It is therefore structurally positive once that paid exit term is small
enough. No claim applies FPC's original mass lower bound unchanged after
an arbitrary exit selection.

## 3. Coarse directional scores apply to coefficient fluxes as well

Assume `r_H` is positive with integrable derivatives and

    |D r_H|<=C H^(-1)r_H,
    |D² r_H|<=C H^(-2)r_H.                            (GCN9)

For example one may use the fixed Student density already available
as a genuine dominated source. Set

    A_tau=grad_v-tau grad_x.

Let `eta(dz,dell)` be any finite positive latent measure independent
of `R`, and let `a(z,ell)>=0` be any bounded measurable weight. At a
positive copy age define

    P_a(y)=int eta(dz,dell) a(z,ell)
          int r_H(R) g_tau(y-z-D_(-tau)R)dR.           (GCN10)

Integration by parts in the independent variable `R` gives

    A_tau P_a
      =int eta a int (D r_H)(R)g_tau(y-z-D_(-tau)R)dR,
    A_tau² P_a
      =int eta a int (D² r_H)(R)g_tau(y-z-D_(-tau)R)dR.
                                                        (GCN11)

The identities first hold distributionally; the positive-age kernel
and the integrable derivative majorants justify the displayed versions.
In particular

    |A_tau P_a|<=C H^(-1)P_a,
    |A_tau² P_a|<=C H^(-2)P_a.                         (GCN12)

This includes each tag population AND every positive physical-mark
flux with `a(z,ell)=q(t,z,w)` at a fixed mark. No spatial or temporal
derivative of `q` has been used. Signed source-score colors can be
handled by domination by their finite positive parent measure.

For a binary observed posterior `u=P_1/(P_0+P_1)`, the usual logistic
calculation consequently bounds its first and second `A_tau` derivatives
by `C H^(-1)u(1-u)` and `C H^(-2)u(1-u)`, respectively.
This is an oblique bound; replacing `A_tau` by `grad_v` is invalid.

## 4. The moving derivative supplies no uncancelled transport commutator

The observed directed kinetic operator is

    Dscr=partial_t-partial_tau+v dot grad_x.

Its commutator with the transported coarse direction is exactly zero:

    [Dscr,A_tau]
      =[-partial_tau,-tau grad_x]
       +[v dot grad_x,grad_v]
      =grad_x-grad_x=0.                               (GCN13)

Equivalently, the bounded source-score colors attached to `R` are
passive immutable colors of the enlarged actual law and have the same
directed observation balance. Differentiating `A_tau` in `tau` alone
and retaining only its `-grad_x` term would discard the equal and
opposite observed transport term.

The physical receiving derivative is

    grad_v=A_tau+tau grad_x.                           (GCN14)

The transverse coordinate `a=x+tau v` satisfies `A_tau a=0`, so the
fixed coarse observation gives no smoothing at all in that coordinate.
The independent genuine copy supplies its remaining width. An auxiliary
potential based on the source-score densities must therefore contain a
new signed mechanism; GCN11--13 alone do not control GCN14 or the
physical-mark-diagonal collision current.

## 5. The exact projected spatial martingale and the endpoint obligation

The same invariant coordinate has an actual-path counterpart:

    A_t^L=X_t+(L-t)V_t,       dA_t^L=(L-t)dV_t.         (GCN15)

For `t<L`, a projected mark `h=(L-t)w` has stable compensator

    (L-t)^sigma q(t,Z_(t-),h/(L-t))nu(dh)dt.           (GCN16)

Evenness makes the finite-annulus correction between the original and
projected symmetric truncation conventions zero. Testing a smooth
function of `A_t^L` verifies directly that there is no deterministic
transport drift and no continuous covariance in this projected process.
After deterministic time change

    u(t)=int_0^t (L-r)^sigma dr,

the row is an increment-even, stable-comparable spatial row. In a
smaller filtration one must take its predictable projection; after
conditioning on the initial tag that row may depend on the tag and
on retained history. Its upper/lower bounds and mark evenness survive.
At the endpoint `A_L^L=X_L`.

This identifies a precise possible outside input: a STRUCTURAL lower
overlap bound for the terminal marginals of ANY TWO such spatial laws,
over their potentially different admissible rows and compact initial
states. Ordinary backward Harnack for one common kernel is not that
statement. Neither an occupation estimate nor positivity of a separate
kernel has been substituted for this uniform endpoint overlap.
The inherited terminal-singularity sources are being inspected before
any such endpoint result is used.

## Dependencies and scope

- SFC, `research/legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md`,
  blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`, for the exact genuine
  reflected copy and directed sign convention.
- CPB, `classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`, for the actual native costs.
  GCN5--8 are algebraic transfers of that stated same-field interface.
- FPC, `first_product_source_cohort_native_ledger.md`,
  blob `df7c59b45683c4dee3b570780eceb1469e283adc`, for the literal first
  source disintegration and structural cohort mass.
- KJC, `research/2026-11-05-native-overlap/notes/krylov_jump_fixed_coarse_observation_bound.md`,
  blob `d04166987096e25f7355897635a806a557d066f1`, already studied this
  transported fixed-coarse direction for a different Gaussian
  coefficient-potential telescope. Its family-specific summability
  is not being promoted to the current native inequality.

The unrestricted target remains unresolved. The new concrete facts are
the exact enlarged native law, unchanged absolute transport payment,
coarse flux-score identity, and the precise projected endpoint question.

Version record: v1, blob `f138eb45d78b582b1d0d0c6842014952f8414774`, is
preserved in `../versions/galilean_coarse_noise_native_transport_identity_v1.md`.
The present version makes the original prebirth alive flag, source-jump
exit convention, and paid cohort-mass subtraction in GCN8 explicit,
as requested in independent review.
