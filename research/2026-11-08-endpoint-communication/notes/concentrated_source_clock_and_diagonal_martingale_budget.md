# Concentrated source clocks have a sharper diagonal field budget

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`.
Abbreviation: CSM.
Status: **auxiliary estimates; independent audit requested.**
The copied coefficient covariance and the unrestricted target remain
unresolved.

The two estimates below improve the cost of a sharply concentrated
source-age kernel. They use the same actual source and field as SSR,
SLC, and LCV. Neither estimate propagates a birth convolution through a
positive physical age.

## 1. Exact setting and inputs

Keep one actual all-horizon raw TSC law `Q_alpha`, its immutable initial
tag `I`, and the same common raw field `U_alpha`. Write

    Y=I+(1-2I)U_alpha=Y_0+N-A,
    d=clip_[0,1]Y=I+(1-2I)F,
    F=clip_[0,1]U_alpha,
    epsilon=D_alpha(T).

Here `A` is continuous and increasing, and dominates the FULL original
absolute velocity curvature of `U_alpha`. AHB gives

    E A_T <=C epsilon,
    E A_T^2 <=C(epsilon+epsilon^2),
    E O_T^2 <=C epsilon^2,
    sup_(s<=T) E d_s <=C epsilon,                    (CSM1)

where `O_T` is the maximal overshoot outside `[0,1]`. Constants in these
AHB estimates are independent of `T` and `alpha` in its stated range.

Use a genuine finite even source channel `c_R(s,w)dw ds` of this law,
with predictable rate `a_R(s)<=abar_R`, such that

    c_R(s,w)/abar_R <=C R^sigma nu(dw)/dw.            (CSM2)

SSR's segment source satisfies this with `abar_R=c_a R^(-sigma)` and
support `|w|<R`. The additive gamma-stable source of GSB also satisfies
CSM2, with `abar_R=kappa_R`, but has its stated full tail. Its latent
matrix marks are not added to the source weight here.

Choose one deterministic nonnegative smooth `f` with
`int_0^infinity f<=1-vartheta`, `0<vartheta<1`. On the fixed diagonal
`t+tau=L`, for `0<=t<=T<=L`, use the ACTUAL weight

    W_t^L=1+abar_R^(-1)int_0^t f(L-s)(dN_R-a_R ds),
    delta=abar_R^(-1/2)||f||_2.                      (CSM3)

It is the SSR/CAP martingale, `W>=vartheta`, `E W=1`, and
`E|W_t-1|^2<=delta^2`. The original physical generator remains the
weighted original row; its explicit source is still
`f(tau)(A_R-D_R)/abar_R`.

Complete sources read for the calculations are AHB
`../../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`; CAP
`copy_aligned_positive_age_kernel_clock_and_transfer.md`,
`8d7628339d889c1fb8b759d78be4474338b9de7e`; SSR
`actual_segment_tensor_source_and_aligned_clock.md`,
`8f47f6ada11c42eeccc6981fd85bf13532666ea2`; SLC
`segment_source_finite_positive_log_clock.md`,
`6f839e31065f19a7f1d23f904088410ed41dde6e`; and LCV
`live_common_field_variance_and_temporal_covariance_reduction.md`,
`f066d819b4eb1a71c447b6ac84d110b2e2c0553c`.
GSB is `gamma_stable_receiver_dyadic_reveal_born_current.md`,
`cfb435dc4e0f691e35cec53661e0001c5776df42`.

## 2. The continuous clock is paid by a terminal martingale product

Since `A` is continuous, integration by parts gives exactly

    E int_0^T W_s dA_s=E[W_T A_T].

Indeed the other product integral is `int A_s dW_s`; its expectation
is zero. Its square-integrability follows from `E A_T^2<infinity` and
the deterministic upper bracket bound in CSM3. Hence

    E int_0^T W_s dA_s
       <=C[epsilon+delta sqrt(epsilon+epsilon^2)].   (CSM4)

There is no `||f||_infinity` in this estimate. It is a diagonal
martingale calculation, not conditioning on an incorrect PREbirth
future. In particular it does not require a smooth source density.

The endpoint field error has the same improvement:

    E[W_t d_t]
       <=E d_t+delta sqrt(E d_t^2)
       <=C[epsilon+delta sqrt(epsilon)].            (CSM5)

These estimates hold at every fixed diagonal and terminal time in the
displayed range. They do not assert that `W_(t,tau)` is a martingale
when tau is held fixed and physical time is varied.

## 3. The clipped variation clock has the same second moment

Let `C^-` and `C^+` be the predictable nonnegative convexity
compensators of `Y^-` and `(Y-1)^+`, with initial value zero. Their
continuous local-time parts are retained. They are continuous: all
physical jump compensators are absolutely continuous in time, and
continuous local time is continuous.

First,

    N_T=Y_T-Y_0+A_T,
    E N_T^2 <=C(epsilon+epsilon^2).                 (CSM6)

To justify the second inequality, `|Y_t|^2<=2d_t+2O_T^2` up to an
inessential fixed constant, and the analogous initial estimate follows
from the prescribed initial deficit. The identity, CSM1, and bounded
localization show that `N` is a true square-integrable martingale on
the fixed horizon, so `E[N]_T=E N_T^2`.

The martingale parts of `Y^-` and `(Y-1)^+` have jump squares bounded
by those of `N`, because their scalar functions are one-Lipschitz.
Their continuous bracket densities are also bounded by that of `N`.
Their martingale terminal second moments are therefore at most
`C(epsilon+epsilon^2)`. Solving the two Tanaka decompositions for
`C^-_T,C^+_T` and using CSM1 gives

    E(C^-_T+C^+_T)^2 <=C(epsilon+epsilon^2).          (CSM7)

For example, the drift of `Y^-` contains the favorable increasing
term `int 1_(Y<0)dA`, while that of `(Y-1)^+` contains its negative
counterpart. Keeping that sign or bounding its absolute value by
`A_T` gives the stated second-moment estimate in either case.

Set `H=A+C^-+C^+`. AHB's first-moment estimate and CSM7 imply

    E H_T<=C epsilon,
    E H_T^2<=C(epsilon+epsilon^2).                  (CSM8)

The predictable variation of the clipped field's finite-variation
part satisfies `|dB^F|<=dH`. Applying the same continuous product as
in Section 2 therefore proves

    E int_0^T W_s |dB_s^F|
       <=C[epsilon+delta sqrt(epsilon+epsilon^2)].   (CSM9)

No assertion that the field has zero continuous martingale part is
used.

There is also a useful full clipped-curvature consequence. For the
scalar clipping function, its second difference is its bounded slope
times `delta_w^2 Y`, plus the two nonnegative convexity remainders at
zero and one. The actual lower kernel bound compares their unweighted
`nu` integrals with the corresponding predictable jump-compensator
densities of `C^-+C^+`. Hence

    E int_0^T int |delta_w^2 F(t,Z_t)|nu(dw)dt
                                               <=C epsilon,
    E int_0^T W_(t-) int |delta_w^2 F(t,Z_t)|nu(dw)dt
       <=C[epsilon+delta sqrt(epsilon+epsilon^2)].   (CSM10)

The continuous convexity compensators are nonnegative and need not be
discarded to obtain these upper bounds.

## 4. The simultaneous source jump in the clipped square is paid

Write `d=d_0+M^d+B^d`. Its full bracket equals that of `F`, including
the possible continuous part. The product `W d^2` has the exact
expected balance

    E[W_T d_T^2]-E d_0^2
       =2 E int_0^T W_(s-) d_(s-) dB_s^d
          +E int_0^T W_(s-) d[M^d]_s + J_src,

    J_src=abar_R^(-1)E int_0^T f(L-s)
       int c_R(s,w)[d(s,Z_s+(0,w))^2-d(s,Z_s)^2]dw ds.
                                                               (CSM11)

The last term is the simultaneous jump of the physical field and its
source weight. Its POSTvalue is retained. It would be missing if the
weight were treated as independent of the physical jump.

Evenness gives a sharper bound for this term than separate incoming
and outgoing deficits. Let `h(y)=clip_[0,1](y)^2`. Then

    h(y)=H_2(y)-2(y-1)^+,

where `H_2` is convex, continuously differentiable, and its derivative
is two-Lipschitz: it equals zero below zero, `2y` between zero and one,
and two above one. Thus its Taylor remainder lies between zero and
`(delta y)^2`. Pairing the two marks gives

    |delta_w^2 h(Y)|
       <=2|delta_w^2 Y|
          +|Delta_w Y|^2+|Delta_(-w)Y|^2
          +2[R_+(Y,Delta_w Y)+R_+(Y,Delta_(-w)Y)],
                                                               (CSM12)

where `R_+` is the nonnegative convexity remainder for `(Y-1)^+`.
The lower original kernel bound, CSM6, and the `C^+` compensator give

    E int_0^T int |delta_w^2(d^2)(s,Z_s)|nu(dw)ds
                                      <=C(epsilon+epsilon^2).  (CSM13)

Using CSM2 and source evenness in CSM11 now yields

    |J_src|<=C R^sigma ||f||_infinity
                                      (epsilon+epsilon^2).    (CSM14)

Since `d_T^2<=d_T`, the endpoint estimate CSM5 and CSM9 imply

    E int_0^T W_(s-) d[M^F]_s
       <=C{epsilon+delta sqrt(epsilon+epsilon^2)
                 +R^sigma||f||_infinity(epsilon+epsilon^2)}.
                                                               (CSM15)

One can first use bounded stopping times in CSM11. The endpoint,
variation, and source bounds are uniform at those stops; the bracket
term is nonnegative, so Fatou gives the displayed upper bound. The
resulting integrability then permits the complete expected identity.
All true stopping/POSTvalues remain included.

For GSB's revealed-bin population, physical variation, curvature, and
bracket expectations sum with the true weights `q_j`. Their aggregate
weight is exactly GSB20, so CSM4--15 apply to that aggregate. The
separate information cost of revealing the bins is still GSB19--24;
it is not replaced by the smaller aggregate variance.

## 5. A compact even source has a smaller copied information clock

For this section only, assume the source has support `|w|<=R`, as SSR
does. At a positive copy horizon tau let `rho` be its actual weighted
population, `p` the ordinary population after the same independent
joint kinetic copy, and `b=rho_1/rho`. The ordinary floor is
`rho_i>=vartheta p_i`. Let

    ell=tau^(1/sigma),
    r_rho=int rho b(1-b).

Fixed copy amplitude and structural constants are absorbed in `ell`.
The additive copy's first and second relative vertical scores imply

    |D_v b|<=C ell^(-1)b(1-b),
    |D_v^2 b|<=C ell^(-2)b(1-b).

The same score bound moderates `b(1-b)` under shifts of size at most
`c ell`. Therefore for `R<=c ell`,

    |delta_w^2 b(o)|<=C |w|^2 ell^(-2)b(o)(1-b(o)),
    |Delta_w b(o)|^2<=C |w|^2 ell^(-2)b(o)^2(1-b(o))^2.
                                                               (CSM16)

These are scores of the positive additive copy applied to the actual
weighted prior. They are not heat-kernel scores for the measurable
physical row or a claim that descendants retain source-birth scores.

The exact source perspective in SLC can be rewritten before any
conditional-row simplification:

    S_R=f(tau)E_mu int [c_R(w)/abar_R] {
       (I-b(O))delta_w^2 b(O)
          -[|Delta_w b(O)|^2+|Delta_(-w)b(O)|^2]/2}dw.
                                                               (CSM17)

This uses only evenness and the actual preservation of `I` by a
velocity source jump. All POSTobservations are `O+(0,w)`. It remains
valid for a source that retains the tag and the complete past.

By the colored floor,

    E_mu[|I-b(O)|b(O)(1-b(O))]
       <=vartheta^(-1)E_rho[|I-b(O)|b(O)(1-b(O))]
       =2 vartheta^(-1)int rho b^2(1-b)^2
       <=C vartheta^(-1)r_rho.

The corresponding squared-increment term has the same bound. From
CSM2, the second normalized mark moment is at most `C R^2`. Hence

    |S_R|/(r_rho+eta)
       <=(C/vartheta) f(tau)(R/tau^(1/sigma))^2,
       eta>=0,  R<=c tau^(1/sigma).                 (CSM18)

The same upper bound applies if the absolute value is taken before
integrating the paired expression in CSM17. This is a genuine
improvement over the general clock `f/vartheta` for a source much
narrower than the velocity observation scale. Both negative squares
remain in its exact identity.

## 6. The live-field version retains its actual field increment

Let `m=E_rho[F|O]`, `v_F(o)=Var_rho(F|O=o)`, and
`r_F=int rho v_F`. Since `F` is a common physical field, the ordinary
phase floor also dominates the joint `(F,O)` incoming law.

The copy-score proof has a variance form valid for any bounded latent
field. Differentiating its conditional mean gives covariance with the
copy scores. Thus

    |D_v m|<=C ell^(-1)sqrt(v_F),
    |D_v^2 m|<=C ell^(-2)sqrt(v_F).

For nearby observations the posterior likelihood ratio is bounded by
a fixed constant, so `v_F(o+theta w)<=C v_F(o)` when `|w|<=c ell`.
Taylor's formula therefore gives the same estimates as CSM16 with
`b(1-b)` replaced, respectively, by `sqrt(v_F)` and `v_F`.

In the backward-copy risk balance, the TRUE source contribution is

    S_F=f E_mu int [c_R/abar_R]
        [(F-m(O))^2-(F_post-m(O+(0,w)))^2]dw.

Expanding and pairing the actual source gives exactly

    S_F=f E_mu int [c_R/abar_R] {
       (F-m)delta_w^2 m-(F-m)delta_w^2 F
          -[|Delta_w F-Delta_w m|^2
                   +|Delta_(-w)F-Delta_(-w)m|^2]/2}dw.
                                                               (CSM19)

The field at the receiver is the same physical `F_post`; it was not
replaced by a frozen tag. Conditional Cauchy--Schwarz and the floor
give

    E_mu[|F-m(O)|sqrt(v_F(O))]
                              <=vartheta^(-1)r_F.

Drop only the favorable negative squares in CSM19. Since `|F-m|<=1`,
CSM2 and CSM10 then give the pointwise upper estimate

    S_F <=(C/vartheta)f(R/ell)^2 r_F
          +C f R^sigma E_mu int|delta_w^2 F|nu(dw).  (CSM20)

Consequently, on any actual diagonal interval contained in the fixed
horizon, its integrated positive-source allowance with denominator
`r_F+eta` is bounded by

    (C/vartheta)int f(tau)(R/tau^(1/sigma))^2 dtau
       +(C/eta)[sup f(tau)R^sigma] epsilon.          (CSM21)

For the first term assume the compact-source condition
`R<=c tau^(1/sigma)` throughout that interval. The second term uses
the ordinary full clipped-curvature budget, and retains its true
physical time `t=L-tau`. Integrating a unit terminal-time strip keeps
the same bound. For deterministic piecewise choices, the formula
holds band by band; every population-selection face must still be
retained and paid separately as in DRS.

## 7. Concentrated clocks and the remaining scale tradeoff

For a nonnegative bump with mass at most `1-vartheta` and width `h`,

    ||f_h||_2 <=C h^(-1/2),
    ||f_h||_infinity <=C h^(-1).

With the actual rate `abar_R` comparable to `R^(-sigma)`, CSM4,
CSM9, and CSM15 have total error bounded by

    C{epsilon+sqrt[(R^sigma/h)(epsilon+epsilon^2)]
                     +(R^sigma/h)(epsilon+epsilon^2)}.         (CSM22)

Thus `R^sigma/h<=c epsilon` is sufficient to retain an `O(epsilon)`
native field budget despite `||f_h||_infinity` tending to infinity.
This is a high genuine source-count estimate. It improves the direct
future-count bound proportional to `||f_h||_infinity`; it does not
increase the physical rate of a source of a prescribed width.

The improvement is compatible with, and does not defeat, the archived
high-rate receiver tradeoff. If one also requires a very young age
`h` relative to a positive copy time tau, then small weight variance
requires `R^sigma<<h`. In the regime `h<<tau`, it follows that
`R^sigma<<tau`: the source is much narrower than the existing velocity
copy. An additive birth-score bound of order `1/(R^sigma+tau)` is
then still of order `1/tau`. CSM18 makes the source clock small in
exactly this regime, but creates no broad birth smoothing there.

At a fixed broad radius, making `h` arbitrarily small instead destroys
the high-count parameter `R^sigma/h`. One cannot use CSM22 to preserve
both a broad receiving law and an arbitrary fine-copy, very young-age
transfer. This is a limitation of these estimates, not a theorem
excluding every possible temporal cancellation.

The useful next action is to combine the exact negative receiver
square in CSM19 with the remaining original-row coefficient covariance,
at a scale where the receiver actually has useful width. All source
clocks and their small-mark improvement are explicit; the required
favorable temporal comparison is still unproved.
