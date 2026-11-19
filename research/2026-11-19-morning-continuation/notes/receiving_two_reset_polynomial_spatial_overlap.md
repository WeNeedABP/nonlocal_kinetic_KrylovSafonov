# Two genuine resets give a polynomial spatial overlap

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **PRF32**, version 1.1. Status: proved auxiliary estimate;
independent audit requested. This sharpens the quantitative communication
input for WFM32/SHF32/SFS32. It does not bound their native source defect
and does not resolve the unrestricted target.

Sources read completely: NDF, `research/2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md`,
`0f184cb691962419934f90accfa723bed27e1a36`; WFM32,
`alternative_weighted_forecast_overlap_and_source_margin.md`,
`f43407fab16c3ccc23b3dbecd9362e0802275c02`, and its receiving audit
`6a0b6a0078e7165e1b7e81e59bf52f75cd2572a8`; SHF32/SFS32 as cited there.
QFM32 supplies a different sufficient, stretched-exponential small-time
lower bound. The present two-reset construction gives a polynomial one.
Neither bound is asserted optimal.

## 1. Exact actual-law statement

Write `nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`. Consider two possibly
DIFFERENT conservative actual laws

    dA_t=Y_t dt,
    jump row q_i(t,Y_(t-),w)nu(dw),
    q_i(t,y,w)=q_i(t,y,-w),  ell<=q_i<=U.                (PRF1)

The initial phase points lie in a fixed compact set. The laws are the
finite-interlacing realizations used in SHF/SFS: below a fixed positive
inner cutoff the multiplier is a state-independent deterministic positive
scalar, allowed to depend on time; above it there are bounded-rate
state-dependent proposals. Equivalently one may use a state-independent
time-dependent Levy core with uniform positive stable bounds and a finite
proposal remainder. All estimates below are UNIFORM
in that cutoff and in the two rows. The proof does not assume uniqueness
for arbitrary selected weak solutions or a Markov property of an
unselected limiting law.

There are structural `c,h0>0`, also depending on the initial compact,
such that, for `0<h<=h0`, the two actual terminal spatial laws have a
common submeasure of mass at least

    c h^(d+2sigma+2).                                  (PRF2)

Moreover this submeasure can be extracted from cohorts whose terminal
`|A_h|+|Y_h|` is bounded by ONE fixed structural constant. Consequently
(PRF2) also holds for the weighted spatial measures

    E_i[psi_i(A_h,Y_h) 1_(A_h in da)]                   (PRF3)

whenever `psi_i` have one common positive lower bound on that compact.
Fixed positive initial tag weights only change c.

On a uniformly bounded affine forecast chart away from its focus, the
original velocity is a bounded linear combination of A and Y. Thus the
weight `psi(v)=(1+|v|^2)^(-(d+sigma)/2)` in WFM32 is admissible. The
ordinary-time, time-retaining weighted overlap on `[T/2,T]` satisfies

    m_psi(T)>=c T^(d+2sigma+3),  0<T<=T0.              (PRF4)

The forecast focus and chart bounds are fixed here; this is not a
uniform assertion through an unbounded or degenerating chart.

## 2. Two uniform estimates used after conditioning correctly

Fix `0<beta<min(1,sigma)` and write `kappa=1+1/sigma`. The actual full
upper row and evenness give, uniformly at every actual starting state,

    E sup_(s<=t)|Y_s-Y_0|^beta <= C t^(beta/sigma).     (PRF5)

This follows by integrating NDF2's capped maximal tail estimate. It
also applies to every positive even residual row constructed below.
If one imposes a finite deterministic list of jumps, apply this estimate
to the residual increments on the intervening time intervals. Their
sum, after subtracting the imposed step jumps, still satisfies (PRF5),
with a constant depending only on the number of imposed jumps. This
assertion is used conditionally on the independent proposal schedules
and their imposed marks; it is NOT a claim that the original martingale
estimate survives arbitrary conditioning on successful rare events.

NDF1.2 gives a uniform bounded first derivative for the density of

    t^(-kappa) int_0^t (Y_s-Y_0) ds.                    (PRF6)

The centering only multiplies its Fourier transform by a phase. Its
beta moment is uniformly bounded by PRF5. If p is any such centered
unit-scale density, integration on a ball of radius R and its complement
gives, for `|e|<=1`,

    ||p(.+e)-p||_1 <= C(R^d |e|+R^(-beta)).

With `zeta=beta/(d+beta)` and `R=|e|^(-1/(d+beta))`, therefore

    ||p(.+e)-p||_1 <= C min(1,|e|^zeta).               (PRF7)

For a future displacement of duration t, the scale in PRF7 is t^kappa.
The bound is uniform in the starting velocity, the deterministic time
interval, and the residual rows. No L1 bound on a density gradient,
velocity density, or regularity of q in y is assumed.

## 3. Actual even channels and exact re-splitting

Choose a small fixed `eta>0`, to be specified later, and set

    delta=eta h, L=C0/delta,
    I1=[0,delta/4], I2=[delta,5delta/4].                (PRF8)

C0 is a sufficiently large fixed constant depending on the initial
compact. Choose an even smooth probability density rho supported in
B2 and bounded below on B1. Put `rho_L(w)=L^(-d)rho(w/L)` and reserve
the first state-independent even channel, active only in I1,

    J1(w)=k1 rho_L(w),  k1=a1 L^(-sigma).              (PRF9)

For a sufficiently small structural a1, J1 is at most `ell nu/8`
pointwise. This channel has an independent constant Poisson clock k1.

Let rho0 be an even smooth probability density supported in B1, put
`R=4L`, and reserve in I2 the paired reset channel

    J2(y,w)=k2 1_(|y|<=R)[rho0(y+w)+rho0(y-w)],
    k2=a2 (R+1)^(-d-sigma).                           (PRF10)

It is even in w. It is implemented by an independent clock 2k2,
a mark u of density rho0, and a fair sign. At a positive-sign proposal
inside the gate the new Y is u; at a negative-sign proposal it is
`2y-u`. Outside the gate the proposal is null. Thus every proposal
clock is state-independent, including proposals which are not accepted.
For small a2 this channel also lies below `ell nu/8`.

Here is a finite-interlacing justification that this is a decomposition
of the SAME actual law. The finite, even, state-independent density

    D2(w)=2k2 ||rho0||_infinity 1_(|w|<=R+1)

dominates J2(y,w) for every y and is at most `ell nu/8` after decreasing
a2. D1=J1 serves as its own envelope. On the original state-independent small-jump
core subtract the active D1+D2; the remainder is a genuine positive
state-independent Levy measure. Restore its finite positive difference
`D1+D2-J1-J2` by proposals, and keep the original finite outer proposals
with the same subtraction there. This constructs the residual full row
`q_i nu-J1-J2` by explicit finite interlacing. Its multiplier is even
and remains between fixed positive structural bounds. Adding the two
reserved independent channels restores exactly the original row.
Uniqueness of the original finite-interlacing law identifies the path
law, rather than an arbitrary alternative solution of its generator.

All clocks, signs and channel marks are independent of the residual
driving randomness before they are imposed. Conditioning on a complete
reserved proposal schedule consequently leaves a well-defined residual
even row on each interval, with forced channel events at the specified
times. In particular, conditioning on no further second proposals
leaves the residual row until I2 ends; it does NOT leave the unmodified
original row during that interval. NDF and PRF5 apply to this residual
continuation, whose full stable bounds are uniform.

## 4. A rare event with a fixed relative common position component

Select exactly one first-channel jump in I1, at s1, and exactly one
second proposal in I2, at s2, with positive sign. The exact proposal
probability is

    P_*=(k1 |I1| e^(-k1|I1|))
        (k2 |I2| e^(-2k2|I2|))
       >=c delta^(d+2sigma+2).                       (PRF11)

The two times are conditionally uniform on their respective intervals.
The first mark has density rho_L, the reset mark u has density rho0,
and all these variables are independent of the residual drivers.
At this point success of the actual second reset has NOT been assumed.

For initial point `(a_i,y_i)` write `d12=s2-s1`, so
`3delta/4<=d12<=5delta/4`. In the absence of residual increments, the
position at the second reset would be

    Abar=a_i+s2 y_i+d12 w1.                           (PRF12)

Fix ONE smooth compactly supported probability density r in B1. The
choice of C0 ensures that, for every allowed initial point and schedule,
the density in w

    a0 d12^d r(a_i+s2 y_i+d12 w)                     (PRF13)

is bounded above by rho_L(w), for one fixed `a0>0`. Indeed its support
lies in B_L, where rho_L is bounded below by `c L^(-d)`, and
`d12 L` stays in one fixed compact positive interval. It integrates
to a0 and makes Abar have exactly density r.

Extract this submeasure of the actual first mark. Its density is allowed
to depend on both independent scheduled times. This is solely a
measurable analysis selection of a submeasure of already constructed
actual histories; it is not an anticipative control, a replacement
physical law, or a source estimate for a changed cohort. No such
source estimate is used in this communication proof.

Before the second proposal, set

    E_i=A_(s2)-Abar
       =int_0^s2 [Y_s-y_i-w1 1_(s>=s1)] ds.

Conditional on ANY first mark and the two schedules, PRF5 applied to
the residual intervals yields

    E|E_i|^beta <= C delta^(beta kappa).               (PRF14)

The fixed relative extraction a0 preserves this estimate with only a
structural factor. Similarly, since `|w1|<=2L` and the initial y is
bounded, the actual second gate fails with conditional probability at
most

    C delta L^(-sigma) <= C delta^(1+sigma).           (PRF15)

These are errors RELATIVE to the specified proposal schedule and
first-mark cohort. No unconditional error is divided by P_*.

## 5. Future smoothing removes the residual position error

On actual success of the positive reset, the true new velocity is u.
Conditional on s2 and u, the remaining velocity law is independent of
the past position, because the original and residual rows in PRF1 are
position-independent. Let D_i denote its spatial displacement until h.
The duration is at least h/2 if eta is sufficiently small. Conditional
on the past, its distribution is this same kernel from `(s2,u)`.

To compare with a probability reference, one may analytically attach
that same kernel also to failed prepaths. Removing these artificial
extensions costs at most PRF15; no failed proposal is called an actual
reset. For the extended prepaths, conditional translation smoothing
PRF7 and PRF14 give

    TV(Law(Abar+E_i+D_i), Law(Abar+D_i))
       <= C E min(1,(|E_i|/h^kappa)^zeta)
       <= C eta^(kappa zeta).                        (PRF16)

Here `zeta<beta`, so the beta moment suffices. Although E_i and Abar
can be dependent, the comparison is performed conditionally on both,
using a future kernel independent of them; integration then gives the
displayed inequality. The joint law of Abar,s2,u in the reference has
Abar density r independently of s2,u by PRF13.

Since |u|<=1, PRF5 also gives `E|D_i|^beta<=C h^beta`. Translation
continuity of the fixed smooth r therefore shows

    TV(Law(Abar+D_i), r(a)da) <= C h^beta.             (PRF17)

This works for the two DIFFERENT rows separately. It does not couple
their velocity continuations or assert a common terminal velocity law.

Choose eta first so the right side of PRF16 is smaller than 1/32,
then h0 so PRF15 and PRF17 are smaller than 1/32. The actual accepted
cohort submeasure, divided by `a0 P_*`, is within TV distance 1/8 of
the same probability r. This is a subprobability comparison, so lost
gate mass is included in the TV error. Two such submeasures have a
common part at least a fixed fraction of `a0 P_*`, proving PRF2.

## 6. Terminal compactness, weighting, and time retention

After the accepted bounded reset, PRF5 gives

    P(|Y_h|>3 | s2,u,prehistory) <= C h.

Also Abar is in B1, while PRF14 and the future displacement estimate
give `P(|A_h|>3)<=C(delta^(beta kappa)+h^beta)` within the selected
cohort. These are again RELATIVE errors, uniformly in the proposal
times, and not probabilities under the whole original law. Removing
them before the preceding common-part comparison leaves the same
fixed positive fraction of `a0P_*`. This proves the compact-terminal
claim and PRF3.

For WFM's forecast rows on a fixed small physical horizon away from
the focus, the exact chart is `tau=T_*-t`, `A=X/tau`,
`Y=X+tau V`, `dr=dt/tau^2`. Its transformed jump multiplier is
`tau^(sigma+2) q(t,Y,w/tau)` and is independent of A. The clock,
initial compact, and ellipticity bounds are uniform on the fixed
chart. A constant original inner multiplier becomes the deterministic
time-dependent multiplier `tau^(sigma+2)` times that constant, with
cutoff `tau delta_j`. On this fixed chart take the common smaller cutoff
`(inf tau)delta_j`; the remainder is finite, exactly within the law class
in Section 1. Original `V=Y/tau-A`, and `X=tau A`, so terminal compactness
pays the positive WFM weight. Apply PRF2 at every observation time
t in `[T/2,T]`; the common positive scalar change from A to X does
not change common mass. Since the actual weighted laws have the
measurable densities established in WFM, their pointwise minimum
defines a measurable common time-retaining submeasure. Integrating
`c t^(d+2sigma+2)` gives PRF4.

## 7. What is and is not paid

Both actual reset events, their full stable rates, failed-gate losses,
small-mark residual fluctuations, future translation smoothing,
terminal compact restriction and time integration have been priced.
The proof preserves the original conservative law and permits two
different forecast rows. Its full-tail estimates are uniform in the
inner approximation cutoff.

Combining PRF4 with WFM's stopped receiving ledger gives a sufficient
polynomial scale for the communication side of the single/separate
net-source gates. It does not show that the actual conditional native
curvature defect is smaller than that scale. In particular a generic
source bound of order T is still too large for the displayed bound.
The rare cohort above was used only to prove an unconditional actual
spatial overlap; no favorable conditional native receiving height or
label retention is asserted on that cohort.

More precisely, fix the first-height threshold `eta_h>0` in WFM and put
`P=d+2sigma+3`. Its exact same-history inequality WFM10 and PRF4 imply

    D(T)+e_reg(T)+beta_j+s_j T
      +[eta_h T/(C_B'+T)]p_B(T) >= c T^P             (PRF18)

for every fixed sufficiently small T. Here D is the single or separate
NET source debt of the actual scalar feedback law, not a positive-part
source surrogate under a different row. This follows directly from
`(m-y)_++y>=m`; all true height and box exits remain accounted for.

An explicit sufficient STILL-OPEN upper gate is therefore

    D_(alpha,j)(T) <= omega(T) T^P + e_(alpha,j)(T),
    omega(T)->0 as T->0,                             (PRF19)

on the same maximal-horizon causal feedback family, with the other
errors in PRF18 and `e_(alpha,j)(T)` tending to zero for each fixed T
in the native order: first the fixed-alpha inner approximation limit
j, then alpha, with the box and regularizers chosen as in SHF/SFS.
One then chooses a fixed small T with `omega(T)<c`, before those native
limits. The polynomial exponent makes this an executable quantitative
obligation. PRF19 has NOT been proved here; neither initial continuity
nor a generic O(T) source bound supplies it.
