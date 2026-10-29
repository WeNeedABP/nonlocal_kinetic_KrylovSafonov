# The exact scale envelope for vector acceleration

Date: 2026-10-28. Author: /root/general_closure.
Status: complete proper-class corollary candidate; independent audit requested.
Dependencies: VAP2--5 and VAC's original-center phase-speed gap.
The unrestricted target remains unresolved.

## VSE1. A single all-order parameter condition

Let sigma=2s in (0,2), and define

    m(a,q1)=inf_(0<=t<=1, |u|<=1)|a+q1 t+u|,
    rho_sigma(m)=inf_(0<r<=1)[r^(1-sigma)+m r^(-sigma)]. (VSE1.1)

Fix B<infinity. The exact target's classical Holder estimate holds for

    K(t,x,v,v+w)=kappa(x1+a t+(q1/2)t^2, v+qt, w),

whenever

    |q_perp|<=B[|q1|+rho_sigma(m(a,q1))].              (VSE1.2)

Here kappa is arbitrary measurable in the displayed arguments,
increment-even, with the original stable bounds. The exponent and
constant depend only on d,sigma,lambda,Lambda,B. In particular they do
not depend separately on a,q or the inverse speed gap.

The explicit function in (VSE1.1) is

    sigma>=1:  rho_sigma(m)=1+m;

    0<sigma<1, 0<=m<=(1-sigma)/sigma:
      rho_sigma(m)
        =m^(1-sigma) / [sigma^sigma (1-sigma)^(1-sigma)];

    0<sigma<1, m>=(1-sigma)/sigma:
      rho_sigma(m)=1+m.                               (VSE1.3)

The formulas agree at the junction. At m=0 in the subcritical case,
the infimum is zero and need not be attained.

For subcritical orders this strictly strengthens VAC near a vanishing
positive gap: with q1=0 and |a|=1+m close to one, a transverse
acceleration of size C m^(1-sigma) is permitted uniformly, rather than
only size C m. When m=0, the subcritical conclusion reduces to the
all-order exact-ratio condition |q_perp|<=B|q1|. There is no statement
uniform over nonzero transverse acceleration at q1=m=0.

## VSE2. Exact control of every original-cylinder blowup

For the total kinetic rescaling from an original center (t0,v0) with
0<=t0<=1 and |v01|<=1,

    a_r=(a+q1 t0+v01)/r,
    q_r=q r^(sigma-1),
    m(a,q1)<=r|a_r|.

By the definition of the infimum, for every r in (0,1],

    rho_sigma(m) r^(sigma-1)<=1+m/r.

Consequently the hypothesis gives the exact estimate

    |q_perp,r|
      <=B[|q1,r|+1+m/r]
      <=B[1+|a_r|+|q1,r|].                            (VSE2.1)

This bound holds at every positive stable order. No assumption about
closure of the original formula under an arbitrary newly enlarged
cylinder is required; use the total rescaling from the original
equation cylinder. The class-preserving original-classical extension,
raw finite-channel realization, and actual LSP limit are exactly
VAP2/QPU2. All reflected/restarted parameters satisfy a fixed
enlargement of the same bound.

The VAP3--5 argument needs only (VSE2.1) for its normalized raw
sequence. If |a_n|+|q1,n| is bounded, the whole q_n is bounded; the
bounded-parameter positive clock and smooth triangular velocity
transform apply. Otherwise, with L_n=|a_n|+|q1,n| tending to infinity,
delta_n=q_perp,n/L_n is bounded; the large-parameter clock, corrected
transverse energy, and renormalized arrival apply. DMT pays the actual
transformed truncation drift in BOTH alternatives for every
0<sigma<2. Their exact killed-Q identification and immutable-tag
contradiction are unchanged.

Thus (VSE2.1), followed by those already audited two alternatives,
proves (VSE1.2). The restriction sigma>=1 in VAP1.2 was used only to
obtain its rescaled parameter bound. The present bound replaces it.

## VSE3. The scale envelope is exact for this compactness mechanism

Put Q_perp=|q_perp| and Q1=|q1|. Minimizing over the allowed original
centers gives exactly

    sup_(r,t0,v01)
      |q_perp,r|/[1+|a_r|+|q1,r|]
       =Q_perp/[Q1+rho_sigma(m)].                     (VSE3.1)

Indeed, at fixed r the minimum of |a+q1t0+v01| is m, attained on the
compact center set, and the ratio becomes

    Q_perp/[Q1+r^(1-sigma)+m r^(-sigma)].

Taking the supremum in r proves (VSE3.1). Interpret a zero numerator
as giving ratio zero, including 0/0; a positive numerator over a zero
denominator gives infinity. These conventions agree with the direct
supremum.

For sigma>=1 the minimized function is decreasing on (0,1], hence
its minimum is 1+m. For 0<sigma<1 and m>0 its derivative vanishes at

    r_*=sigma m/(1-sigma).

If r_*<=1, substitution gives the first subcritical line of (VSE1.3);
if r_*>=1, the minimum is at r=1. For m=0 and sigma<1 the function
decreases to zero as r decreases to zero. This proves all formulas.

Equation (VSE3.1) is an optimality statement ONLY for the bounded/full
parameter versus finite-ratio compactification used here. It is not
a necessary condition for the target Holder estimate. Outside this
parameter envelope no counterexample is asserted; in particular the
remaining transverse-dominant family contains the unrestricted
one-dimensional problem by PAF/PST.

## VSE4. Relation to the earlier vector corollaries

VAC's hypothesis |q_perp|<=B(|q1|+m) implies (VSE1.2), because
r^(-sigma)>=1 gives rho_sigma(m)>=m. The exact-ratio shear corollary
is also included.

For sigma>=1 the new condition is |q_perp|<=B(|q1|+1+m). It is
equivalent, up to an absolute factor in B, to VAP1.2:
m<=|a| gives one direction; the distance defining m gives
|a|<=1+|q1|+m and hence

    1+|a|+|q1|<=2(1+|q1|+m)

for the other direction. Thus the new conclusion genuinely enlarges
the all-order subcritical noncharacteristic regime, while its
supercritical/critical part restates the VAP class with its exact
rescaling parameter.

