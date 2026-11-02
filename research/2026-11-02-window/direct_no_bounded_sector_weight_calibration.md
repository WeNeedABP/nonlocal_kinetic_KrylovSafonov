# An admissible near-constant row admits no bounded square-sector weight

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: proved calibration, independent audit requested. This is an
obstruction to the fixed/dynamic bounded-weight energy route, NOT a
counterexample to the saved Holder problem. No solution with failed
regularity is constructed.

## NSW1. The exact original-hypothesis kernel

Fix d>=1, 0<sigma<2, and 0<epsilon<1/2. Let
nu(w)=|w|^(-d-sigma). For 0<|w|<1 define

 a(v,w)=1+epsilon sin(v_1/|w|),
 K(v,v+w)=a(v,w)nu(w),                              (NSW1.1)

and put a(v,w)=1 for |w|>=1. The row is independent of t,x. It is
Borel, increment even, and satisfies

       (1-epsilon)nu<=K<=(1+epsilon)nu.

For every smooth bounded classical test the principal value is
well-defined by paired second differences, since sigma<2. Thus the
kernel obeys the original structural hypotheses, with arbitrarily
small ellipticity contrast as epsilon decreases to zero.

Let omega be ANY Borel weight with 0<b0<=omega(v)<=b1<infinity on an
open velocity region. Form J=omega K, J_s=(J+J^transpose)/2 and
J_a=(J-J^transpose)/2, using only pairs within that region. Then at
almost every v in that region with v_1!=0,

             integral J_a(v,v')^2/J_s(v,v')dv'
                                      =infinity.  (NSW1.2)

In particular, no choice of bounded positive weight has the finite
sector premise of SWA, even locally in velocity.

## NSW2. A radial phase average stays quantitatively nonzero

Write w=rho theta, theta in S^(d-1). For sufficiently small marks,

 a(v,w)-a(v+w,w)
   =epsilon[sin(v_1/rho)-sin(v_1/rho+theta_1)].      (NSW2.1)

For fixed v_1!=0 set

 Q_r(v)=r^(-d) integral_(r<|w|<2r)
       [sin(v_1/|w|)-sin(v_1/|w|+w_1/|w|)]^2 dw.

Polar coordinates and the identity

 [sin A-sin(A+b)]^2=2 sin^2(b/2)[1+cos(2A+b)]

give

 Q_r(v) -> C_d
   =[(2^d-1)/d] integral_(S^(d-1))(1-cos theta_1)dtheta >0. (NSW2.2)

This includes d=1, where the sphere has the two directions +/-1.
For completeness, the oscillatory radial integral is

 integral_1^2 u^(d-1) exp(2i v_1/(r u))du.

One integration by parts, using the phase derivative
-2v_1/(r u^2), bounds its absolute value by C_d r/|v_1|. The bound is
uniform in theta because its additional phase theta_1 has modulus one.
Therefore the nonoscillatory positive constant in (NSW2.2) survives.

## NSW3. No bounded weight can cancel that oscillation

Choose a Lebesgue point v of omega, with v_1!=0 and positive distance
from the boundary of its velocity region. Since omega is bounded,
Lebesgue differentiation gives

 r^(-d) integral_(r<|w|<2r)|omega(v+w)-omega(v)|^2dw ->0. (NSW3.1)

Define the weighted row mismatch

 D(v,w)=omega(v)a(v,w)-omega(v+w)a(v+w,w).

It decomposes EXACTLY as

 D=omega(v)[a(v,w)-a(v+w,w)]
                  +[omega(v)-omega(v+w)]a(v+w,w).

Using |A+B|^2>=(1/2)|A|^2-|B|^2, (NSW2.2), and (NSW3.1), for all
sufficiently small r depending on this v and omega,

 integral_(r<|w|<2r)|D(v,w)|^2dw
                          >=c_d b0^2 epsilon^2 r^d. (NSW3.2)

The receiver uses a(v+w,-w)=a(v+w,w) by original increment evenness.
Consequently

 J_a(v,v+w)^2/J_s(v,v+w)
  = D(v,w)^2 nu(w)
      /{2[omega(v)a(v,w)+omega(v+w)a(v+w,w)]}
  >= D(v,w)^2 nu(w)/[4b1(1+epsilon)].               (NSW3.3)

On the annulus, nu(w)>=(2r)^(-d-sigma). Combining (NSW3.2)--(NSW3.3)
gives

 integral_(r<|w|<2r) J_a^2/J_s dw
                       >=c(d,b0,b1)epsilon^2 r^(-sigma). (NSW3.4)

This tends to infinity as r decreases to zero. The full nonnegative
sector integral must therefore be infinite. Almost every v is a
Lebesgue point and the hyperplane v_1=0 is null, proving (NSW1.2).
No uniform rate of differentiation of omega was assumed.

## NSW4. Dynamic weights and exact interpretation

The same argument applies to every bounded positive measurable
omega(t,x,v): for almost every (t,x), almost every velocity is a
Lebesgue point of its velocity section, and the preceding proof is
pointwise in t,x. Thus allowing a dynamic bounded weight cannot turn
this particular row into a finite square-sector form either.

Exact detailed balance would give J_a=0 and hence sector budget zero,
so it is also excluded for every such weight. The obstruction is at
arbitrarily small marks and cannot be removed by changing a finite
large-mark band.

This does NOT contradict the new fixed-weight or square-sector
proper-class results, because their added hypotheses fail. It also
does NOT contradict the saved target: no irregular solution is given,
and the row is position independent, within an already investigated
proper class. It establishes only that bounded-weight symmetrization,
even with a finite square-sector error and even for arbitrarily small
contrast, cannot by itself cover all original measurable even rows.
A successful unrestricted proof must pay something beyond this
energy structure or use a different mechanism.
