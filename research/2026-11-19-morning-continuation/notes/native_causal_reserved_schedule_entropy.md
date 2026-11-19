# Causal projection of a reserved schedule improves the relative comparison

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **CRS32**, version 1.
Status: actual-law auxiliary comparison and fixed-metric common phase
component. The native metric/retention comparison remains open.

## 1. Scope and the exact inherited likelihood

Use RCS32, `native_reserved_channel_relative_comparison.md`, blob
`baf3fe1648d5ad71e5ab628e453aa08c0e0e0e7a`, and its independent audit
`2327f69d6a2c6abf2d32cccdb1a2dc3da985882c`. Both were read completely.
Its actual decomposition, fixed-schedule residual likelihood,
full-rate entropy identity, local uniqueness, true exit continuation,
and removal of temporary height stops are retained unchanged.

In particular, J is an independent state-independent finite reserved
Poisson channel, EVERY reserved jump is applied, and its future
increments are independent of the full causal filtration. The actual
residual may depend on the past of J, but never on its future. The
reference residual is the additive row m-j, with the SAME J. A
predeclared cohort weight g(J) between zero and one is allowed; a
state-dependent receipt, height or later acceptance gate is not.

The only improvement here is to project that future schedule weight
onto the actual current filtration BEFORE applying the original
source estimate. This costs no new source and makes no assertion
that a future-conditioned process inherits the old source bound.

Write F for the nonnegative source height (U for RCS, V for SMU).
Assume, on the original law before its honest exit tau,

    E[1_(t<tau) F(t,Z_t)]<=B_t,
    rate_entropy(q_actual-j | m-j)
                       <=C[K_0+K_1 1_(t<tau) F(t,Z_t)^a],
    0<a<1.                                             (CRS1)

After the honest exit, q_actual=m. Constants in (CRS1) are fixed
before the native limit. All tails and the literal exit phase remain.

## 2. A terminal second reset and its common reference packet

Take the unit-spatial-gap entrances

    (x_0,v_0)=(-e/2,0), (x_1,v_1)=(e/2,0), |e|=1.

Fix 0<ell<=h/16, h small, and reserve

    j_h(w)=j_0 1_(1/(4h)<=|w|<=2/h), 0<j_0<=lambda/4.

Its rate is c_j h^sigma. Restrict the complete schedule on [0,h]
to exactly two jumps with

    tau_1 in I_1=[h/8,h/4],
    tau_2 in I_2=[h-ell,h-ell/2],
    y in B_(1/100)(0), c in B_(1/(100h))(0).

For each entrance i use the exact ballistic inverse

    w_(1,i)=[y-x_i-(h-tau_2)c]/(tau_2-tau_1),
    w_(2,i)=c-w_(1,i).                                (CRS2)

Then the terminal deterministic phase is (y,c), and the prescribed
marks are in the interior of the reserved annulus. Indeed
`11h/16<=tau_2-tau_1<=7h/8`, while the numerator of w_1 has norm
between `1/2-1/100-1/1600` and `1/2+1/100+1/1600`.
It follows that

    0.55/h<|w_(1,i)|<0.75/h,
    0.54/h<|w_(2,i)|<0.76/h.                           (CRS3)

The harmless upper endpoint 7h/8 can be increased to h if desired;
the stated lower/upper mark bounds use the sharper interval above.
The Jacobian of `(y,c)->(w_1,w_2)` is `(tau_2-tau_1)^(-d)`.
Thus the pulled-back ordered-schedule density p_i is between two
positive constants times h^(d+2sigma), exactly as in RCS8.

Take min(p_0,p_1) on this common parameter box and push it to the
two schedule spaces. The resulting weights g_i<=1 have equal mass

    m_h:=E g_i,       c h^(1+2sigma)ell<=m_h
                                      <=C h^(1+2sigma)ell. (CRS4)

The first time interval contributes h, the second ell, the c-box
contributes h^(-d), and the density contributes h^(d+2sigma).
All factors and the full receiving annulus are retained.

Under the additive residual reference, the terminal noise is
independent of J and is the same for the two entrances. Therefore
these two reference endpoint submeasures are IDENTICAL, of mass m_h.
No state-dependent endpoint map is differentiated.

## 3. The predictable schedule weight has three different sizes

Fix either i, write g=g_i, and let

    M_t=E[g(J)|F_t],   m_1=h^(1+sigma),
    m_2=ell h^sigma,  so m_h is comparable to m_1 m_2. (CRS5)

Future reserved increments are independent of F_t, even though the
actual residual law depends on past reserved increments. Consequently
M_t is a function only of the already observed reserved schedule.
This is precisely where causality is used.

Before a valid first reset, `M_t<=C m_1 m_2`. After a valid first
reset but before the second, `M_t<=C m_2`. After a valid second
reset, `M_t<=1`. An invalid schedule prefix gives M_t=0. These
bounds follow simply by dropping every mark restriction and the
acceptance weight and bounding the probabilities of the remaining
required independent Poisson events in I_1 and I_2. The probability
of a valid first-reset prefix is at most C m_1; a second reset can
occur only during the final ell-long strip, and the probability
of a valid two-reset prefix is at most C m_1 m_2.

For every nonnegative F_t measurable in F_t,

    E[g 1_live F_t^a]=E[M_t 1_live F_t^a].             (CRS6)

Split the right side by those three disjoint prefix stages. The
original, UNCONDITIONED source and Holder give

    E[M_t 1_live F_t^a]
      <=C m_h B_t^a
         +C m_2 B_t^a m_1^(1-a)
         +C 1_(t>=h-ell) B_t^a m_h^(1-a).             (CRS7)

For example the middle bound is
`C m_2 (E[1_live F_t])^a P(first-prefix)^(1-a)`.
No conditional source assertion is used. The first term can be
absorbed into the second since m_1<=1.

## 4. Relative entropy on the same complete cohort

Apply the exact fixed-J likelihood entropy from RCS and integrate
against g(J)Pi(dJ). The constant term has `E g=m_h` exactly; for
the height term use (CRS7). If B_t<=B_h on [0,h], then

    KL(P_g||Q_g)
       <=C{K_0 h+K_1 B_h^a
                    [h m_1^(-a)+ell m_h^(-a)]}.       (CRS8)

More precisely B_h^a h and B_h^a ell can be replaced by the
corresponding integrals of B_t^a over the whole and terminal strips.
RCS's temporary-height construction proves this first with bounded
action. Its difference from the actual weighted cohort is at most
the original height-hit probability B_h/N, which tends to zero as
N increases. Hence the same full-law lower-semicontinuity argument
proves (CRS8), without leaving a height cutoff in the actual row.

Pinsker now gives the RELATIVE endpoint estimate

    ||mu_(i,g_i)-nu_h||_TV
            <=C m_h [right side of (CRS8)]^(1/2).     (CRS9)

If both relative errors are sufficiently small, the two actual full
phase laws have a common component of mass at least m_h/2. The
original true exits are included by midpoint continuation. A live
component loses only the original two exit probabilities, as in RCS.

## 5. What the exponents actually imply

For a genuine zero-birth source B_t<=C_s t, (CRS8) becomes

    KL<=C{K_0 h+K_1 C_s^a
             [h^(1-sigma a)+ell^(1-a) h^(-2sigma a)]}. (CRS10)

Thus, when a<1 and sigma a<1, choose ell=h^p with

    p>max(1,2sigma a/(1-a)).                            (CRS11)

Then both terms tend to zero as h decreases at FIXED constants.
The small classical birth correction is retained by substituting
B_h=b0+C_s h in (CRS8), and only then letting j tend to infinity
at fixed alpha and all comparison parameters.

For the ORIGINAL unsmoothed q_U, RCS3 has

    a=sigma/[2(1-kappa)],   sigma<kappa<1-sigma/2.

Such kappa exists exactly for sigma<2/3; then a<1 and sigma a<1.
Consequently the native zero-birth common phase component extends
from RCS's sigma<1/2 restriction to EVERY sigma<2/3. The row,
original source, curvature reserve and actual contacts are unchanged.
This is the complete range of the full-action input being used;
no assertion beyond it follows from this argument.

For a bounded NONZERO entrance B_h<=C_B, the corresponding conditions
are instead

    a(1+sigma)<1,
    p>max(1,(1+2sigma)a/(1-a)),                         (CRS12)

because (CRS8) contains
`h^[1-(1+sigma)a]` and
`ell^(1-a) h^[-(1+2sigma)a]`.

The smoothed selector from SDE32, blob
`1a0d1f018dca1e6deb955d016ff10a3530c8b92e`, has a full action bound
of form (CRS1) with

    a=sigma/[2(2-kappa)], sigma<kappa<2-sigma/2,
    K_0+K_1<=C[1+(M_(Q,eta)/epsilon)^(2a)].            (CRS13)

Indeed integrate its capped estimate SDE5 against the UNWEIGHTED
stable measure: `int_0^1 min(1,A^2 r^[2(2-kappa)]) r^(-1-sigma)dr`
is at most C A^[sigma/(2-kappa)] when 2(2-kappa)>sigma.
The bound `(1+sqrt V)^(2a)<=C(1+V^a)` proves (CRS13), including
the finite full outer tail.

For the actual native SMU law, final blob
`9f224af52845aed9e6755efef01dd6abc2fea4f3`, independently audited at
`9bf8edae2fc37d39d34659a4b66919609cfa9b22`, the genuine entrance
is at most eta^2+o_j, and is NOT zero at fixed eta. Its source
therefore uses (CRS12). The interval

    sigma<kappa<2-sigma(1+sigma)/2

is nonempty exactly when sigma<1. Hence the SAME smoothed native
law has a fixed-metric common phase component for EVERY sigma<1,
at a sufficiently small h depending on its retained metric, eta,
epsilon and source constants. The full-action local construction
and reverse comparison use exactly (CRS13), so the actual SMU law
is identified at every fixed classical stage as in RCS.

For an abstract smoothed law with a TRUE zero-birth bound and fixed
constants, (CRS10) would allow sigma<sqrt(5)-1 by choosing kappa
close enough to sigma. This is only a conditional exponent check.
It is NOT an additional native range: letting eta vary to erase
the actual eta^2 birth also changes M_(Q,eta) and the source, and
those changes cannot be omitted.

## 6. What has not been made small

The actual common mass is now of order h^(1+2sigma+p), with p as
chosen above. For the original zero-birth retention certificate, a
sufficient comparison against that mass still asks

    H >= c C_s h^(-2sigma-p),  L>2H+O(1),
    A_Q>=4H exp(2L).                                  (CRS14)

The action constants retain positive powers of A_Q, and the smoothed
case also retains eta and its nonzero birth. The same exponential
metric versus polynomial retention conflict therefore remains for
these sufficient certificates. Smaller terminal ell improves the
relative action but decreases the actual packet mass; it is not a
free communication gain.

This note establishes a causal conditional-weight improvement and
the stated actual-law ranges. It gives neither a common original-
contact image nor a normalized general-spatial-gap theorem. Those
are the next native obligations.
