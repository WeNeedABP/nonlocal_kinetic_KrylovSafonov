# One aligned radius protocol has a finite quadratic likelihood clock

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`.
Abbreviation: MQC.
Status: **auxiliary exact admissibility, source sign, and fine-face
construction; independent audit requested.**
No upper bound for the remaining copied coefficient current is proved.

This note builds ONE time-inhomogeneous source protocol along each
physical/copy diagonal. It does not select a different prebuilt
fixed-radius population at every copy scale. The distinction removes
population-selection jumps while retaining the actual changing source
in the physical generator.

## 1. Additive source and aligned physical protocol

Use the same original all-horizon raw TSC law Q as MAS, with actual
even multiplier `lambda_*<=k<=Lambda_*`, immutable tag I, and full
curvature margin `c_0=lambda_*/2` in its own-deficit decomposition.
The original law has already been constructed before the source marks.

Use GSB's fixed family of even additive probability densities Gamma_R,
with their complete stable tails. Its domination permits a structural
constant `c_*>0` such that

    kappa_R=c_* R^(-sigma),
    c_R(w)=kappa_R Gamma_R(w)<=lambda_* nu(w)/2.      (MQC1)

For the principal example all active radii satisfy `0<R<=1`. The source
is independent of the incoming state, tag, and history. It is marked
from the SAME actual jumps; its physical future is not resampled.

Let `R(r)>0` and `f(r)>=0` be deterministic profiles for `r>0`.
Assume R is piecewise continuous with finitely many jumps on each
compact subinterval of `(0,infinity)`, its values there stay in a
positive compact interval, and f is locally bounded there. For
each diagonal `L=t+tau`, the source used at physical time s is

    R_s^L=R(L-s),
    kappa_s^L=kappa_(R(L-s)),
    g_s^L=f(L-s)/kappa_s^L.                         (MQC2)

Assume `0<=g(r)<=g_0<=1` and local finiteness of the source rate away
from `r=0`. Write `N^L` for this actual source count on `[0,L)`. On
every interval ending before L it is locally finite and has the
deterministic compensator `kappa_s^L ds`.

Set

    M_t^L=int_0^t g_s^L(dN^L-kappa_s^L ds),
    W_t^L=mathcal E(M^L)_t,
    V_L=int_0^L f(r)^2/kappa_(R(r))dr.              (MQC3)

The relevant admissibility assumption at the terminal face is

    V_*:=int_0^infinity f(r)^2/kappa_(R(r))dr
                                                     <infinity. (MQC4)

No finite linear clock `int f` is assumed in MQC4.

## 2. True terminal likelihood despite infinite source activity

For every `t<L`, the usual finite-interval product gives

    W_t^L=exp[-int_0^t f(L-s)ds]
                  prod_(s<=t,source)(1+g_s^L),

    E[W_t^L|I]=1,
    E(W_t^L)^2=exp[int_(L-t)^L f(r)^2/kappa_(R(r))dr].
                                                               (MQC5)

The exact second moment follows because the count rate and g are
deterministic. The count may still correlate with the future physical
endpoint; no such independence is used.

MQC4 makes M a square-integrable martingale up to L. Moreover

    E sum_(s<L,source)(g_s^L)^2<=V_*.

Since `0<=g<=1`, the series of
`log(1+g_s)-g_s` converges absolutely almost surely. Consequently

    log W_L^L=M_L^L+sum_(s<L)[log(1+g_s^L)-g_s^L]

is finite almost surely. Thus the terminal likelihood is STRICTLY
positive. The uniform L2 bound in MQC5 also gives L2 convergence and

    E[W_L^L|I]=1,
    E|W_L^L-1|^2<=exp(V_*)-1.                       (MQC6)

When `int_0^L f=infinity`, the separate exponential compensator in
MQC5 tends to zero and the separate product diverges. They are not
evaluated separately at L. The compensated-log formula above defines
their finite positive limit.

There is generally NO deterministic positive lower floor for W in
this case. None is inferred from the finite quadratic clock. The
terminal measure is nevertheless equivalent to the original finite-
horizon measure, and the initial tag law is unchanged.

For completeness, the likelihood tail has the quantitative L2 bound

    E|W_L^L-W_(L-r)^L|^2
       <=exp(V_*){exp[V_tail(r)]-1},
    V_tail(r)=int_0^r f(u)^2/kappa_(R(u))du.          (MQC7)

This follows either from martingale orthogonality and MQC5 or from
the conditional second-moment equation.

## 3. No omitted radius-selection measure

Define `W_(t,tau)=W_t^(t+tau)` and its actual weighted populations rho.
In the coordinates `(t,L=t+tau)`, `D=partial_t-partial_tau`
differentiates time while keeping L fixed. The channel at a given
physical time is the predictable one in MQC2. Its changes as physical
time advances belong to that time-inhomogeneous channel; they do not
instantaneously replace the population by a different one.

At every positive copy floor the exact phase source is

    f(tau)[rho *_v Gamma_(R(tau))-rho].              (MQC8)

The other physical term is the weighted ORIGINAL row. Equivalently,
the complete tilted row is

    q_s^L(w)=k_s(w)+f(L-s)Gamma_(R(L-s))(w)/nu(w),
    lambda_*<=q_s^L<=Lambda_*+lambda_*/2.            (MQC9)

Its source term is then already included. As in MAS, one must not add
MQC8 again to the complete-row current.

In particular there are no DRS-type population-selection interfaces,
even if R is piecewise constant in its argument r. This does not say
that changing R in an arbitrary previously constructed population is
free. The present weight remembers its ONE entire past source
protocol, and the weak equation follows on each fixed-L diagonal.

All quantities can be constructed first on positive copy floors.
There the gamma-source family has a finite common dominating channel
on each compact range of active radii, so ordinary fresh thinning
gives joint measurability in L. The uniform L2 tail estimate MQC7
then gives the terminal construction in L2 on every finite L strip.
This is sufficient for the directed distributional equations and
their information faces; it does not assert a joint finite total
source count at r=0.

## 4. Additive multiplicative births have an exact favorable sign

Let `rho_i` now denote the weighted joint copied phase density at the
actual `(t,tau)`, and `b=rho_1/rho`. Because Gamma_R is an additive
channel independent of the incoming history, its TRUE normalized birth
after this same copy is exactly `rho_i *_v Gamma_R`.

For the immutable tag, the information source in MQC8 is therefore

    S=-f(tau) D_Gamma,

    D_Gamma=int rho(o)int Gamma_R(w)
                       [b(o+(0,w))-b(o)]^2dw do>=0. (MQC10)

To check the sign, condition I on the incoming observation O. The
conditional mean is b(O), so the linear cross term in
`(I-b(O+w))^2-(I-b(O))^2` vanishes, leaving the displayed square.
There is no old-versus-new refit here: the incoming population and
the prior in the true birth convolution are the SAME rho.

Let `T_k` be the weighted original-row residual phase current and
`T_q` the complete-row one. Then

    D E(rho)=T_k-f D_Gamma=T_q.                     (MQC11)

At every positive floor, along an actual diagonal,

    int T_k/(r_rho+eta)d tau
       =log[(r_coarse+eta)/(r_fine+eta)]
              +int f D_Gamma/(r_rho+eta)d tau.       (MQC12)

The linear source clock may be infinite at zero without a positive
clock debit in this identity. The nonnegative dissipation is retained;
it is not declared finite from MQC4. At a limiting floor, separate
positive and negative phase currents could diverge and cancel. The
claim is the exact finite-floor identity and its monotone allowance,
not an unproved absolute-current integrability assertion.

For the live common field, its true POSTvalue must still be used. The
source square need not have the same exact sign after freezing that
field value incorrectly. One may work with the immutable tag in
MQC10, or retain the live-field source products and use the direct
native complete-row field budgets below.

## 5. The TSC coercivity and true physical endpoints remain valid

By MQC1--2, the added row satisfies

    f(r)Gamma_(R(r))<=g_0 lambda_* nu/2.

The exact raw-field Girsanov drift is therefore bounded in absolute
value by `g_0 lambda_* C_U/4`. The original TSC margin is
`c_0=lambda_*/2`, so the complete q law retains at least half of that
margin, exactly as in MAS20. Evenness preserves symmetric-truncation
drift and every source has its full stated tail.

The quadratic-clock change of measure is valid up to the true terminal
face by MQC6. Its martingale cross term with the raw field is well
defined by Cauchy--Schwarz between the finite source square clock and
the original raw-field bracket. The same paired drift is also bounded
pathwise by the full original curvature clock.

Thus AHB's range, own-deficit, clipped variation, full bracket, and full
absolute-curvature arguments apply on every diagonal actual q law,
with a fixed structural stable interval. For `T<=L`, their bounds are
`C D_alpha(T)`, uniformly in the protocol under the displayed
conditions. They extend to `T=L` by the actual terminal limits, not by
discarding a last jump or an exit value. As in MAS, these are diagonal
estimates; rectangle integrals are formed by integration over L.

## 6. A concrete finite-square, infinite-linear example

Choose a smooth `0<=chi<=1`, equal to one on `(0,1/2]` and zero on
`[1,infinity)`. For `0<r<=1`, set

    R(r)=r^(1/sigma),
    ell(r)=log(e/r),
    f(r)=epsilon chi(r)/[r ell(r)].                 (MQC13)

Set f=0 beyond one, with R there arbitrary positive. Take
`0<epsilon<=c_*`, so

    g(r)=epsilon chi(r)/[c_* ell(r)]<=1.

The two clocks are genuinely different:

    int_0^1 f(r)dr=infinity,

    V_*=(epsilon^2/c_*)int_0^1
                      chi(r)^2/[r ell(r)^2]dr
                                          <=epsilon^2/c_*<infinity,

    V_tail(r)<=epsilon^2/[c_* log(e/r)].             (MQC14)

Consequently the entire weighted tagged population remains within

    delta_epsilon={exp(epsilon^2/c_*)-1}^(1/2)
                                                =O(epsilon)     (MQC15)

of the original one in total variation, uniformly through the true
zero-copy limit. The original auxiliary source count has infinitely
many events accumulating toward L, but its compensated weighted sum
and stochastic exponential are well defined as proved above.

The added physical stable multiplier is bounded by a constant times
`epsilon/log(e/r)` and tends to zero as r tends to zero. Its total
number of extra source events nevertheless has an infinite linear
clock. This is compatible with the finite quadratic likelihood clock;
the two assertions concern different quantities.

## 7. All faces and the native pressure are concrete

The source in MQC8 preserves the spatial projection exactly. For
complete signed spatial currents and
`w=exp[-a(t-t_*+tau)]`, the full four-face identity is

    W_(rho,w)-W_(mu,w)=B_w(E_rho^X-E_mu^X),
    |W_(rho,w)-W_(mu,w)|<=4 delta_epsilon/a.          (MQC16)

Here B_w is MAS26's terminal minus initial physical face plus lower
minus upper copy face. No initial face on a later physical block is
deleted. This comparison is of the complete signed currents only.

At fixed physical t, continuity of rho as tau decreases to zero
follows by splitting its source history at `t-delta`: on the earlier
interval the finite-floor L dependence is continuous, while the last
interval has the uniform L2 tail bound MQC7. Then first send tau to
zero, and afterwards delta to zero. This proves the true weighted
physical face. Bayes information convergence follows from its
approximate-identity characterization, without a physical density.
The same estimates and bounded information pay the integrated outer
faces. The positive-copy actual flux cutoffs are removed first using
the uniform stable interval in MQC9.

For the concrete protocol, take coarse copy time one and late
diagonals `L in [2,3]`. At their coarse points all past remaining
times are at least one, so f has been zero throughout the past.
Therefore

    rho_(L-1,1)=mu_(L-1)                             EXACTLY.

The coarse copied phase risk has the ordinary fixed positive lower
bound from compact initial tags and the positive unit-copy kernel.
On the true fine points `(L-tau_0,tau_0)`, the actual complete law's
common clipped field predicts I with error `C D_alpha(3)`. For each
fixed alpha, bounded continuity of that field, uniform actual-law
tightness, and the common additive approximate identity let one
choose a positive fine floor with integrated phase risk at most
`C D_alpha(3)`. Its later physical strip remains
`[2-tau_0,3-tau_0]`; the coarse strip is `[1,2]`.

Thus, with `eta=D_alpha(3)^theta_0`, `0<theta_0<1`, the actual original-
row current T_k in this weighted protocol has the same lower
logarithmic pressure as LHP, with the ADDITIONAL nonnegative term in
MQC12 and no positive source-clock loss. The source was built after
the complete native law, at every positive floor before passing to
the terminal limit. No quantitative relation between that fine floor
and alpha is asserted.

## 8. What remains unproved

This protocol removes two specific bookkeeping losses: changing its
radius creates no population-selection jumps, and its additive
multiplicative source has no positive information-clock debit even
when the linear clock is infinite. It also supplies a genuine
positive L2 terminal likelihood and direct native field budgets.

It still does not bound T_k or propagate instantaneous birth scores
through a positive age. For the matched choice `R(r)^sigma=r`, a
bare birth-current estimate is still of order `1/r`; its integral
does not become finite solely because MQC14 is finite. Nor does
small likelihood variation alone pay a risk-normalized current.

The next task is to use the exact negative square in MQC10, or the
smooth complementary source's paid receiving refit, in a signed
estimate for the remaining original current. All source and limit
terms needed for that test are now specified; the estimate itself
is not supplied here.

Frozen supporting inputs: MAS
`multiplicative_aligned_segment_source_and_selfconsistent_row.md`,
`52b04ca379551a62d9a52c362027edb4f80258ac`;
GSB `gamma_stable_receiver_dyadic_reveal_born_current.md`,
`cfb435dc4e0f691e35cec53661e0001c5776df42`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`;
LHP `dccb2993af8d7b11044a9082357c4e4ec7ac2c76`.
