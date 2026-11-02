# Arbitrary scalar amplitude contrast at the Cauchy order

Date: 2026-11-02. Author: `/root/carrier_packing`.
Status: complete candidate; independent audit requested. This extends
the crossing mechanism to scalar rows at order one, not to arbitrary
mark-dependent contrast.

## SCE1. Statement

Fix 0<lambda<=Lambda<infinity. At sigma=1, every actual predictable
scalar row a_t j_1 with lambda<=a_t<=Lambda admits the buffered
negative crossing power, conditional inverse-speed potential,
exponential all-speed crossing count and BV-rank conclusions of
NPT/CIE. Scalar dependence on the entire history is allowed. The
same holds if the scalar identity is imposed only on small marks,
with arbitrary stable-bounded even rows on the remaining marks.
No smallness of Lambda/lambda is required.

There is also a neighborhood of sigma=1, whose width may depend on
lambda and Lambda, in which the same scalar-row conclusion holds.
Only the existence of that neighborhood is asserted; no uniform
width at arbitrary contrast is claimed.

## SCE2. A positive zero-power margin for the entire amplitude interval

Use the shifted Gaussian profiles from AAP/NPT:
E_q(u)=P|.|^q(u+1), O_q(u)=P(sgn(.)|.|^q)(u+1), and
g(u)=P log|.|(u+1). Let k=1+sigma and

    T_qF=(u/k)(qF-uF'),
    H(u)=u[1-u g'(u)].

Gaussian Taylor expansion gives H(u)->1 at both infinities, so its
nonpositive set is compact. At sigma=1 the normalized even source is

    A_1(u)=lim_(q->0) L_1 E_q(u)/q
          =integral_0^infinity exp(-xi^2/2)cos(xi(u+1))dxi,

which is a strictly positive Gaussian. On a compact interval
containing {H<=0}, choose b>0 so small that

    lambda A_1+(b/2)H>0.

This is possible because A_1 has a positive minimum there and H is
bounded. Outside that interval H is positive; in the far tails it
is bounded below by a positive constant. Consequently there is
c>0 such that, SIMULTANEOUSLY for every a in [lambda,Lambda],

    a A_1(u)+(b/2)H(u)>=c, all u.                 (SCE1)

Unlike the general-contrast Pucci logarithm, this argument uses the
positive scalar source itself. The upper amplitude does not turn
that source into an adverse term.

## SCE3. Openness in the power and in the order

The normalized even generators L_sigma E_q/q converge on compact
u sets as q tends to zero from either side, with the cosine formulas
and the negative-power integrable logarithmic majorants in NPT2.
They are also continuous in sigma near one. The tail estimates are
uniform for sigma near one and q near zero:

    |L_sigma E_q(u)/q|<=C(1+|u|)^(q-sigma),
    T_q E_q(u)/q=(1/k)|u|^q+O(|u|^(q-1)).

The constant C may depend on the fixed amplitude interval. Choose
a large tail cutoff so the first term, even multiplied by Lambda,
is dominated by half the favorable b transport tail. On the
remaining compact interval SCE1 persists by uniform continuity,
first shrinking the order neighborhood and then the power interval.
Thus for some eta>0, simultaneously for a in [lambda,Lambda],

    [a L_sigma E_q+b T_q E_q]/q
                   >=c'(1+|u|)^q, 0<|q|<=eta.     (SCE2)

The odd normalized angular cost has the same bound as in NPT3.
For fixed negative q choose F_q=(M_*/q)E_q+O_q with M_* large.
It is nonpositive and has the required positive angular generator
for every scalar amplitude in the full interval. Choose q also
with q>-min(1,sigma), sigma-q<2, and -q/(1+sigma)<beta.

NPT's kinetic lift, whole D convolution, centered velocity smoothing,
and buffered negative-moment argument now apply with no change.
The finite large-mark error is paid by the mark-independent bound
C_q |D|^(q/(1+sigma)). The positive powers in the same neighborhood
supply CIE's all-speed weight and its conditional factorial induction.
Fixed isotropic projections preserve scalar amplitudes, and finite
projected cutoff errors are paid in the same way.

This result retains scalar mark structure. It does not prove the
arbitrary mark-dependent kernel estimate in the launch problem,
and it does not extend the scalar conclusion to every sigma<2
at arbitrary contrast; HPH provides a reason to retain that distinction.
