# The rational observation pays the initial physical-time edge

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: auxiliary proof, independent audit pending. Same ADDITIVE law
as SDE in `stable_diagnostic_labeled_entropy.md`; no unrestricted-row
extension is asserted.

## STE1. Strengthened statement

Retain SDE1--2, but allow accepted births from physical time zero.
Use exactly RDG's fixed current-velocity rational observation

    p_R(v)=c_(d,R)(R^2+|v|^2)^(-(d+3)/2), R>0.

For `sigma=2alpha in (0,2)`, set

    beta=alpha/(1+alpha)=sigma/(sigma+2).

Then the SAME complete-non-A-clock-labeled, exact-base entropy obeys,
for all sufficiently small `h>0`,

    D_ext(h,0)<=C_(R,T)+C_T h^beta log(1/h)+C_T h.       (STE1)

Thus it is uniformly bounded for `0<h<=1` with no source start-time
margin, no moment of the initial state, and arbitrary actual
history/endpoint acceptance satisfying SDE2. Fixed rational observation
is crucial for the proof below; arbitrary velocity observation is
not claimed in this strengthened initial-edge theorem.

The result also holds for SDE7's deterministic time-dependent additive
tilts, using a Gaussian subclock and retaining the split labels until
the final convexity step.

## STE2. Scaled clock inverse moment

At every `t>0`, use the separated past bands
`I_1(t)=[0,t/4]`, `I_2(t)=[t/2,3t/4]` and let `M_t` be the minimum
of their total Gaussian clock masses. Put

    H_t=diag(t I_d,I_d),  S_t=H_t Sbar_t H_t.

The weighted two-band Jensen argument in SDE2, now with normalized
time `r/t in [0,1]`, gives the numerical matrix lower bound

    Sbar_t>=c_0 M_t I_(2d).

The lower small-q clock intensity and the Laplace formula give, for
each fixed `T`,

    E M_t^(-1)<=C_T t^(-1/alpha), 0<t<=T.

For the truncated clock this follows by splitting the Laplace integral
at `1/q_0`: the low-u part is at most `1/q_0`, while the high-u part
is bounded by `integral_0^infinity exp(-c t u^alpha)du`.
The first constant can be absorbed into `C_T t^(-1/alpha)` on this
finite interval. Consequently the spatial block of the inverse full
phase covariance satisfies

    E ||(S_t^(-1))_(xx)||<=C_T t^(-2-1/alpha).           (STE2)

This is a Schur-complement inverse block, not the inverse of `S_xx`
alone. Keeping it is essential because the full phase, including
current velocity, is observed.

## STE3. Split the forced endpoint translation between two noises

Conditional on the complete non-A clock and all other latent means,
the observed endpoint is the sum of one full-phase Gaussian `Z` of
covariance `S_t` and an independent current-velocity noise `(0,U)`,
where `U` has density `p_R`. A forced A increment `w` at age `l`
translates this output by `(l w,w)`.

To compare the translated and untranslated observed laws, translate
the Gaussian by `(l w,0)` and the rational noise by `w`. On the joint
latent probability space the relative entropies add; forgetting the
latent variables decreases relative entropy. Therefore

    KL(P_(t,R)^omega(. -(l w,w)) || P_(t,R)^omega)
      <=(l^2/2) w^T(S_t^(-1))_(xx)w
                          +KL(p_R(. -w)||p_R).          (STE3)

This comparison is uniform in the initial law and all independent
additive residual noise because they have the same latent law on
both sides.

Since `|grad log p_R|<=(d+3)/(2R)=L_R`, the mean-value theorem gives

    KL(p_R(. -w)||p_R)<=L_R |w|.                         (STE4)

No variance is assigned to a Cauchy potential; this calculation uses
the actual rational observation throughout.

## STE4. Exponential age gives an h-squared factor

Use the same Mecke mixture `Q_(h,t)^omega`, mass factor
`c_t=(kappa/2)(1-exp(-t/h))`, and entropy domination SDE10.
Its normalized age distribution is

    1_(0<l<t) exp(-l/h)dl/[h(1-exp(-t/h))].

Multiplying its second moment by `c_t` removes the normalization:

    c_t E_age[l^2]
       =(kappa/2) integral_0^t l^2 exp(-l/h)dl/h
       <=kappa h^2.                                    (STE5)

For A marks with uniformly bounded second moment, STE2--5 and the
same entropy domination therefore yield the pointwise averaged bound

    E_omega integral n log(n/m)
       <=C_R+C_T h^2 t^(-2-1/alpha), 0<t<=T.            (STE6)

The first term includes the finite rational-shift cost and the fixed
mass normalization terms `c_t/e+c_t log_+c_t`. It is independent of h.
This estimate alone is not integrable at `t=0`; that edge is handled
using the exact birth cap, not by discarding a divergent integral.

## STE5. Pay the initial edge with the true weighted cap

Pathwise,

    h Z_h(t)<=sum_(A r<=t)b_r
                  <=sum_(A r<=t) W_(r-)/2=1-W_t<=G_t.

Hence `h n<=m` even after complete-clock conditioning and observation.
Also `E mass(n_t)<=kappa/2`. For `h<=1`, the positive entropy is
therefore bounded by

    E integral n log_+(n/m)<=(kappa/2)log(1/h).           (STE7)

Choose `delta=h^beta`, for sufficiently small h that `delta<T`.
Integrate STE7 on `[0,delta]` and STE6 on `[delta,T]`. Since
`beta(1+1/alpha)=1`,

    D_ext(h,0)
       <=C_R T+C delta log(1/h)
                       +C h^2 delta^(-1-1/alpha)
       <=C_(R,T)+C h^beta log(1/h)+C h.

This proves STE1. The remaining compact range of h is bounded by
STE7 and `mass(n_t)<=kappa/2`. Negative entropy remains bounded by
`mass(mu_t)/e<=2/e`. No unknown initial moments or unmeasured time
regularity have been introduced.

## STE6. Interpretation and remaining bridge

The small stable clock has two concrete roles: it gives a positive
past full-phase covariance, and its lower intensity pays the inverse
Schur covariance at every positive time. The rational observation
pays the velocity part of the inserted jump separately. Only the
spatial displacement remains, and its exponential-age square is
`O(h^2)`. This is enough to pay even the initially singular time edge.

For finite-activity FAD the past covariance is zero with positive
probability, so STE2 fails. For unrestricted state-dependent rows,
SDE6's two interfaces remain unpaid: independent latent Gaussian
smoothing and the exact translation description of A insertion.
STE1 does not upper-bound the signed physical current by itself and
is not a proof of the target. It excludes the source-escape package
for this actual additive class through the same-clock entropy gate.
