# Original annular energy and calendar-time spatial purity for stable obstacles

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **SAE35-contact**.
Status: **proved finite-law corollary; independent audit requested**.

Input: SOC35, `challenge_residual_stable_obstacle_contact_and_clock.md`,
exact `c24f9d92cdc55c8d19b2bd5baf468d1240afd47f`, independently audited in
`audits/contact_audit_residual_stable_obstacle_clock.md`, exact
`50f1bcb45bd5044ead2add25f1156beacc94dd7b`.

SOC pays auxiliary energy for the frozen Snell value S. It does not pay
the full auxiliary small-mark energy of the original G. Nevertheless its
honest high-feature killing gives a uniform value comparison, sufficient
to transfer energy on every fixed mark annulus. This has a direct
calendar-time spatial-purity consequence on the actual auxiliary source
measure. It supplies no spatial communication lower bound.

## 1. A global comparison at every true receiver

In one frozen SOC excursion choose

    D(t,x)={v in the legal velocity source:G(t,x,v)>1-zeta},
    0<zeta<1.

The finite obstacle has `G<=S<=1` inside D and `S=G` outside D. Hence
on the ENTIRE velocity receiving space,

    0<=S-G<=zeta.                                     (A1)

This includes a receiver outside the velocity source and a receiver
causing feature loss. There is no exterior extension error in A1.
The comparison uses the particular forced-boundary construction; it
need not hold for an unrestricted obstacle built on a larger live set.

Let the residual control interval be `[eta_0,M]` with `eta_0>0`, as in
SOC or its widened-floor variant. One step of duration h has paired
mark probabilities `h a_j omega_j/2`, and a holding probability.
For a fixed nonnegative mark cutoff `chi_j<=1`, put

    Omega_chi=sum_j chi_j omega_j.

Writing `W=S-G`, A1 gives `|Delta W|<=zeta` at each actual transition.
Consequently

    |Delta G|^2 <=2|Delta S|^2+2zeta^2

on a nonholding transition; both increments vanish on a holding
transition. Conditional expectation and summation give

    E sum_aux chi(mark)|Delta G|^2
       <=2 E sum_aux |Delta S|^2
                            +2 zeta^2 M Omega_chi E U_aux.       (A2)

The final true exit step is included on both sides. The same inequality
holds after summing excursions with their different frozen S values.

## 2. Exact auxiliary source measure and quadrature order

Index physical reset times by m. Excursion m freezes its actual calendar
time and position `(t_m,X_m)` and has pre-step velocities `V_(m,n)`,
`0<=n<tau_m`. With its step duration h, define the finite expected measure

    nu_i(dt dx dv)
      =E_i sum_m h sum_(n<tau_m)
                         delta_(t_m,X_m,V_(m,n))(dt dx dv).       (A3)

The subscript i denotes the immutable initial cohort, which is the
current high-feature class until the declared first class/feature exit.
Its total mass is `E_i U_aux`. The auxiliary clock advances in A3, but
the calendar coordinate remains t_m throughout an excursion. In
particular nu_i may have atoms in calendar time. No density in that
coordinate, and no replacement by physical elapsed time, is assumed.

At every source of nu_i, `G_i>1-zeta`. The energy in A2 is exactly the
discrete controlled mark energy integrated against A3. Since each
`a_j>=eta_0`, it controls eta_0 times the corresponding bare paired
energy with weights omega_j.

To infer a CONTINUUM receiving-ball statement from the finite atomic
marks, the following quadrature premise must be imposed explicitly.
Fix a smooth even cutoff chi(w), supported on a finite annulus bounded
away from zero, and equal to one on the desired receiving mark range.
At the fixed native/classical stage choose the positive quadrature so
that uniformly on the compact live source region, for both original
fields,

    |Gamma_chi(G_i)-Gamma_(J,chi)(G_i)|<=epsilon_Gamma,
    Omega_chi<=C_chi,                                (A4)
    Gamma_chi(G)(t,x,v)
        =int chi(w)|G(t,x,v+w)-G(t,x,v)|^2 nu(dw).

The paired finite version uses the average of the plus and minus square
increments. Evenness of chi and nu makes these conventions agree.
The original receiving fields must be continuous on the corresponding
finite receiver box. Then A4 is ordinary uniform quadrature of their
continuous squared increments. It can be added to SOC's finite list of
extremal-operator quadrature requirements after the stage, zeta and q
are chosen. No continuity of the original measurable row is needed,
and no regularity of the frozen Snell value S is being assumed.

Combining A2--4 gives the original continuum annular bound

    int Gamma_chi(G_i) dnu_i
      <=(2/eta_0) E_i sum_aux |Delta S|^2
        +[2 zeta^2 M C_chi/eta_0+epsilon_Gamma] E_i U_aux. (A5)

Thus if the SOC Snell energy tends to zero, expected auxiliary clock
stays bounded, zeta tends to zero, and epsilon_Gamma tends to zero in
the stated fixed-stage quadrature order, the left side tends to zero.
This conclusion concerns the literal original G_i at its actual
auxiliary sources and true velocity receivers.

There is no claim uniform as chi approaches the singular origin:
`C_chi` diverges there. In particular A5 is not a proof of full auxiliary
`Gamma_k(G_i)` control. It also does not legalize the original kinetic
source on paused auxiliary motion.

## 3. A deterministic receiving-ball purity lemma

The following measure statement isolates the needed consequence. Let
`m_i` be two finite measures on calendar phase `(t,x,v)`, supported on
`|v|<=R_src`, with

    G_i(t,x,v)>=1-zeta_i     at m_i-almost every source,
    0<=G_i<=1,  G_0 G_1<=c_+<1

on the full common receiving space. Choose one fixed velocity ball U
of positive finite volume, separated from the source velocity ball.
Choose the cutoff chi in A4 equal to one for every mark `u-v` with
`u in U` and `|v|<=R_src`. Then there is a structural finite constant
`C_U` such that

    int_U |G_i(t,x,u)-G_i(t,x,v)|^2 du
                                      <=C_U Gamma_chi(G_i)(t,x,v). (A6)

This uses only the lower bound of `|u-v|^(-d-sigma)` on that fixed mark
range. In particular the singular mark origin is never used.

Define functions of the literal calendar position by

    H_i(t,x)=|U|^(-1) int_U [1-G_i(t,x,u)]^2 du.

At every receiver at least one of G_0,G_1 is at most `sqrt(c_+)`.
Therefore

    H_0+H_1 >= d_*:=(1-sqrt(c_+))^2>0.              (A7)

Let `bar m_i` be the `(t,x)` marginal of m_i. From A6 and the high own
source value,

    int H_i dbar m_i
       <=2 zeta_i^2 |m_i|+(2C_U/|U|)
                                      int Gamma_chi(G_i) dm_i.   (A8)

Write `rho=bar m_0+bar m_1` and `p_i=dbar m_i/drho`. Their quadratic
spatial overlap, retaining the actual calendar coordinate, is

    B(bar m_0,bar m_1)=int p_0 p_1 drho.

Since `p_0+p_1=1`, equations A7--8 yield

    d_* B(bar m_0,bar m_1)
      <=sum_i int H_i dbar m_i
      <=sum_i [2zeta_i^2 |m_i|
                   +(2C_U/|U|) int Gamma_chi(G_i) dm_i].          (A9)

The maximal common submeasure has mass `int min(p_0,p_1)drho`, which
is at most `2B`. Hence vanishing right side gives vanishing actual
calendar-time spatial common mass. The proof requires neither a phase
density nor a law selection shared between the cohorts. Such a shared
selection is a separate premise for any proposed communication lower
bound.

## 4. Application to the actual SOC carrier

Apply A9 to `m_i=nu_i`, using A5 and the honest high-feature stop.
This proves spatial purity of the actual auxiliary-clock carrier after
pushing forward to `(calendar time, physical position)`. No auxiliary
age is substituted for calendar time and no comparison of paths at
different clocks is invoked.

The same argument can pool the physical source measure `mu_i` with
`nu_i`, using `m_i=mu_i+nu_i`. Physical source values obey the same high
feature condition, and SOC's physical `Gamma_c(G_i)` bound controls
`Gamma_chi(G_i)` there. The two contributions retain their own clocks
inside the measure but have the SAME calendar `(t,x)` projection.
Uniformly bounded total mass and A5 then imply purity of this pooled
actual source carrier.

This is a resource-transfer result, not the needed opposite conclusion
of positive overlap. It strengthens the auxiliary interface by paying
literal original receiving values on the one finite annulus needed for
velocity purification. Full small-mark auxiliary energy, an auxiliary
material-source identity, and same-time spatial communication remain
distinct unproved obligations.
