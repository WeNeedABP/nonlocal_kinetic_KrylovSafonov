# The signed stable-copy commutator has an oblique risk payment

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: JGR.
Status: **exact regrouping and a global Osgood-size payment for one
component; the full positive-age current is not closed**.

GTR's reference-square prior difference is not an intrinsic separate
loss. The signed Fourier commutator moves its entire vertical action
to the same gamma-two prior. The resulting oblique stable operator is
paid by a fixed natural Student observation. With positive birth mass
for both colors its payment has no inverse-age coefficient: it is of
Osgood size in the current risk and logarithmic in copy age.

## 1. Exact same-prior regrouping

Keep GTR's notation, complete time cap, actual row, and original tag:
`mu=B R_h^T`, `nu=B(R_h^T)^2`, `P=mu C_tau`, `Q=nu C_tau`,
`u=P_1/P`, `v=Q_1/Q`. Interior restrictions have superscript o.
Use TFV's `k_tau=g_tau*rho_tau`, where
`rho_tau=(D_-tau)_#r_H`, and set `D=D_-tau`.

ASC's exact Fourier identity and the product convolution give

    j_tau(y)=y_v.grad_x k_tau(y)
       =A_0(L_D-L_v)k_tau(y)+b_H,tau(y),

    b_H,tau(y)=int w.grad_x g_tau(y-Dw)r_H(w)dw.       (JGR1)

All signs here follow from
`j_g=A_0(L_D-L_v)g`. On any positive floor where the signed
kernels and GTR's entropy pairings are legal, the complete identity
can therefore be written as

    (partial_tau-partial_h)Risk(P)
       =-L_u(nu^o (L_q-A_0L_v)C_tau)
          -A_0 L_u((Q^o-P^o)L_D)
          +2int Q^o(v-u)T_0u
          -L_u((nu^o-mu^o)b_H,tau)+E_cap.            (JGR2)

Indeed the `+A_0(Q-P)L_v` part of the commutator combines
`A_0 P L_v` into `A_0 Q L_v`. The vertical collision action is
now entirely on the SAME gamma-two prior:

    -L_u(nu^o (L_q-A_0L_v)C_tau)
       =-int Q^o int(bar q_Q-A_0)(Delta_wu)^2nu(dw)
        +2int Q^o int c_Q Delta_wu nu(dw)
        +2int Q^o int(bar q_Q-A_0)(v-u)Delta_wu nu(dw).
                                                               (JGR3)

The first square retains coefficient at least `lambda-A_0>0`.
This is algebra on the original actual nu. It does not construct a
new process with row q-A_0 or assert that nu is its law. All linear
increments are paired by increment evenness, with full tails kept.

The cap is still exact. ATF20--22 may be used to subtract its risk
along `h+tau=L`, replacing E_cap by the integrable positive h
cap derivative. No cap copy term is silently dropped in JGR2.

## 2. A sharp relative bound for the oblique Student generator

Let `r_K(z)=c(1+|z|^2)^(-K/2)` on R^d, K>d, and let
`L_nu^R` restrict stable marks to `|w|<=R`, R>=1. Then

    |L_nu^R r_K(z)|
       <=C[1+R^epsilon]r_K(z),
    epsilon=max(K-d-sigma,0).                        (JGR4)

When K=d+sigma, the full untruncated bound is

    |L_nu r_K|<=C r_K.                               (JGR5)

There is no logarithmic loss at this equality. To prove the estimates,
first handle bounded z by smoothness and integrability. For large z,
marks `|w|<=|z|/2` have relative second derivative bounded by
`C<z>^(-2)` along their segment. Their full contribution is at
most `C r_K(z)<z>^(-sigma)`. On the remaining marks, split the
receiver region into `|z+w|<=|z|/2` and its complement. The first
region contributes at most `C|z|^(-d-sigma) int r_K`; the second
is bounded by `C r_K(z)|z|^(-sigma)`. In the truncated integral
the first region is absent when `|z|>2R`. Division by r_K proves
JGR4 and its full critical-tail version JGR5.

The power in JGR4 is sharper than a pointwise translation-ratio
bound `R^(K-sigma)`: the incoming density peak occupies bounded
volume. For K>d+sigma the excess power is real. On a fixed receiver
ball around `w=-z`, the gain is `c|z|^(-d-sigma)`, while the
remaining terms are lower order relative to `r_K(z)`; for R>=2|z|
and large |z| the ratio grows at least `c|z|^(K-d-sigma)`.

Now choose the NATURAL fixed Student `K=d+sigma`, with any fixed
scale H. Since the oblique operator differentiates only that
convolution factor,

    L_D k_tau=g_tau*(D#(L_nu r_H)),
    |L_D k_tau|<=C_H k_tau,                         (JGR6)

uniformly for every positive tau. Thus for any positive colored
measure Xi, its convolved signed coefficient density obeys
`|Xi_i C_tau L_D|<=C_H Xi_i C_tau`.

The relative bound JGR6 itself holds for every 0<sigma<2. For the
ENTIRE regrouping JGR2 with separately integrable b_H,tau, the
natural Student is compatible with the written GTR/ASC proof when
sigma>1: choose beta<sigma-1, so it has the required 1+beta moment.
For lower sigma one can instead use ASC's faster Student; Section 4
then keeps the exact truncation debit. No low-order absolute first
moment is assumed for a natural Student.

## 3. Positive tagged birth floors remove the inverse-h factor

Assume the fixed true product source has positive mass for EACH
original tag on the common birth strip, as in ATF4, and uniform
colored sub-sigma moments. For each birth time s and later t<=T,
let `A_(s,t,i)=(B_(s,i)Q_(s,t))*k_tau`. The genuine-copy profile
and its boundedness imply, with finite fixed powers a,m,n,

    c tau^a<o>^(-m)<=A_(s,t,i)(o)<=C tau^(-n),
    i=0,1,       0<tau<=1.                           (JGR7)

These are COPY floors. They assume no density of the actual law.
They follow by integrating the copy lower bound over a compact
carrying a fixed positive amount of each descendant's mass.

The conditional exponential-age tail proof from GTF can now be
applied separately to each color. On the birth strip,

    Q_i/P_i<=C[1+log(1/tau)+log<o>].                 (JGR8)

The initial layer `(t-a)/h<1` is bounded by its maximal age and
has no logarithmic scalar-normalization loss. After b put

    alpha(t)=(t-b)/h,
    Qtilde_i=Q_i-alpha(t)P_i>=0.

The same estimate holds for `Qtilde_i/P_i`, uniformly in h,
because the common postbirth exponential factor cancels and only
its excess age remains. These are COLORED ratios; an uncolored
ratio alone would not bound the current squared label loss.

Let

    O_D=-A_0 L_u((Q^o-P^o)L_D).

On the birth strip use JGR6 and JGR8. After b write
`Q-P=(alpha-1)P+Qtilde`. If alpha>=1, the scalar term is
favorable since

    L_u(P L_D)=int P int|Delta_Dw u|^2nu(dw)>=0.

If alpha<1 its coefficient is at most one and JGR6 pays it by
`C_H Risk(P)`. The Qtilde term is paid by its colored ratio.
It follows that

    O_D<=C int [1+log(1/tau)+log<o>]
                         sum_i P_i(i-u)^2 dt do.     (JGR9)

There is no `T/h` factor. With `r=Risk(P^o)` and a uniform beta
moment M>=1 of the copied interior law, Jensen under its normalized
loss measure gives

    int log<o> sum_i P_i(i-u)^2
                   <=(r/beta)log(M/r).

Consequently the complete oblique term satisfies

    O_D<=C r[1+log(1/tau)+log(M/r)],                 (JGR10)

with value zero when r=0. The time/copy dependence is integrable in
an Osgood argument: `log(1/tau)` is integrable at zero, and
`int_(0+) dr/[r log(M/r)]` diverges. Thus THIS component alone
cannot create positive risk from a zero native fine risk on a fixed
finite characteristic. It is a genuine global-in-h improvement over
an absolute positive-copy clock, within the stated natural-Student
legality scope.

## 4. Faster Student observations retain a tail debit

For a faster Student K_H>d+sigma, set epsilon=K_H-d-sigma>0.
JGR4 gives, for the bounded-mark oblique component,

    O_(D,<=R)<=C(1+R^epsilon)
                     r[1+log(1/tau)+log(M/r)].       (JGR11)

The full outer action cannot be set to zero. The general bounded
loss estimate gives

    O_(D,>R)<=C p R^(-sigma),                       (JGR12)

where p bounds the complete birth/arrival mass. A useful slightly
sharper observation is that the negative-Q part of this finite
operator obeys

    -L_u(Q L_(D,>R))<=nu{|w|>R} L_u(Q):

its receiving loss is nonnegative, so only its outgoing loss is
retained. The positive-P part remains a real observation-energy
term. Neither statement absorbs it into the vertical square merely
because both generators have stable marks.

Choosing an arbitrary finite R therefore leaves a true non-native
error in JGR12. Taking R large raises the coefficient in JGR11.
No satisfactory full characteristic estimate is claimed from that
tradeoff. A genuine use of the retained vertical square or physical
source energy would have to justify an additional comparison.

## 5. What has and has not been paid

JGR2--3 put the entire vertical reference action on the same actual
gamma-two prior. JGR10 then pays the resulting oblique stable-copy
prior action by an Osgood-size risk term when the natural Student
has the required moment (in particular sigma>1). This uses fixed
source parameters and both tagged birth floors, not a derivative
of the physical coefficient.

The actual coefficient covariance in JGR3 remains. So does the
combined transport/Student-shear expression

    2int Q^o(v-u)T_0u
                    -L_u((nu^o-mu^o)b_H,tau).       (JGR13)

CPB pays the native field's physical transport on the ORIGINAL
preexit occupation. The second term in JGR13 contains an observed
loss at a different prior and an independent noise velocity; it is
not a bounded predictable test of that native transport. No such
payment is inferred here. Keeping the two terms together may be
important near the finite-age fine end of `h+tau=L`.

The new calculation therefore pays a specific previously critical
commutator component, while keeping the exact same-Q dissipation
available. It does not prove the required all-order global current
bound or the target theorem.

## Exact dependencies

- GTR, `gamma_two_resolvent_full_current_and_transport_remainder.md`,
  ebacd3ea016f40c164bdae0aeab26e90531c616d.
- ASC, `all_order_signed_copy_commutator_and_gamma_two_entropy.md`,
  3507c1c689110942907dffb21754f356616a8fe1.
- GTF, `gamma_resolvent_transport_refit_at_fixed_copy_floor.md`,
  a3bc2cce5aff504b131d53db6d4468c32f977156.
- ATF v2, `gamma_two_curvature_and_constant_total_age_faces.md`,
  15015f764542b14e87e0093711fd5a06e06f51d1.
- TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
  68c81526cb857e6d7cbc8a123e24260e9ea595f0.

