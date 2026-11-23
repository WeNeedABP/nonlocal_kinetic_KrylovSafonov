# ETQ35 — Exponentially tightening quadratics retain the contact loss

20 November 2026. Author: `/root/envelope`. **Written auxiliary result;
independent review requested.** The target theorem remains open.

This note retains the distinction between contact loss and quadratic contact
displacement in DCP35. A deterministic tightening of the quadratic absorbs
part of the curvature error. It gives a logarithmically vanishing deficit
and receiving-gap bound at fixed final quadratic scale when the starting
deficit and source are O(alpha). All contacts must still lie in the original
source domain. No receiving-law overlap or native-field compactness is claimed.

Inputs read in full: ECR35 v2
`envelope_nonsmooth_contact_kinetic_comparison.md`,
`932eab201fe6a245074b3dbfcb6f5496917ce173`; DCP35 v2
`envelope_deficit_dependent_curvature_and_propagation.md`,
`271ca78869e7893ef6941388e94f48e041c06dee`.
Both have requested independent delta review. The derivation below is new.

## 1. Fixed scalar parameter: exact contact loss versus variance

Let Q0(t)>0 solve Q0'+B^TQ0+Q0B=0 and set Q_kappa=kappa Q0. Fix the SAME
bounded globally continuous auxiliary obstacle fhat≥f, agreeing with the
original f near all possible legal contacts for the entire parameter range
[kappa0,kappa1]. The cutoff construction in ECR35 uses the largest contact
ellipsoid, which occurs at the smallest parameter kappa0>0. Define

    U_kappa=q_kappa−conv(q_kappa−fhat),
    H_kappa=M−U_kappa,
    q_kappa=z^TQ_kappa z/2.

At fixed (t,z), the common-offset representation is

    U_kappa(t,z)=sup_(theta,y) [Σ theta_i fhat(t,z+y_i)
                              −(kappa/2)Σ theta_i y_i^TQ0(t)y_i],
    Σ theta_i y_i=0,       theta_i≥0,       Σ theta_i=1.       (T1)

Therefore U_kappa is convex and nonincreasing in kappa, and H_kappa is
concave and nondecreasing. At every parameter differentiability point,
the same fixed-competitor two-sided argument as ECR35 gives, for EVERY active
representation,

    partial_kappa H_kappa=(1/2)Σ theta_i y_i^TQ0 y_i,
    ell_kappa:=Σ theta_i[M−f(t,z_i)]
                =H_kappa−kappa partial_kappa H_kappa ≥0.      (T2)

The original f, rather than fhat, occurs because every active contact is
legal and fhat=f there. The exact identity without parameter differentiation
is

    H_kappa=ell_kappa+V_kappa,
    V_kappa=(1/2)Σ theta_i y_i^TQ_kappa y_i.                   (T3)

The positive-curvature proof in DCP35 only requires ell_kappa; replacing it
by the larger H_kappa was a relaxation. Its unreduced comparison is

    Y U_kappa ≤ L_lambda U_kappa+A−D_kappa
                  +C0(Lambda−lambda)
                     [kappa S0(t)]^a ell_kappa^(1−a),        (T4)

where a=sigma/2, S0(t)=||(Q0(t))_vv||, and D_kappa is the ORIGINAL full
receiving contact gap (with any additional favorable contact birth retained).

## 2. A varying quadratic gives the scale drift directly

To avoid assuming parameter differentiability along a stochastic path, derive
the time-dependent identity directly. Fix a comparison horizon T>0, backward
reference starting time t0, and tightening rate b>0. Set

    kappa(t)=kappa0 exp[b(t0−t)],
    Q(t)=kappa(t)Q0(t),
    kappa_r:=kappa(t0−r)=kappa0 exp(br),
    kappa1=kappa0 exp(bT).                                  (T5)

Then

    Q'+B^TQ+QB=−bQ.                                        (T6)

The phase regularity, attainment and time-Lipschitz proof of ECR35 use only
positive C1 Q and remain valid. Repeating its exact time derivative and
common-gradient algebra gives the modified transport formula

    YU=Σ theta_i Yf(z_i)
               −(1/2)Σ theta_i y_i^T[Q'+B^TQ+QB]y_i
      =Σ theta_i Yf(z_i)+b V.                              (T7)

Here V=H−ell by T3. This calculation never differentiates active contacts,
and never requires partial_kappa H to exist on the realized path. It holds
a.e. on the same legal sender region as ECR35.

For the backward constant-row reference generator Gref=−Y+L_lambda, T4–T7
therefore imply

    Gref H ≤ A−D+bH
           +C0(Lambda−lambda)[kappa(t)S0(t)]^a ell^(1−a)
           −b ell.                                        (T8)

For every c≥0 and ell≥0, direct one-variable maximization gives

    c ell^(1−a)−b ell
      ≤ a(1−a)^((1−a)/a) c^(1/a) b^(-(1−a)/a).              (T9)

The maximum is at ell=[c(1−a)/b]^(1/a), with the zero case immediate. Applying
T9 to c=C0(Lambda−lambda)[kappa S0]^a yields

    Gref H−bH
      ≤ A−D+C1 (Lambda−lambda)^(1/a)
                         kappa(t) S0(t) b^(-(1−a)/a).        (T10)

C1 depends only on d,sigma. This is the new useful discounted inequality.
The receiver gap D and the contact variance have not been interchanged.

## 3. Stopped comparison including all true exit values

Use the SAME constant-row backward reference R_r and true first exit tau as
in DCP35. The live sender region and tau are declared independently of the
contact selection. Assume T stays above the legal bottom time boundary.
Set

    H_r=H(t0−r,Z_r),       d0=H(t0,z0).

The stopped discounted Dynkin formula for T10 gives

    E[e^(−b(r wedge tau)) H_(r wedge tau)]
      +E integral_0^(r wedge tau) e^(−bu) D(R_u)du
      ≤ d0+A(1−e^(−br))/b
        +C1 (Lambda−lambda)^(1/a) kappa0 b^(-(1−a)/a)
                              integral_0^r S0(t0−u)du.       (T11)

The source bound uses the full interval only to enlarge a nonnegative term.
The equality e^(−bu)kappa_u=kappa0 is exact on the live path. The left terminal
value is at the ACTUAL exit time, including a jump exit. DCP35's cutoff and
jump-compensation proof justifies the same extended Dynkin formula here.

Since r wedge tau≤r, multiplication by e^(br) only enlarges the terminal and
gap weights. Consequently the unweighted stopped deficit and unweighted
integrated gap satisfy

    E H_(r wedge tau)+E integral_0^(r wedge tau)D(R_u)du
      ≤ e^(br)d0 + A(e^(br)−1)/b
        +C1 (Lambda−lambda)^(1/a) kappa_r b^(-(1−a)/a)
                              integral_0^r S0(t0−u)du.       (T12)

In the terminal term at an early exit the envelope is the one with its REAL
parameter kappa_tau. Replacing it by H_(kappa_r) at that exit is not licensed
by T12, since H is nondecreasing in kappa. On the live terminal population the
parameter is exactly kappa_r. This distinction matters in contact transport.

The stronger weighted statement T11 is retained for uses that need source
time information; T12 is only its convenient nonnegative consequence.

## 4. Logarithmic vanishing at fixed final curvature

Suppose a family has starting deficit d0≤C alpha and upper source A≤C alpha,
with 0<alpha<1/2. Fix T, a terminal curvature parameter kappa1, and a number
eta in (0,1). Choose

    b=(eta/T)log(1/alpha),
    kappa0=kappa1 alpha^eta.                                (T13)

Then e^(bT)=alpha^(−eta). T12 at r=T gives

    E H_(T wedge tau)+E integral_0^(T wedge tau)D(R_u)du
      ≤ C alpha^(1−eta)(1+1/b)
        +C_(d,sigma,lambda,Lambda,eta) kappa1
           [T/log(1/alpha)]^((2−sigma)/sigma)
                              integral_0^T S0(t0−u)du.       (T14)

For S0≤Sbar this is

    O(alpha^(1−eta))
       +O(kappa1 Sbar T^(2/sigma)
                                 [log(1/alpha)]^(−(2−sigma)/sigma)). (T15)

The second term tends to zero for every fixed kappa1 and every sigma<2.
It also tends to zero for kappa1=[log(1/alpha)]^theta whenever
0≤theta<(2−sigma)/sigma. This is a genuine improvement over a fixed positive
T, fixed-kappa amplitude or deficit-only propagation bound.

The necessary original-source contact domain grows like kappa0^(−1/2), with
the Q0 anisotropy included. It is finite for every fixed alpha and must be
placed INSIDE the original equation domain before applying the argument.
An expanding native classical stage may permit this in the prescribed
alpha-first parameter choice, then classical-stage limit; a fixed small
physical source cylinder need not. The original bounded source A has to hold
on that entire legal contact region. T14 does not infer it from a source
bound only at the starting point.

## 5. Contact displacement and what is still unproved

At live reference age T, T3 and the terminal contact coupling give

    E_live ell_T +(1/2)E_live Σ theta_i
               |[kappa1 Q0(t0−T)]^(1/2)(z_i−Z_T)|^2
      =E_live H_T ≤ the right side of T14.                   (T16)

Thus at fixed terminal Q0 and kappa1, the contact coupling has vanishing
quadratic displacement as alpha decreases. Dividing T15 by kappa1 gives
a displacement rate of order [log(1/alpha)]^(−(2−sigma)/sigma), plus the
displayed initial-source term. The same estimate pays the integrated ORIGINAL
receiver gap on the very same contact/reference experiment.

This does NOT automatically identify f at contact points with f at the smooth
reference sender: the native fields can change with alpha and have no proved
uniform modulus at this logarithmic displacement scale. Contact pushforwards
can concentrate even while their Wasserstein distance to a smooth sender law
vanishes. Distinct complementary fields could in principle be sampled on
different fine contact sets. No such configuration satisfying the full target
PDE is constructed here, but this observation locates the remaining transfer
obligation precisely.

The next executable test is to combine the retained receiving-gap term with
the vanishing contact transport on the SAME carrier, or prove a quantitative
contact normal-image estimate. Passing kappa1→infinity after a native limit
is not, without a new argument, convergence of the envelopes to a changing
original field. No original Hölder estimate is concluded from T14 alone.
