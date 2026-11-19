# Angular replacement at an original inf-contact: the exact radial cancellation charge

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: proved analytic comparison and scoped calibration; independent
audit requested. This is not an actual-law construction or a resolution
of the native communication gate.

## 0. Provenance and what is new here

The complete ACI30 source
`research/2026-11-18-afternoon-continuation/notes/forecast_angular_contact_envelope_source_interface.md`,
blob `24e659d24516e5728b6b85f8c781940508091718`, was retrieved and read.
ACI already proves angular replacement with the exact radial sign
cancellation defect. Its later sections concern a convex envelope and
the barycentrically transported source; that source is not supported
only on the original contact set.

The complete current-window lower-row source note
`mollification_lower_tail_and_constant_row_sources.md`, blob
`7c7daba997c1f990183ee446e49e7ab7639f378b`, and its original-contact
bound L10 are also used. The static full-phase geometry is B1--B7 of
`mollification_static_metric_one_sided_retention.md`, v2 blob
`a58053936244ec28ab656f8e226518220c6d3d8b`.

The new comparison below combines ACI's radial cancellation with the
full nonnegative receiving gap of an inf-contact. Choosing the angular
row from the ORIGINAL receiving curvature, rather than the output
curvature, automatically pays the radial changes created solely by the
contact map. The remaining cancellation is a property of the original
receiving function. Its all-order low-height bound follows from L10.
Section 5 shows why the remaining cancellation cannot in general be
absorbed for free by the receiving gap or a concave-chain remainder.

## 1. Conventions and the exact output-only comparison

Let

    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2,
    L_q F=(1/2) int delta_(J_cw)^2 F q(w)nu(dw).

The sphere below is the FULL sphere, with its usual surface measure.
Thus the paired generator factor one half is NOT built into the radial
quantities in this note. At a fixed sender let D(w) be an integrable
even paired increment and put

    P(theta)=int_0^infinity D(r theta)_+ r^(-1-sigma)dr,
    N(theta)=int_0^infinity D(r theta)_- r^(-1-sigma)dr,
    A(theta)=P(theta)-N(theta).

For ell<u, minimizing over all even full rows gives

    P^-_full D=(1/2)int_S [ell P-u N]dtheta.

Minimizing over even ANGULAR rows gives

    P^-_ang D=(1/2)int_S min(ell A,u A)dtheta.

Consequently the exact excess is

    P^-_ang D-P^-_full D
      =(u-ell)/2 int_S min(P,N)dtheta
      =(u-ell)/4 int_S [P+N-|P-N|]dtheta.       (A1)

The factor is checked directly for A>=0 and A<0. ACI uses radial
P,N with the factor one half already included, so its coefficient
looks different but is identical after converting conventions.

If the original row satisfies lambda<=k<=Lambda and the angular
interval is widened symmetrically to

    ell=lambda-delta,     u=Lambda+delta,
    0<delta<lambda,

the worst direct difference between the angular minimum and the
original row applied to the SAME D is

    (1/2)int_S [(Lambda-lambda)min(P,N)-delta|A|]dtheta.
                                                            (A2)

It is attained by choosing k=lambda on D>0 and k=Lambda on D<0.
In particular an absolute-curvature reserve with a small fixed
coefficient does not automatically absorb arbitrary ellipticity
contrast at directions where P and N nearly cancel.

## 2. Choose the angular row from the original contact curvature

Let g>=0 be the complete original receiving function, classical near
its valid sending contacts, with sub-sigma receiving growth. Consider
the compatible full-phase inf-envelope

    U(t,Y,V)=inf_(A,v)[g(t,A-cv,v)+xi^T H xi],
    xi=(Y-A,V-v),      c=T-t,      H>0 fixed.       (A3)

The same argument applies to a pure-forecast envelope when its low
contacts are known to be source-valid. At a true contact (x*,v*) with
penalty P_pre, write

    d(w)=g(t,x*,v*+w)+g(t,x*,v*-w)-2g(t,x*,v*),
    a(w)=U(z+J_cw)+U(z-J_cw)-2U(z),
    G_w=g(t,x*,v*+w)+P_pre-U(z+J_cw)>=0,
    G(w)=G_w+G_-w=d(w)-a(w)>=0.                  (A4)

Every original receiver is included. Define P_d,N_d,A_d as in Section
1, using d instead of D, and define the ORIGINAL radial cancellation

    C_d=int_S min(P_d(theta),N_d(theta))dtheta.

Choose the even angular coefficient

    q_ang(theta)=ell if A_d(theta)>=0,
                 u   if A_d(theta)<0.             (A5)

Absolute radial integrability makes these quantities measurable.
If a contact is not unique, a specified measurable selection is part
of this definition; no averaging of different contacts is implicit.

For each direction, elementary endpoint algebra gives

    q_ang A_d-int_0^infinity k(r theta)d(r theta)r^(-1-sigma)dr
      <=-delta(P_d+N_d)
                 +(Lambda-lambda+2delta)min(P_d,N_d).          (A6)

For example, when A_d>=0 the right side is
`-delta P_d+(Lambda-lambda+delta)N_d`, the exact difference from
the lower admissible original directional generator. Subtracting
`q_ang int G` and using q_ang>=ell yields the full comparison

    L_(q_ang,Jc) U-L_k g(contact)
      <=-(delta/2)int |d|nu -(ell/2)int Gnu
                       +(Lambda-lambda+2delta) C_d/2.         (A7)

Thus output radial sign changes caused by nonnegative receiving gaps
are paid directly; they do not have to be estimated by output-only
cancellation in A1. This is the reason to use A5.

With delta=lambda/2, ell=lambda/2, u=Lambda+lambda/2, A7 becomes

    L_(q_ang,Jc)U-L_k g
       +(lambda/4)int(|d|+G)nu <= (Lambda/2)C_d.    (A8)

Since |a|<=|d|+G, it also implies

    L_(q_ang,Jc)U-L_k g
       +(lambda/8)int(|a|+|d|+G)nu
                                      <=(Lambda/2)C_d.       (A9)

The original full receiving gap is retained with a positive coefficient.
If `(T+L_k)g<=S` and the usual envelope material identity holds, the
same formulas hold with `partial_t U+L_(q_ang,Jc)U` on the left and
`S+(Lambda/2)C_d` on the right.

One may also use `F=min(U+S(T-t),M)`. At a strict nonflat sender replace
G_w in A4 by `g(t,x*,v*+w)+P_pre+S(T-t)-F(z+J_cw)`; it is still
nonnegative and gives `delta^2 F=d-G`. On the plateau choose q_ang=u:
all outgoing increments are nonpositive and the source is favorable.
This records the full cap remainder rather than deleting tail receivers.

## 3. The cancellation source has an all-order contact-height bound

Set K=||J_c^T H J_c||. Replacing the contact velocity by v*+w at the
SAME original x* changes its forecast location by cw. The two contact
competitor inequalities at w and -w therefore give

    d(w)>=-2K|w|^2.

Since g>=0, also d(w)>=-2g(t,x*,v*). Hence

    d(w)_-<=2 min(K|w|^2,g(t,x*,v*))
                         <=2 min(K|w|^2,U(t,z)).    (A10)

This is a bound on the ORIGINAL curvature d. It is not a lower Hessian
bound for the semiconcave output U. Integrating the complete stable
kernel, with r0=sqrt(g(contact)/K), gives

    C_d<=int d_-nu
      <=2|S^(d-1)|[1/(2-sigma)+1/sigma]
                 K^(sigma/2)g(contact)^(1-sigma/2)
      <=C_(d,sigma) K^(sigma/2)U^(1-sigma/2).       (A11)

The zero-height case follows directly from nonnegativity: g(contact)=0
implies d>=0 on every ray and C_d=0. No limiting singular division is
used. Formula A11 holds for EVERY 0<sigma<2.

This bound is already available for the full constant lower row by
LRS/L10--L15. The refinement here is to retain the smaller actual C_d
instead of replacing it immediately by its upper bound. When d has
one sign on almost every ray, the source in A8 is exactly zero even
if the individual positive or negative radial masses are large.

## 4. A related output-only bound below order one

For completeness, suppose a globally nonnegative F on a jump fiber
is K-semiconcave in the convention

    F(z+h)<=F(z)+p.h+K|h|^2

for every supergradient p. Optimizing the right side at h=-p/(2K)
gives |p|^2<=4KF(z). By local Lipschitz calculus, applied first to
sqrt(F+epsilon) and then epsilon down to zero, sqrt(F) is globally
sqrt(K)-Lipschitz on that fiber. Therefore

    (delta_h^2 F(z))_- <=min(2F(z),4sqrt(KF(z))|h|).            (A12)

For 0<sigma<1 its full radial integral is bounded by

    int (delta_h^2 F(z))_- |h|^(-d-sigma)dh
                        <=C_(d,sigma)K^(sigma/2)F(z)^(1-sigma/2).
                                                            (A13)

At sigma>=1 the linear core bound in A12 is not integrable. A13 is
not asserted there. The ORIGINAL-contact bound A10 supplies a genuine
quadratic core and is the all-order replacement. These two statements
must not be confused.

## 5. A smooth calibration against free reserve payment

This is a method diagnostic, not a native sharp-pair counterexample.
It shows that the original radial cancellation in A8 is not generally
bounded by the receiving gap, or by a concave-chain remainder with a
fixed coefficient, without an additional source/geometry hypothesis.

Work in one velocity dimension. Choose nonnegative nonzero even smooth
bumps b1,b2 supported respectively in `1<|v|<2` and `3<|v|<4`. Set

    c_b=(int_0^infinity b1(r)r^(-1-sigma)dr)
          /(int_0^infinity b2(r)r^(-1-sigma)dr),
    f=b1-c_b b2,
    g_epsilon(v)=s+epsilon f(v),

with s>0 and epsilon||f||_infinity<s/2. The function is bounded,
smooth, positive, and constant near zero. At v=0,

    d(r)=2epsilon f(r),       A_d=0,
    P_d=N_d>0,              C_d is a positive constant times epsilon.
                                                            (A14)

Take the original even row k=lambda on the support of b1 and k=Lambda
on the support of b2, with any admissible values elsewhere. It is
constant in the sending variables. The stationary function g_epsilon
is an actual bounded classical function for this row with the exact
bounded full source `h(v)=L_k g_epsilon(v)` (or its sign under the
alternative PDE convention). At the displayed sender,

    L_k g_epsilon=(lambda-Lambda)P_d

in the one-dimensional full-sphere convention. Every angular row has
zero generator on d because A_d=0. Thus the strict excess is linear
in epsilon and is not removed by widening the angular interval.

Let `U_Q(v)=inf_a[g_epsilon(a)+Q|v-a|^2]`. For large Q, zero is an
exact contact with U_Q(0)=s. Also U_Q=g_epsilon=s in a fixed smaller
neighborhood of zero, whereas globally

    0<=g_epsilon-U_Q<=||g_epsilon'||_infinity^2/(4Q)
                                  <=C epsilon^2/Q.           (A15)

The first bound follows by minimizing the global Lipschitz lower
support. The exact equality near zero follows because a competitor
outside the constant neighborhood pays a fixed positive quadratic
distance, larger than the bounded amplitude drop. Consequently the
FULL stable receiving-gap integral at zero is O(epsilon^2/Q); its
small core is identically zero. It tends to zero while C_d stays
positive for fixed epsilon.

For any fixed twice continuously differentiable concave transform
phi near s, its complete paired concavity remainder at this sender
is O(epsilon^2), while the transformed radial cancellation equals
`phi'(s)C_d+O(epsilon^2)` when phi'(s)>0. Taylor's formula is uniform
on the two fixed annuli and all other increments vanish. Thus this
remainder likewise cannot pay a fixed positive multiple of the
linear radial cancellation as epsilon tends to zero.

This example has no opposite native extrema and no unit sharp-pair
normalization. It only prevents asserting an automatic pointwise
payment from the already advertised generic reserves.

## 6. Actual-law and native obligations remain explicit

The angular coefficient A5 is a new row, not the original radial row.
The analytic comparison A7--A11 is unconditional at valid contacts.
To integrate it along an actual angular law one must supply the
appropriate angular martingale-law/source-passage construction, with
the selected contacts and all classical limits retained. The finite
proposal same-row proof for the upper-baseline rounded selector does
not apply automatically to A5, whose change acts at every small mark.

If that law/source interface is supplied, A11 yields the familiar
sublinear height estimate with source S and scale K^(sigma/2), rather
than a precision-independent source-free estimate. At fixed metric,
the generic Bihari scale is

    C[ST+K_* T^(2/sigma)]

for zero birth, with constants depending on the displayed stable
parameters. Keeping C_d instead of its generic upper bound could be
better for native two-colour fields, but requires a new quantitative
bound on their ORIGINAL radial cancellation. Neither A10 nor the
receiving-gap reserve proves that improvement.

The exact unrestricted target remains open.
