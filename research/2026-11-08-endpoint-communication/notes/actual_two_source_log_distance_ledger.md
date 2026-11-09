# An actual two-source logarithmic distance ledger

Date: 2026-11-09, within the fixed window ending 06:06:28 UTC.
Author: `/root/paired_trace`. Abbreviation: TSL.
Status: exact stopped identity and a specified protocol obstruction;
independent audit requested. No universal coupling impossibility or
target counterexample is asserted.

The proposed protocol first gives the two velocities a ballistic
focusing difference and later merges them by a common receiving jump.
Every marginal remains the original core law. The complementary
channels required to make this true are the decisive terms. Even for
identical constant rows, the natural short two-source iteration below
EXPANDS its expected terminal kinetic log distance when its source
clock is small.

## TSL1. Targeted provenance and the distinction being tested

These complete archived sources were read before this calculation:

- SBR, `../../legacy-root/notes/2026-10-27a/short_ballistic_two_reset_polynomial_overlap_20261027a.md`,
  `5672a80f4172d8033d11d72914e686061793a2bf`.
- LON, `../../legacy-root/notes/2026-10-26/linear_original_nearmeeting_20261026.md`,
  `389d23913cf2931e80ebce1fe79250ed45a313ee`.
- ONC, `../../legacy-root/notes/2026-10-26/original_nearmeeting_crossing_20261026.md`,
  `3bd74faf7845296b431922abec7af44edb8de224`.

SBR proves actual overlap for a finite-proposal class using a wide
first reset, a bounded second reset, an anticipative joint mark
coupling with preserved marginal mark laws, and suppression of the
finite remainder. Its velocity excursion and success probability
depend on that remainder rate. LON/ONC use an original-law crossing
event and a finite-residual probe comparison. None is being replaced
by a claim that small mean-square displacement implies overlap in
total variation.

The present calculation instead retains every complementary channel
in a coadapted pair and tests an ITERABLE EXPECTED LOG DISTANCE. It
does not dispute the archived positive-probability overlap results.

## TSL2. A stopped identity with the residual noise retained

Work in dimension one, with forward transport `X_i'=V_i`. Let two
actual core laws have increment-even rows

    lambda<=k_i(t,w)<=Lambda,       0<|w|<=rho,

and no other jumps, zero symmetric drift, and no continuous velocity
martingale. The rows may depend on their actual retained histories.
Use a COADAPTED coupling: the original marginal characteristics hold
also relative to the joint filtration. Put

    R=X_1-X_0,             W=V_1-V_0.

Each marginal velocity is a square-integrable martingale on finite
horizons after its initial value. If C_t(dw_0,dw_1) is the coupled
jump kernel, its nonzero coordinate marginals are the prescribed
original jump kernels. The relative increment is `xi=w_1-w_0`.
Common increments have xi=0. Finite receiver channels are permitted,
but their removed marginal pieces and compensators must be retained.

Fix a block endpoint H>0 and epsilon>0. Define

    a(t)=H-t,       D=R+a(t)W,
    F_epsilon(t,R,W)
       =(1/2)log[epsilon^2+D^2+H^2W^2].              (TSL1)

The deterministic kinetic drift cancels exactly:

    (partial_t+W partial_R)F_epsilon=0.

For a true common stopping time tau<=H, including any chosen compact
source exit and its post-jump value, compensated Dynkin gives

    E F_epsilon(tau,R_tau,W_tau)-F_epsilon(0,R_0,W_0)
       =E int_0^tau int B_xi F_epsilon, C_t(dw_0,dw_1)dt,

    B_xi F=F(t,R,W+xi)-F(t,R,W)-xi F_W(t,R,W).       (TSL2)

This can first be proved with bounded spatial/velocity stopping and
then passed by the core second-moment bound. At a fixed compact
stop, the jump overshoot is bounded by `2rho`, epsilon keeps the
logarithm smooth, and the Taylor remainder is integrable against
the actual coupled kernel. Indeed

    int xi^2 C_t <=2 int w^2 n_0(dw)+2 int w^2 n_1(dw)
                  <=8Lambda rho^(2-sigma)/(2-sigma).

No receiving jump is removed from the terminal value in TSL2.

Two finite channels of interest are:

- a velocity merger, `W_post=0`, with `xi_m=-W`;
- a focus at H, `W_post=-R/a(t)`, with `xi_f=-D/a(t)`.

Their contributions are their rates times, respectively,

    B_m=(1/2)log[(epsilon^2+R^2)/(epsilon^2+D^2+H^2W^2)]
                                +W F_W,

    B_f=(1/2)log[(epsilon^2+H^2R^2/a^2)
                            /(epsilon^2+D^2+H^2W^2)]
                                +(D/a) F_W,          (TSL3)

where

    F_W=(aD+H^2W)/(epsilon^2+D^2+H^2W^2).

Writing only the negative merger jump and omitting `W F_W` would
discard its compensating residual drift. Equivalently, if finite
channels are represented without compensation, that drift must be
placed explicitly in the remaining dynamics. In the explicit
construction below it is carried by genuine complementary jumps.

At a merged-velocity state W=0, the focusing term is already positive:

    B_f=(1/2)log[(epsilon^2+H^2R^2/a^2)/(epsilon^2+R^2)]
                                   +R^2/(epsilon^2+R^2)>0

for R nonzero and t<H. A focus alone is not a contraction of the
terminal kinetic distance.

## TSL3. Equal velocities at distinct positions do not stay equal

After a velocity merger, one legitimate coupling uses common
increments with rate `min(k_0,k_1)nu` and independent leftovers.
The leftover relative jump density is exactly

    |k_1(t,w)-k_0(t,w)| 1_(|w|<=rho)nu(dw).         (TSL4)

It is even. Hence, conditionally on the complete history at the
merger time s, with W_s=0,

    E_s |R_(s+h)-R_s|^2
       =E_s int_s^(s+h)(s+h-u)^2
                    int w^2|k_1(u,w)-k_0(u,w)|nu(dw)du
       <=[2(Lambda-lambda)/(3(2-sigma))]
                                      h^3 rho^(2-sigma).        (TSL5)

The equality is the actual martingale isometry, not a replacement by
an additive law. One common state coefficient can take different
values at the two different positions, even though the velocities
now agree. Thus the right side need not vanish. No modulus of that
coefficient is available in the target.

This leftover noise has the unfavorable sign for TSL1 at W=0.
Writing `Q=epsilon^2+R^2`, the product of the two shifted squared
norms is

    [Q+2aRw+(a^2+H^2)w^2]
    [Q-2aRw+(a^2+H^2)w^2]
     =Q^2+2[epsilon^2(a^2+H^2)+R^2(H^2-a^2)]w^2
                                      +(a^2+H^2)^2w^4>=Q^2.    (TSL6)

Even pairing therefore gives a nonnegative, and generally strictly
positive, residual log generator. TSL5 cannot be converted into
total-variation overlap, and TSL6 cannot be deleted from a putative
negative log-distance inequality.

## TSL4. An exact common-row two-source protocol

The next example uses the SAME constant original core row in both
marginals, so there is no coefficient-continuity issue at all. Fix

    n(dw)=a_0 |w|^(-1-sigma)1_(|w|<=rho)dw,
    a_0>0,                 0<rho<=1.

Choose `0<c<=1/4`, a block H>0, and initial differences

    R_0=c rho H>0,             W_0=0.

Choose an even smooth probability density gamma_b supported in
`[-b,b]`, with

    b=R_0/(16H)=c rho/16.

Fix a rate kappa>0 so small that every translate of
`kappa gamma_b` used below lies below `n/2`. For example, if
`||gamma_b||_infinity<=C_gamma/b`, it suffices to take

    kappa<=a_0 b rho^(-1-sigma)/(2C_gamma).          (TSL7)

All selected increments have magnitude below rho and their positive
and negative supports are disjoint. The rate can be one fixed
structural multiple of `rho^(-sigma)`.

### First window: focus, including its two complementary channels

In `0<=t<=H/4`, until the first non-synchronous event, put

    A(t)=R_0/[2(H-t)].

The coupled focus source has rate kappa and mark Y with density
gamma_b, and makes the two increments

    w_0=A(t)+Y,             w_1=-A(t)+Y.            (TSL8)

Thus `W_post=-2A(t)=-R_0/(H-t)`, exactly focusing at H. Its two
marginal subdensities are

    q_0(w)=kappa gamma_b(w-A(t)),
    q_1(w)=kappa gamma_b(w+A(t)).

Use common synchronous increments with density `n-q_0-q_1`.
This density is even and nonnegative. The complementary channels
are unavoidable:

- copy 0 alone jumps with density q_1;
- copy 1 alone jumps with density q_0.

Each has rate kappa. Both increase the relative velocity by
`A(t)+Y` in distribution, with Y distributed as gamma_b. The full
marginal density of copy 0 is exactly
`(n-q_0-q_1)+q_0+q_1=n`, and the same is true for copy 1. The means
of the finite channels cancel in each marginal. There is no added
drift, removed original noise, likelihood change, or conditioned
future law.

Stop this first attempt at its FIRST non-synchronous event. If it
is a complementary event, declare the protocol finished and use
fully synchronous original increments thereafter. If it is the
focus event at time S, retain the actual new state and go to the
second window. If no such event occurs by H/4, finish synchronously.
The total first-attempt rate is exactly `3kappa`.

### Second window: merge, again retaining the complementary channels

After a focus at S, synchronously use the complete original row
until `3H/4`. Then `W=-q`, where `q=R_0/(H-S)>0`, and

    R_t=q(H-t),             R_t+(H-t)W_t=0.

In `[3H/4,H]`, attempt a common receiving velocity at rate kappa.
With current velocity midpoint m, the source receives both copies
at `m+Y`. Its increments are

    w_0=-q/2+Y,             w_1=q/2+Y.             (TSL9)

Use the same construction: the symmetric common density is the
original n minus the two disjoint source marginal subdensities,
and each copy has the other's subdensity as its one-coordinate
complementary channel. Each complement now decreases W by
`q/2+Y` in distribution. Again the total attempt rate is `3kappa`
and both original marginal kernels are exactly n.

At the FIRST second-window non-synchronous event, finish the
protocol and use fully synchronous original increments. This is
legitimate after a merger at different positions ONLY because the
present original coefficient is constant. The general rough-row
case is instead governed by TSL4--6.

This is an actual coadapted finite-channel construction on top of
an even additive core. The infinite common core does not affect
R or W. At most two non-synchronous events occur, and every marginal
remains the same original constant-row kinetic law throughout.

## TSL5. Its exact one-block log estimate has the wrong sign

At terminal time define

    d_H=sqrt(R_H^2+H^2W_H^2),        d_0=R_0,
    z=kappa H,
    g_0=(1/2)log(289/128)>0.

The unregularized logarithm is integrable under this protocol. The
only arbitrarily small terminal distance comes from a second source
time approaching H; its logarithmic singularity has an ordinary
bounded time density.

If the first event is complementary, at time S<=H/4, put
`xi=A(S)+Y>0`. There are no further non-synchronous events, so

    R_H=R_0+(H-S)xi,             W_H=xi.

Both `(H-S)xi/R_0` and `Hxi/R_0` are at least `7/16`.
Therefore

    log(d_H/d_0)>=g_0.                              (TSL10)

The probability of this case is exactly
`(2/3)[1-exp(-3z/4)]`.

If the first source is a focus and no second event occurs, then
`d_H/d_0=H/(H-S)>=1`. If a complementary second event occurs,
the final velocity magnitude is at least `(23/16)q`, so that
case also has a nonnegative log increment.

The ONLY negative case is a focus at S followed by the common
receiver source at U in `[3H/4,H]`. Then

    W_H=0,       R_H=q(H-U),
    log(d_H/d_0)=log[(H-U)/(H-S)].                  (TSL11)

Its exact joint time density is

    kappa^2 exp[-3kappa S-3kappa(U-3H/4)],dS,dU.

Since the logarithm is negative, dropping the exponentials only
makes its integral more negative. Also
`log[(H-U)/(H-S)]>=log[(H-U)/H]`. Consequently its total negative
contribution is at least

    -[(1+log 4)/16] z^2.

Combining all cases proves the actual original-law inequality

    E log(d_H/d_0)
       >=(2g_0/3)[1-exp(-3z/4)]
                              -[(1+log4)/16]z^2.   (TSL12)

In particular the right side is strictly positive for every
sufficiently small positive z. More explicitly, `1-exp(-x)>=x-x^2/2`
gives the lower bound

    (g_0/2)z-[3g_0/16+(1+log4)/16]z^2.

Thus the true focus-plus-merge success supplies a negative contribution
of order z^2, while ONE necessary complementary first event supplies
a positive contribution of order z. Suppressing those complementary
events would erase precisely the larger term. A one-block negative
log-distance iteration for this protocol is false even with identical
constant original coefficients and no rough-row mismatch.

TSL12 is not a statement about every possible coupling, every kinetic
distance, or macroscopic values of z. It is a concrete failure of this
short-clock, coadapted focus-then-merge iteration. Constant rows of
course have spatial overlap by the separately proved NDF/XIH theorem.

## TSL6. Original source costs and true exits remain unchanged

For a general core pair to which CCA applies, suppose the original
common profiles satisfy on a fixed source cylinder, with S_i,beta>=0,

    (T+L_i)h_i+c_P P_i<=S_i+beta h_i,     h_i>=0.

Because the coupling keeps these marginal generators in the JOINT
filtration, every common stopping time tau<=H before the true source
exit obeys

    E e^(-beta tau)h_i(tau,Z_i(tau))
       +c_P E int_0^tau e^(-beta t)P_i(t,Z_i(t))dt
       <=H_i^0+S_i int_0^H e^(-beta t)dt.           (TSL13)

The actual exit jump and selected source postvalues are included.
The paired source channels do not create a new favorable PDE source:
they are a disintegration of the unchanged actual marginal row.
If a successful event of mass p is normalized, TSL13 costs its
actual unconditional bound divided by p; there is no free conditional
source estimate. The future-buffer version of CCA can be retained
in exactly the same manner.

For a localized version of any proposed iteration, TSL2 is used with
the SAME common true exit as TSL13. Its exit log value is a real
boundary term. The conservative constant-row calculation TSL12 uses
the bounded stopping time H and asserts no removal of a finite-domain
exit face. In particular a source-induced velocity excursion cannot
be silently left inside a fixed source cylinder.

## TSL7. What the actual common field can compare at a receiver

There is a precise color-restricted comparison that requires no
common Markov continuation. Let F(t,z) be the SAME bounded [0,1]
physical field for the two marginal laws, with immutable labels
`I_0=0`, `I_1=1`. Suppose its actual decompositions are

    F(t,Z_i(t))=F(0,Z_i(0))+M_i(t)+B_i(t),

where the stopped martingales are true and the expected total
variations of B_i are paid. Put

    e_i=E|F(0,Z_i(0))-I_i|+E TV(B_i;[0,H]).

Optional stopping in the joint filtration gives, at every common
true stop tau,

    E |F(tau,Z_i(tau))-I_i|<=e_i.                  (TSL14)

On any actual merger event E, the two receiving velocities are
equal at tau. If the common same-time spatial modulus is
`|F(t,x,v)-F(t,y,v)|<=C_alpha |x-y|^(alpha/(1+sigma))`, then

    E 1_E[1-C_alpha |R_tau|^(alpha/(1+sigma))]
                                      <=e_0+e_1.  (TSL15)

No future event has been inserted into a compensator. The field
values are both at the genuine common receiver time, with each
actual receiving state. LHP/LCV can supply the corresponding e_i
only on their own original TSC histories; CCA supplies its separate
positive-profile version. Those laws are not identified.

When the native errors are of order alpha, TSL15 is a logarithmic
distance budget after division by alpha and a justified fixed-
protocol limit. It is much weaker than matching arbitrary complex
terminal tests in NDF's common receiver measure. Neither it nor
TSL13 cancels the residual terms in TSL2. TSL12 shows why a positive
probability of two-source near-meeting alone cannot be promoted to
an improving expected-log iteration by discarding its other paths.

## TSL8. Concrete remaining coupling obligation

A successful extension would need a genuinely different distance,
clock, or coupling that controls the FULL stopped right side of
TSL2, including both complementary receiver channels and the
post-merger row mismatch, while retaining TSL13--15 on the same
actual marginal laws. The short two-source protocol above does
not provide that contraction. No unrestricted impossibility result
or exact-target counterexample follows.

Exact current-window source interfaces used in TSL6--7:

- CCA, `common_core_actual_law_annular_receiver_budget.md`,
  `63e2d4351ff4dfb4124679ea362681a162dcccb6`.
- LHP, `long_history_aligned_cohort_budget_and_log_pressure.md`,
  `dccb2993af8d7b11044a9082357c4e4ec7ac2c76`.
- LCV, `live_common_field_variance_and_temporal_covariance_reduction.md`,
  `f066d819b4eb1a71c447b6ac84d110b2e2c0553c`.

All three were read in full. TSL14--15 are derived directly above;
they do not require an unproved transfer between these different
actual-law interfaces.
