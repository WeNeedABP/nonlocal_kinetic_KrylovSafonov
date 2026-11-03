# A classical state profile can realize the inverse-age receiving cost on a short horizon

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete auxiliary candidate; independent audit requested.

This strengthens WRC's clock-only diagnostic in one precise respect:
the martingale below is a deterministic bounded classical function of
the current unmarked kinetic state. It has no access to the artificial
source colors or their history. The physical horizon equals the small
age parameter. A fixed positive physical-age extension is NOT proved,
and this note does not refute a buffered profile-sensitive estimate or
the target Holder theorem.

## CPR1. One fixed full row and fixed genuine channels

Fix d=1 and any 0<sigma<2. Use one constant symmetric stable row
K(w)=kappa |w|^(-1-sigma), on the entire line, and start at X_0=V_0=0:

    V_t=L_t,       X_t=int_0^t L_s ds.

Choose a fixed even smooth probability density g supported in the two
small intervals centered at +1 and -1 of radius epsilon=10^(-3),
with positive mass on both. Split two independently colored genuine
finite channels lambda_B g and lambda_C g from the original row,
with positive constant rates small enough that their sum is at most
K/2 on these intervals. The original physical law is unchanged. The
remaining Levy component and the two channel Poisson random measures
are independent in this constant-row realization.

For h>0, take the physical horizon T=h and seeded B-age

    T_h(t)=lambda_B exp(-t/h)
              +h^(-1)sum_(B source s<=t)exp(-(t-s)/h).

Let N_C^first count only the first C event. Its total mass is at most
one and it has no simultaneous B jump almost surely.

There are smooth compactly supported terminal functions 0<=F_h<=1
and their bounded classical backward-harmonic state profiles U_h such
that, with M_t=U_h(t,X_t,V_t) and the immutable label I=0,

    delta_h=E F_h(X_h,V_h) ~ h^2,

    E int_0^h T_h(t-) M_t dN_C^first(t) ~ h.          (CPR1)

All constants in these comparisons, the physical row, and both marked
channels are fixed as h->0. In particular the second quantity is of
order delta_h/h. It uses the TRUE POSTvalue at the receiving jump.

## CPR2. A loop-shaped terminal test

Take F_h equal to one on

    1/3 <= x/h <= 2/3,      |v|<=1/100,

and supported in

    1/4 < x/h < 3/4,        |v|<1/20.                (CPR2)

Use a product of two fixed smooth cutoffs, with the x argument scaled
by h. This is a fixed-shape bounded classical terminal test for each h.
Its derivatives need not be uniform as h->0.

The geometry is elementary: a positive velocity excursion followed by
an opposite jump can leave positive position while returning velocity
near zero. A single jump from (0,0), with only small remaining velocity
fluctuations, cannot reach CPR2.

The exact profile is

    U_h(t,x,v)=E F_h(x+(h-t)v+int_0^(h-t)L_s ds,
                    v+L_(h-t)),                    (CPR3)

for 0<=t<=h. It is a deterministic function of (t,x,v), independent
of the B/C labels used to mark the physical jumps. Smooth compact
terminal data and the constant Levy semigroup justify differentiation
and its classical backward equation

    partial_t U_h+v partial_x U_h+L_v U_h=0.

Equivalently this is the usual classical martingale profile in forward
physical-clock convention. M_t=E[F_h(X_h,V_h)|F_t] remains true in the
enlarged marked filtration because future full increments are fresh.
No indicator of a source-history event has been substituted for F_h.

## CPR3. A uniform elementary small-jump tail bound

Fix q=1/20 and a cutoff 0<delta<q/6, also smaller than the source
annuli. Decompose the full stable process into its independent jumps
larger than delta and its compensated symmetric small-jump martingale
Z with |jump Z|<=delta. Let N be the number of the large jumps by h;
it is Poisson with one fixed finite rate, and contains all B and C
jumps.

For sufficiently small h,

    P(sup_(t<=h)|Z_t|>q)<=C h^3.                    (CPR4)

Here is a direct proof, with no small-time density theorem imported.
For theta=(3/q)log(1/h), the exponential martingale and its maximal
inequality give

    P(sup Z>=q)<=exp[-theta q+h psi(theta)],
    psi(theta)=int_(|w|<=delta)(cosh(theta w)-1)K(w)dw
                  <=C theta^2 exp(theta delta)delta^(2-sigma).

Since 3delta/q<1/2, h psi(theta) is bounded and tends to zero.
The same estimate for -Z proves CPR4. All small jumps, including
their compensated limit when sigma>=1, are retained.

If N<=1 and sup|Z|<=q, the final-velocity condition in CPR2 implies
that the one possible large mark has magnitude at most 1/20+q=1/10.
Then |X_h|/h<=1/10+q=3/20<1/4. With no large jump the contradiction
is even immediate. Consequently

    {F_h>0} subset {N>=2} union {sup|Z|>q},
    delta_h<=C h^2.                                (CPR5)

Independence of Z and the large Poisson measure also gives

    E[N_B(h)F_h(X_h,V_h)]
       <=E[N 1_(N>=2)]+E[N_B(h)]P(sup|Z|>q)
       <=C h^2.                                   (CPR6)

## CPR4. A genuine two-jump event supplies both lower bounds

Require exactly one B jump, positive and occurring in
J_1=[h/8,h/4], and exactly one C jump, negative and occurring in
J_2=[5h/8,3h/4]. Require no other jump larger than delta on [0,h],
and sup|Z|<=epsilon. The event has probability at least c h^2 for
all small h. Indeed the independent finite Poisson probabilities have
that order, and the last small-jump event has probability tending to
one, for example by its finite second-moment maximal estimate.

If the two times are s<tau and their marks are w_B,w_C, then

    3h/8 <=tau-s<=5h/8,
    |w_B-1|, |w_C+1|<=epsilon.

Their terminal position contribution is
(h-s)w_B+(h-tau)w_C, within 2epsilon h of tau-s. The small-jump
position error is at most epsilon h, and the terminal velocity has
magnitude at most 3epsilon. These are strictly inside the plateau
in CPR2, so F_h=1. This proves delta_h>=c h^2.

At the actual C time tau, all the corresponding PREhistory and true
POSTstate conditions also imply M_tau>=1/2 for small h. To verify
this without using a future flag in a compensator, condition on that
POSTstate. The fresh ORIGINAL full stable future has probability
at least 1-C h of having velocity increments of supremum at most
epsilon. On that event, its added velocity and position errors keep
the terminal state inside the same plateau. Hence the conditional
terminal expectation is at least 1/2. This conditional assertion
does not depend on any later source label or absence of later jumps.

The C jump is its channel's first jump, and the true PREage satisfies

    T_h(tau-)>=h^(-1)exp[-(tau-s)/h]>=exp(-1)/h.

The good two-jump event is therefore a pathwise lower bound for the
positive receiving integral. Its probability c h^2 yields the lower
bound c h in CPR1. One may use the full event above to estimate that
probability; the bound M_tau>=1/2 was already obtained by conditioning
only on the actual past and POSTstate.

For the upper bound, the exact optional POSTvalue identity gives

 E int_0^h T_h(t-)M_t dN_C^first(t)
       <=E[F_h(X_h,V_h)(lambda_B+h^(-1)N_B(h))]
       <=C h

by CPR5--6. This completes both comparisons.

## CPR5. The same example works for the actual uniform-ball receiving cap

This is not restricted to a specially chosen C-only receiver. Fix R>=2
and use WRC's actual residual receiving measure after removing only B:

    K_res(w)=K(w)-lambda_B g(w),
    omega_R(v,w)=c_R 1_(|v|<=R, |v+w|<=R)/K_res(w),
    c_R=(lambda/2)(2R)^(-1-sigma).

Choose the floor lambda for K_res as in WRC, so 0<=omega_R<=1.
Let A_R be the sum of these weights over residual physical jumps,
and cap it by retaining weights whose PREsum is less than one.
The cap is at most two, and B jumps never contribute to it.

On the good event in CPR4, the C jump has prevelocity near one and
postvelocity near zero. Its weight is bounded below by a fixed
positive constant, since its mark lies in a fixed annulus on which
K_res is bounded above. Before C, the only other residual jumps on
this event have magnitude at most delta. Their total receiver weight
is bounded pathwise by

    J_h=(c_R/kappa)sum_(t<=h, |Delta L_t|<=delta)
                                      |Delta L_t|^(1+sigma).

This sum is finite and E J_h=2c_R delta h. It is independent of the
large-jump Poisson measure. Intersecting CPR4's small-jump event with
J_h<1 still leaves probability tending to one. Therefore the C mark
is retained by the actual cap, and the same lower bound gives

    E int_0^h T_h(t-)M_t dA_R^cap(t)>=c_R' h.        (CPR7)

The cap at two and the same exact optional POSTvalue identity give
the matching upper bound C_R h via CPR5--6. Thus the inverse-age
factor occurs for WRC/PST's uniform receiving ball itself. By the
exact receiving-ball cancellation it is also a lower bound of this
order for the corresponding age-weighted predictor error q_R(t,X_t).

In contrast LAF's genuine source-stop/time-integral inequality gives

    E int_0^h T_h(t)M_t^2 dt
       <=lambda_B h delta_h+E[N_B(h)F_h(X_h,V_h)]
       <=C h^2.                                   (CPR8)

This separation is therefore realized by one and the same actual
classical state profile, not merely by a retained count-history bit.

## CPR6. What this does and does not close

The optional-clock factor h^(-1) can occur for an actual bounded
classical CURRENT-STATE martingale, even under a constant full stable
row and fixed even source channels. Thus requiring state dependence
alone does not remove it uniformly from estimates conditioned on
arbitrarily short fresh physical horizons.

The construction has T=h. It does not produce the same lower bound
on a fixed positive-age strip from one fixed smooth initial law.
After a fixed amount of additive evolution, incoming phase spreading
can create additional one-jump/background terminal mass, and CPR5's
two-jump geometry from (0,0) no longer applies. It also does not impose
the original sharp two-anchor envelope or balanced immutable labels.
The terminal tests have h-dependent derivatives. These are substantive
restrictions, not bookkeeping choices.

In particular a positive-age, original-profile receiving estimate
using its actual incoming phase law is still a viable separate gate.
WRC's original-history diagnostic and this classical short-horizon
calibration together show exactly why any improvement must use that
additional input rather than only the state-Markov property, the
bounded martingale, or a one-event receiving cap.

Supporting source: WRC,
`alternative_age_weighted_receiver_cap_interface.md`, blob
`388afd56a6bba168e8c9702e777c782fc053dc0e`; its exact optional
POSTvalue identity and distinction between TIME and receiving traces
are retained. No external theorem is needed for CPR4--6.
