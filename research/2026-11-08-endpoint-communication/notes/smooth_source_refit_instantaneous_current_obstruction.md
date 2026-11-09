# The true smooth-source refit does not pay an arbitrary instantaneous current

Date: 2026-11-09 UTC. Author: `/root/paired_trace`.
Abbreviation: IRF.
Status: **auxiliary fixed-tuple instantaneous obstruction; independent
audit requested.** This is not a counterexample to the target or to a
native time-integrated estimate.

## 1. Provenance and the exact new scope

MC, `../../2026-10-28-window/mixed_current_covariance_obstruction.md`,
blob `60e2101cf768cba55aeea9f6ce9b2b5ce5020006`, already gives a
common-state zero-energy positive NET current and an actual short-time
obstruction in its stated order-above-one scope. FMC,
`../../legacy-root/notes/2026-10-27a/finite_scale_mixed_current_reduction_20261027a.md`,
blob `4ac0802eb21c33818c6fdd9ceff8503a959f1e82`, already isolates the
same covariance in the original-law smoothed equation. These complete
sources were read. RIC's all-order two-anchor example concerns a
positive integrand. None of those inherited generic covariance warnings
is claimed as a new discovery here.

The specific additional interface is SCS,
`positive_smoothed_core_complement_source.md`, blob
`176e26ec590b4dd831d8177e4dd8cd16b7e81a69`, read in full. Its true
same-weighted-prior receiving refit and additive information-loss
debits are retained below. The construction proves that those exact
instantaneous quantities, even together with the FULL original
favorable jump square, do not give a structural upper bound for the
current at arbitrary fine copy time. The example has finite incoming
probability measures, a common smooth state coefficient, and a common
spatial field with exact labels and zero velocity curvature.

Fix ANY `0<sigma<2`, `d=1`, a copy amplitude `A>0`, and constants

    k_0>A+delta,       delta>0.

All rows below lie in the SAME interval
`[k_0-delta,k_0+delta]`. The extra SCS source enlarges the upper bound
only by its already stated fixed structural allowance. The stable mark
measure is `nu(dw)=|w|^(-1-sigma)dw` throughout.

## 2. An exact periodic calculation, before making the prior finite

Use the actual unit reflected joint kinetic copy density `g(y,u)`.
Put

    q(y)=int g(y,u)du,
    a_m(y)=q(y)^(-1)int exp(-i m u)g(y,u)du,
    z(y,c)=Re[exp(i c)a_1(y)],
    z_2(y,c)=(1+Re[exp(2i c)a_2(y)])/2.
                                                               (IRF1)

Here `|a_m|<=1`, `0<=z_2<=1`, and `q>0`. For the calculation only,
take the uniform velocity prior per period with colored densities

    mu_i(dv)=(1/2)[1+s_i epsilon cos v]dv,
    s_i=2i-1,       0<epsilon<=1/2,

and both physical spatial anchors zero. Spatial copying is still the
joint kinetic copy, not a product replacement. The corresponding copied
density per velocity period is exactly

    p_i(y,c)=(q(y)/2)[1+s_i epsilon z(y,c)],
    p=q(y),          b=p_1/p=1/2+epsilon z/2.
                                                               (IRF2)

Attach the incoming even multiplier, independent of its jump mark,

    k_i(v,w)=k_0-s_i delta cos v.
                                                               (IRF3)

The exact conditional coefficient calculation gives

    E[k|O]=k_0-epsilon delta z_2,
    c(O,w)=Cov(I,k|O)
                   =-(delta/2)z(1-epsilon^2 z_2).
                                                               (IRF4)

For example the unnormalized colored coefficient density is
`(q/2)[k_0-epsilon delta z_2+s_i(k_0 epsilon-delta)z]`.
Subtracting `b E[k|O]` proves IRF4 with no approximation.

Let `a=E[k|O]-A>0`. The ORIGINAL residual information current,
including its FULL negative jump square, is

    T_k=int p int [c delta_w^2 b-a(Delta_w b)^2]nu(dw).
                                                               (IRF5)

Integrate c over one period using normalized measure `dc/(2pi)`.
Since

    delta_w^2 b=-epsilon(1-cos w)z,
    average_c z^2=|a_1(y)|^2/2,
    average_c [z(c+w)-z(c)]^2=|a_1(y)|^2(1-cos w),

and `a<=k_0-A+epsilon delta`, one obtains the explicit lower bound

    T_per>= (C_sigma K/4){
         delta epsilon(1-epsilon^2)
                         -(k_0-A+epsilon delta)epsilon^2},
    C_sigma=int (1-cos w)nu(dw)>0,
    K=int q(y)|a_1(y)|^2dy>0.
                                                               (IRF6)

The constant K is strictly positive without a kernel nonfactorization
argument: Cauchy--Schwarz gives

    K>=|int q(y)a_1(y)dy|^2
       =|E exp(-i G_v)|^2>0,

the last quantity being the nonzero stable characteristic function at
frequency one. Choose, for instance,

    epsilon<=min(1/2,delta/[4(k_0-A+delta)]).

Then

    T_per>=C_sigma K delta epsilon/8>0.             (IRF7)

The linear-in-epsilon coefficient covariance beats the quadratic
negative jump square. That square has not been discarded or assigned
the wrong incoming measure. For any prescribed extra fixed multiple
of that square, decreasing epsilon by a corresponding fixed factor
gives the same strictly positive conclusion.

## 3. One finite prior gives the same strict sign

The periodic object is only a calculation device. Let `N` be a positive
integer and take the actual finite probability priors

    mu_i^N(dx,dv)=(1/2)delta_0(dx)
        [1+s_i epsilon cos v]1_(|v|<=pi N)dv/(2pi N).
                                                               (IRF8)

Each tag has mass exactly 1/2 because the cosine integrates to zero
over the box. Use the incoming rows IRF3 at these states. Let `T_N`
be its copied current IRF5 on the whole observed phase space. Then

    T_N --> T_per.                                  (IRF9)

Here is a direct justification including the signed part. Relative
first and second velocity scores of the FIXED unit copy give, for
every one of these arbitrary priors, the universal pointwise envelope

    |c delta_w^2 b-a(Delta_w b)^2|
                                     <=C min(|w|^2,1).
                                                               (IRF10)

The right side is integrable against nu. The full integrated current
is therefore bounded by a constant times the actual probability mass;
it is not controlled only in positive part.

Restrict first to bounded copy displacements, bounded y, bounded w,
and to physical velocities a fixed distance M from the two box ends.
After translating by a multiple of `2pi`, the copied colored density
and colored coefficient density, together with their first two
velocity derivatives, converge to their periodic values. Their omitted
tails are bounded by the copy kernel tails; on the bounded y set its
positive marginal q has a positive lower bound. Thus the posteriors
and the integrand converge there. The fraction of incoming mass near
the two box ends is `O(M/N)`; large copy displacements and large y have
arbitrarily small probability. IRF10 controls these discarded incoming
events and the large-w tail uniformly. Taking `N` to infinity, then
the fixed displacement, y and w cutoffs to infinity, proves IRF9.
Equivalently this is the elementary interior Cesaro limit of the
periodic convolution calculation. It requires no uniform velocity
moment of the stable copy at orders at most one.

Fix ONE finite `N_0` so large that
`T_(N_0)>=T_per/2`. All subsequent dilations use this same finite prior.

Next move the two spatial anchors to `x_i=s_i h`. At each fixed finite
prior, copied densities and coefficient densities depend continuously
on h. The same positive-copy envelope IRF10 proves continuity of the
FULL signed current. Fix one sufficiently small `h>0` so that

    T_*:=T_(N_0,h)>=T_per/4>0.                      (IRF11)

Choose a smooth nondecreasing function `F_h: R->[0,1]`, equal to zero
on `(-infinity,-h]` and to one on `[h,infinity)`. Both the coefficient
and the field can now be
COMMON state functions:

    k_h(x,v,w)=k_0-delta[2F_h(x)-1]cos v,
    F_h(x,v)=F_h(x).
                                                               (IRF12)

At the two actual incoming supports these are exactly IRF3 and the
immutable label I. In particular

    E|I-F_h(X)|=0,        delta_w^2 F_h=0 for every w.
                                                               (IRF13)

The same fidelity is exact after ANY instantaneous velocity source,
since it leaves the spatial anchor unchanged. The original row is
smooth in the physical state and even in its increment, with the same
fixed structural bounds. For each fixed set of parameters it defines
an actual admissible kinetic law from this finite prior.

Existence here can be seen directly, without a theorem for arbitrary
rough rows. Let `L_s` be a symmetric stable process with Levy measure
nu and put `Vhat_s=V_0+L_s`. Solve the ordinary equations
`dt/ds=1/k_h(Xhat_s,Vhat_s)` and
`dXhat_s/ds=Vhat_s/k_h(Xhat_s,Vhat_s)`. The bounded positive smooth
coefficient and the locally bounded cadlag stable path give a global
increasing clock and a unique local ordinary solution. Its physical-time
inverse has `X'=V` and jump multiplier `k_h`. The same construction
applies to every fixed n below. SCS subsequently uses its own actual
finite-channel likelihood, not this time change for its complete row.

## 4. Kinetic dilation creates arbitrarily large fine-copy current

For integers n tending to infinity, use copy time
`tau_n=n^(-sigma)`, the finite prior obtained by

    x_i^n=n^(-1-sigma)s_i h,      V^n=V^*/n,

and the common functions

    F_n(x)=F_h(n^(1+sigma)x),
    k_n(x,v,w)=k_0-delta[2F_n(x)-1]cos(nv).
                                                               (IRF14)

All parameters `d,sigma,A,k_0,delta,epsilon,N_0,h` were fixed before
n. The structural interval is therefore one fixed tuple. The stable
kinetic copy scales exactly with this prior, giving

    r_n=r_*>0,        T_(k_n)(0,tau_n)=n^sigma T_*.
                                                               (IRF15)

The risk is positive because the joint copy has a strictly positive
density and both finite tag masses are positive. The current scaling
follows by changing the mark variable to `n w`; its stable measure
contributes `n^sigma`. Both terms of IRF5 scale together.

Each common field has perfect incoming and source-POST fidelity and
identically zero velocity curvature, just as in IRF13. This remains
an instantaneous statement; no small transport source is asserted.

## 5. The EXACT SCS source and its refit remain bounded

Fix once the SCS radii `R>0`, `H=B R`, source rate f, and
`0<omega<=1`, independently of n. Apply its mark-space contraction
and positive actual source to each original common row k_n. The
complete row q_n and the true receiving density G_n are exactly those
of SCS12--17, not a replacement convolution. At physical time zero
the weighted incoming prior is the same finite prior just constructed.

Let `P_n=rho_n*_v p_H`, and retain all SCS quantities

    r_(P_n)-r_n>=0,
    R_(G_n)=int G_n(b_n-beta_(G_n))^2,
    S_h=omega f[r_n-Err_(G_n)(b_n)].
                                                               (IRF16)

The true G_n has total mass one and the same tag masses. Since all
posteriors lie in `[0,1]`,

    0<=R_(G_n)<=1,
    0<=r_(P_n)-r_n<=1/4,
    |S_h|<=omega f.
                                                               (IRF17)

These bounds deliberately retain the actual refit rather than replace
it by native physical decoder error. The SCS born posterior has its
valid current estimate

    C_born(G_n,tau_n)/r_(G_n)
                         <=C/(H^sigma+tau_n)<=C H^(-sigma).
                                                               (IRF18)

Its constants are uniform in n because the complete rows have one
fixed structural interval. The true source can be thinned from the
actual original jumps, and all its full tails are included. The
constant-f source-current identity gives exactly

    T_(q_n)(0,tau_n)=T_(k_n)(0,tau_n)+S_h
                           >=n^sigma T_*-omega f.
                                                               (IRF19)

Consequently an instantaneous inequality that pays T_k, or T_q,
using only a structural born-current term at width H, a fixed finite
multiple of `f R_G` and `f(r_P-r)`, and the physical common-field
fidelity/velocity-curvature budget is FALSE in this scope. Its proposed
right side stays bounded, while IRF15/19 diverge. The original
favorable jump square was already included in the left side.

This conclusion also holds for the corresponding risk-normalized
comparison, because `r_n=r_*>0` is fixed. It is specifically a failure
of such an instantaneous transfer; it does not remove the exact
coercive source identity SCS27 or contradict any of its estimates.

## 6. A fixed nonvanishing transport debit pays the time-rescaled witness

The construction does not have the native all-horizon profile budget.
On its spatial transition, `|partial_x F_n|` has scale `n^(1+sigma)`,
while its initial velocity scale is `n^(-1)`. Thus its transport
derivative `V partial_x F_n` has the SAME scale `n^sigma` as IRF15.
This is not only a dimensional warning: the actual integrated debit
has a fixed positive lower bound on a short block.

In the unscaled original law choose the event that `I=0`,
`V_0 in [1,2]`, and `sup_(s<=4h)|V_s-V_0|<=1/4`. The first two
conditions have positive probability under the ONE finite prior. The
velocity-tube event also has positive conditional probability,
uniformly for these initial velocities. Indeed it suffices that the
operational-time stable path in the preceding construction stay within
1/4 until time `(k_0+delta)4h`. To verify its positive probability,
suppress all marks larger than a small cutoff eta, a finite-rate event
of positive probability, and use the small-jump second moment and
Doob's inequality to keep the remaining symmetric martingale within
1/4 with probability at least 1/2. Choosing eta small makes its
quadratic variation as small as required. These independent mark
parts retain the full stable law.

On this event `V>=3/4`, so by time `c=4h` the continuous position has
crossed from `-h` to `h`. Therefore

    int_0^c |V_s partial_x F_h(X_s)|ds>=1.

Write p_* for the fixed positive probability of that event. Exact
kinetic scaling of the original COMMON state law gives

    E_(k_n) int_0^(c n^(-sigma))
                    |V_t partial_x F_n(X_t)|dt >= p_*>0.
                                                               (IRF20)

There is no physical jump or martingale term in this field: it depends
only on X, so its actual total variation is precisely the displayed
transport variation. In fact its instantaneous transport derivative
at the two initial anchors is zero, since F_h is flat there. It is the
later true path through the transition that supplies IRF20.

The complete SCS law has likelihood
`W_t>=exp(-omega f t)`. Hence the very same pathwise nonnegative
variation obeys

    E_(q_n) int_0^(c n^(-sigma))
                    |V_t partial_x F_n(X_t)|dt
                   >=exp(-omega f c n^(-sigma))p_*.
                                                               (IRF21)

Thus the exact receiving-source construction does not remove the
nonvanishing temporal debit. This finite family cannot satisfy a native
clipped-field total-variation bound tending to zero on a horizon
containing that block.

The next legitimate question is a TIME-INTEGRATED estimate on the
actual live field that includes its transport/source variation and
the true receiving refit. The source's smooth born law does not by
itself supply that estimate. In particular one must not replace the
native late-time fixed geometry by this shrinking initial configuration.
The target, and a signed temporal cancellation using its ancient
field/source control, remain unresolved.

Other supporting frozen interfaces: RIC
`f9e9157554d5f8b78ac50cce236b7fba2271027d`, CBR
`5dd3b3572b229db29b7b87e036d95964a0d24507`, CAT
`df55de80ffd1d51ed3d21342b8c5e78d5913e71a`. The current calculation
above uses only the exact additive kinetic copy, its previously checked
relative velocity derivatives, and the displayed conditional algebra.
