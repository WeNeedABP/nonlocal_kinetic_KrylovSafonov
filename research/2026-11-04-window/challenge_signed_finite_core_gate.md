# A signed stopped core response is sufficient for the finite-core gate

Date: 2026-11-04. Author: `/root/core_challenge`.
Status: written auxiliary theorem; independent reconstruction requested.
Abbreviation: SCG.

TCO's direct tagwise component removes the need to transfer a raw absolute
source through a common-feedback Markovization. At a specified actual stopping
time, the exact classical identity therefore retains the SIGN of the core
response. Positive core variation is a sufficient but unnecessary debt.

This note proves a deterministic-terminal version with its complete alive
two-jump component in every dimension. Fixing one r is enough, so its weaker
communication exponent is no restriction for a vanishing-response argument.
It also records the sharper TCO stopping-time variant and an exact stability
estimate which cancels EHC's arbitrarily large heat-induced positive variation.
No vanishing signed response is established for the unrestricted sharp family.

## SCG1. Prelimit data and the finite quantities

Fix `0<sigma<2`, structural `lambda,Lambda`, a finite horizon T>0, and
`0<beta<min(1,sigma)`. For sufficiently small `0<alpha<min(beta,sigma)/4`, use
LFR1's globally bounded smooth classical realizations W_n of the SAME continuous
sharp profile U_alpha on expanding phase cylinders of radius L_n. Retain

    |W_n-U_alpha|<=epsilon_n    on [0,T] x {|x|,|v|<=L_n},
    ||W_n||_infinity<=C(1+L_n)^alpha,
    T W_n+L_(k_n)W_n=g_n,
    ||g_n||_infinity<=eta_n<=C L_n^(alpha-sigma),
    lambda<=k_n<=Lambda,       k_n(w)=k_n(-w).          (SCG1)

The source identity holds on a neighborhood of the cylinder, and all receiving
values are the true globally defined W_n. The prescribed initial tagged law
is balanced and supported in one fixed compact phase set, with the inherited
initial color error and AHB range envelope. We may deliberately choose the
realization on `[0,T+b]` for one fixed b>0 and use only `[0,T]` below. This
choice avoids EHC's endpoint artifact, but is not needed for the finite-n
identity itself and is not asserted to pay the remaining signed response.

Put `l=lambda/2`, `u=Lambda+lambda/2`, `e_I=1-2I`. Fix `0<r<=1`. Construct the
literal tagwise sign law Q_(n,r) with l on `|w|<=r`, and above r with row l
when `e_I delta_w^2 W_n>=0` and row u otherwise. It is the same additive l
baseline plus an independent dominating potential clock of rate

    M_r=C_(d,sigma) Lambda r^(-sigma).                 (SCG2)

Extend the row globally in any of these bounded finite-proposal ways. Let
zeta_n be the actual first exit from `|x|,|v|<L_n`, and set `S_n=T wedge zeta_n`.
The jump-exit value is W_n(S_n,Z_(S_n)), at the actual POST-jump phase.

At original valid sources define

    R_n=(1/2) integral_(|w|<=r) (l-k_n) delta_w^2 W_n nu(dw),

    A_n^I=(1/2) integral_(|w|>r)
                    (k_n-a_I^r)e_I delta_w^2 W_n nu(dw),

    J_(n,r)(T)=E_(Q_(n,r)) integral_0^(S_n) e_I R_n(t,Z_t)dt. (SCG3)

J is SIGNED. For each fixed n both signs are integrable: W_n has bounded
velocity Hessian on the compact stopped source region enlarged by r, so the
core is bounded by a finite constant times `r^(2-sigma)`; its finite coarse
tail is bounded by `C ||W_n||_infinity r^(-sigma)`. The coefficient k_n need
not have derivatives. Source, core and coarse clocks are thus all integrable
at this finite stage, with constants allowed to depend on n. No uniform
positive-variation estimate is used to justify optional sampling.

## SCG2. The exact signed ledger pays endpoint loss and coarse curvature

The same extreme-row algebra as FCS gives

    A_n^I>=(lambda/4) integral_(|w|>r)|delta_w^2 W_n|nu(dw)>=0,

    (T+L_(a_I^r))(I+e_I W_n)=e_I g_n+e_I R_n-A_n^I.   (SCG4)

The stopped classical martingale is a true martingale. One direct justification
is that W_n is globally bounded, while its stopped source/core/coarse drifts
are bounded for each n as explained in SCG1. Its jump martingale is locally
square integrable by the same C2 small-mark bound and bounded large-mark tail;
localization followed by bounded-profile and integrable-drift convergence
gives the stated stopped identity. The true post-exit value remains in it.

For a real a and binary I,

    |clip_[0,1](a)-I|
       <=I+e_I a+dist(a,[0,1]).

Let e_(0,n) be the initial absolute color error and b_n the expected stopped
range overshoot. Optional sampling in (SCG4) yields the stronger combined
bound

    E|clip W_n(S_n,Z_(S_n))-I| + E integral_0^(S_n) A_n^I dt
       <=e_(0,n)+b_n+T eta_n+J_(n,r)(T).              (SCG5)

In particular the right side is nonnegative. J is not replaced by its positive
part, nor by the integral of a positive part. The inherited range and actual
stable maximal estimate give exactly as in LFR2/TCO6

    e_(0,n)+b_n<=C[alpha+epsilon_n+L_n^(alpha-beta)].    (SCG6)

This pays an exit with the actual global W_n bound times its exit probability.
It is not a cemetery-value or incoming-value substitution.

## SCG3. A common deterministic endpoint component for both tagwise laws

Set

    h=c_0/(1+M_r),

where c_0 is small enough that `0<h<T/2`. The complete rows share one fixed
upper stable bound, hence their phase maximal beta moments are structural on
the fixed horizon. Choose one compact incoming phase set K so that, conditional
on either tag, the probability of being in K at T-h is at least 3/4.
For n sufficiently large the exit probability up to that time is at most 1/4,
so the alive K-prefix subprobability is at least 1/2. This mass loss is paid
BEFORE multiplication by the rare final event.

Split from the additive l baseline on the last slab an even selected channel

    (l/2)1_(E_h)(w)nu(dw),
    E_h={A_-/h<=|w|<=A_+/h},

of rate q_h comparable with h^sigma. The fixed constants A_-,A_+ are chosen
below. Require exactly one selected jump at theta_1 in `[T-h,T-3h/4]`, exactly
one at theta_2 in `[T-h/4,T]`, and no other selected jump during the slab.
Also require no POTENTIAL feedback proposal anywhere in that slab. The latter
has probability `exp(-M_r h)>=exp(-c_0)` and leaves the independent additive
baseline unbiased, regardless of the two accepted tagwise feedback rows.

Remove the selected channel from the baseline. Its independent remainder
satisfies, on an event of probability at least 1/2 for c_0 small,

    sup_(T-h<=t<=T)|R_v(t)|<=varepsilon/h,
    |R_x(T)|<=varepsilon,                              (SCG7)

where R_x is the time integral of its velocity remainder. The usual stable
maximal split gives failure probability at most
`C varepsilon^(-sigma) h^(1+sigma)`. This event is independent of the two
selected marks and times and of the potential clock.

Write `a_j=T-theta_j`. For an actual prefix `(x_0,v_0) in K`, the endpoint is

    X_T=x_0+h v_0+a_1 w_1+a_2 w_2+R_x,
    V_T=v_0+w_1+w_2+R_v.                              (SCG8)

Here `a_1 in [3h/4,h]`, `a_2 in [0,h/4]`, and
`a_1-a_2 in [h/2,h]`. Let D_x be a fixed small ball centered at A e_1 and D_v
a fixed small ball centered at -4A e_1, with A sufficiently large compared
with K. On the common endpoint target

    D_x x h^(-1)D_v,

the inverse marks are

    W=V-v_0-R_v,
    w_1=[X-x_0-hv_0-R_x-a_2 W]/(a_1-a_2),
    w_2=W-w_1.                                      (SCG9)

Uniformly in the prefix, both time windows and the good remainder, w_1 is
positive in its e_1 component with magnitude comparable with A/h, and w_2
is negative with comparable magnitude. A sufficiently wide fixed annulus
E_h therefore contains both inverse marks with strict margins. Each selected
mark intensity has density at least `c h^(d+sigma)` there. The absolute
Jacobian of `(w_1,w_2)->(X,V)` is `(a_1-a_2)^d`.

For each tag, combine its actual alive-prefix mass, the quiet potential clock,
the good remainder, the no-other-selected-jump factor, the two mark intensities,
the inverse Jacobian and the two time-window integrals. Its alive endpoint law
dominates

    c h^(d+2+2sigma) 1_(D_x x h^(-1)D_v) dx dv.       (SCG10)

The entire successful slab has `|V|<=C/h` and `|X|<=C`, uniformly on these
inverse marks. For n large AFTER r is fixed, choose L_n larger than these
bounds with a strict margin. Every path in (SCG10) then stays inside the
classical cylinder during the entire slab. No small exit probability is
subtracted from its already tiny mass.

The common submeasure in (SCG10) has mass at least `c h^(2+2sigma)`. Thus every
common Borel endpoint readout F in [0,1] obeys

    E[1_(T<zeta_n)|F(Z_T)-I|]>=c h^(2+2sigma).         (SCG11)

Balanced tags and the identity `F+(1-F)=1` give this immediately after
integrating the common component. Strict survival at T is automatic on that
component. All failure branches and true exit values stay in the original law.

## SCG4. The signed deterministic-terminal gate

Take `F(z)=clip W_n(T,z)` in (SCG11). Its left side is no larger than the full
nonnegative stopped loss in (SCG5). Since `h` is comparable with `r^sigma`
for `0<r<=1`, (SCG5)--(SCG6) prove, for n large after fixed r,

    J_(n,r)(T)+C[alpha+epsilon_n+L_n^(alpha-beta)+T eta_n]
                                   >=c r^(2sigma(1+sigma)). (SCG12)

All constants are structural after the fixed horizon and compact initial law
have been selected. In particular, a proof that the SIGNED J tends to zero
along one suitably selected fixed-r sharp family would suffice for a
contradiction. It is unnecessary to show that its positive variation K tends
to zero. Nor is uniformity over every permissible realization required: one
sequence of alpha_j tending to zero and good classical realizations with the
displayed errors and their own signed responses tending to zero would suffice.

SCG12 does not itself supply that sequence. Its purpose is to state a weaker,
more cancellation-sensitive remaining obligation without changing the target.

## SCG5. The sharper actual stopping experiment keeps its signed response too

Use instead TCO3--4's literal bounded stopping time tau_r: after a fixed
macroscopic starting interval, stop at the second selected baseline annular
jump, the first selected jump plus h, or the fixed global cap, whichever comes
first. Its successful two-mark event has a common JOINT(time,phase) component
of mass `c h^(1+2sigma)`. Define

    J_(n,r)^stop=E integral_0^(tau_r wedge zeta_n) e_I R_n dt.

The finite-n signed identity (SCG5) applies unchanged at this genuine bounded
stopping time. TCO's joint component applies to the SAME time-dependent readout
`clip W_n(t,z)`. With TCO6's conservative explicit exit subtraction it yields

    J_(n,r)^stop+C[alpha+epsilon_n+L_n^(alpha-beta)+T eta_n]
                     >=c r^(sigma+2sigma^2)-C L_n^(-beta). (SCG13)

This is a distinct signed observable: deterministic endpoint J and stopped J
must not be identified. In d=1, TCO1's deterministic one-jump full-phase
component improves (SCG12)'s power to `sigma(1+sigma)` for the same deterministic
J. These power refinements are useful if r is optimized, but a fixed-r closing
argument needs only one positive common mass.

## SCG6. Tiny same-row source perturbations have tiny SIGNED core response

Let Q be ANY literal actual tagged law whose row a equals l on `|w|<=r` and
has a fixed upper stable bound globally. Its coarse row may be chosen from
a perturbed profile and may differ between tags. Let S<=T be any genuine
bounded stopping time before or at the true source exit. Suppose q is globally
bounded classical, with

    ||q||_infinity<=epsilon,
    d_q:=Tq+L_kq,       |d_q|<=eta_q before S.

Use the SAME original row k in R_r[q]. Its exact generator identity is

    Tq+L_aq=d_q+R_r[q]+C_(a,k)^r[q],

    C_(a,k)^r[q]=(1/2) integral_(|w|>r)(a-k)delta_w^2q nu(dw).

The finite tail gives `|C_(a,k)^r[q]|<=C epsilon r^(-sigma)`. Applying the
stopped classical formula, including e_I as an initially measurable constant,
proves

    |E_Q integral_0^S e_I R_r[q]dt|
                  <=2epsilon+T eta_q+C T epsilon r^(-sigma). (SCG14)

There is no frequency, Hessian or positive-variation cost. The expectation is
on the actual newly built law; no original-law occupation estimate is inserted.
For each fixed smooth q, integrability is first justified by stopped compact
derivative bounds as in SCG1. The right side is then uniform in those bounds.

EHC's perturbations have `eta_q<=C epsilon rho^(-sigma)`. Thus their signed
contribution tends to zero when epsilon rho^(-sigma) tends to zero, even while
their positive-core work diverges. This remains true at TCO's random stopping
time and on the law rebuilt from the perturbed profile. A fixed buffer is not
needed for this cancellation statement.

The limitation is exact: (SCG14) compares the two fields on ONE fixed actual
law and with ONE original row. It does not compare the base field's occupation
under two different sign laws, nor does it compare arbitrary realizations with
different original kernels. Those further stability claims are not asserted.

## SCG7. Coarse sign control is stable in value even at sign changes

The pointwise optimal coarse work can be written without a discontinuous
selector:

    A_k^I[F]=(1/2) integral_(|w|>r)
       [(k-l)(e_I delta_w^2 F)_+ +(u-k)(e_I delta_w^2 F)_-]nu(dw).

Both coefficients are bounded and nonnegative. Therefore a global perturbation
of size epsilon satisfies

    |A_k^I[F+q]-A_k^I[F]|<=C epsilon r^(-sigma).        (SCG15)

If the actual coarse row is selected by F+q but is tested on F, its work differs
from the optimal work for F by at most the same bound: a changed sign requires
`|delta_w^2 F|<=|delta_w^2 q|<=4epsilon`. Consequently the good coarse sign is
lost by only `C epsilon r^(-sigma)` in the drift formula evaluated on F.
This remains a same-source algebraic statement, not a coupling or occupation
comparison between the two selector laws.

## Provenance and remaining task

Inspected exact sources: FCS2--4 in
`../2026-11-03-evening/defect_finite_core_sign_control_source_gate.md`;
TCO3--6 in `../2026-11-03-evening/defect_tagwise_finite_core_stopping_overlap.md`;
LFR1--3 and LFR5 in
`../2026-11-03-evening/counter_localized_finite_core_receiver_bridge.md`;
MRP2--3 in `../../sharp_profile_relaxed_martingale_realization_20261027a.md`.
SCG3 reconstructs the deterministic two-jump component directly, including
the true survival and tagwise-law interfaces. EHC is in
`challenge_endpoint_heat_contamination.md`.

The next analytic action is to estimate one of the SPECIFIED signed responses
in (SCG12) or (SCG13) on deliberately selected buffered classical realizations.
Only that law's source, coarse work and stopped values may be used. The original
full-TSC budget is not automatically a bound on either signed response.
No complete target proof or fixed-parameter counterexample is claimed.
