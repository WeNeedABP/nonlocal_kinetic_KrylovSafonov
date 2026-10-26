# A curved embedding: bounded global velocity budgets still miss selection

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: auxiliary instantaneous obstruction; independent review requested.
This is a simpler strengthening of TQG, using a fixed smooth velocity-center
curve instead of spatial tiling. It does not construct an actual-law failure.

## CQG1. The centered field

Use FQM's fixed internal profiles f,B,g and its unscaled posterior
pi_N(a,u), with central weight f(Na), side weights
(1-f(Na) minus_or_plus B(a))/2, branch offsets -1,0,1 and width 1/N.
The internal conditional mean is exactly zero. Put

    V(a)=2+cos a,       r=N^(-kappa),
    1/(1+sigma)<kappa<1,

and define, on the circle a in [0,2pi),

    rho_a^N(v)=(1/(2r))pi_N(a,(v-V(a))/r)
                         +(1/(2r))pi_N(a,(v+V(a))/r). (CQG1.1)

Only a nonconstant smooth duty cycle f with a low plateau is needed;
write D=bar f-f_min>0. The stronger FQM choice D>1/(1+sigma) is allowed
but unnecessary here. All rows have mass one and mean zero. Their
velocities have a common compact support and uniformly bounded moments.

Choose a fixed interval I strictly inside (0,pi), so V'<-c<0 on a
neighborhood of I. No affine hypothesis on B or V is needed in this note.

## CQG2. The three spatial scales in the Hilbert integral

Consider the central component of the positive cluster at

    v=V(a)+r[B(a)+z/N],        a in I, z in supp g.

The full potential U=L_rho/pi+H_aF_rho satisfies

    U(a,v)=[(1-kappa)/(2pi)] [f(Na)-bar f]log N+O(1), (CQG2.1)

uniformly in these a,z. The calculation must retain three different
spatial scales; simply adding the velocity-rescaling constant would be
incorrect when the common velocity center V has nonzero spatial slope.

The logarithmic potential from the same positive cluster is

    (1/2)[kappa+f(Na)]log N+O(1).

The negative mirror cluster stays a fixed distance away and contributes
only O(1). For the spatial Hilbert transform, the negative cluster's CDF
is identically one at this observer velocity, hence has zero transform.
It remains to examine the positive cluster, with its factor one half.

Write c=a+y and let epsilon=r/N be the velocity bump width. Since V' is
bounded above by a negative constant near I, the self-component CDF changes
from zero to one across a spatial interval of size comparable to epsilon.
Its principal-value contribution from |y|<=C epsilon is O(1), by rescaling.
Between C epsilon and 1/N, the weight f(N(a+y)) can be replaced by f(Na)
at O(1) cost, since its difference is at most C N|y|. This interval gives

    -kappa f(Na)log N/pi+O(1).

Between 1/N and c_0 r, the oscillating weight may instead be replaced by
its period mean bar f at O(1) cost. Integration by parts with a bounded
primitive of f-bar f gives this uniform error. The resulting contribution is

    -(1-kappa)bar f log N/pi+O(1).

The other two nearby branches have constant CDFs on this latter local
region; their symmetric Hilbert integrals are bounded by the same
periodic-primitive argument. The annuli with |y| comparable to r cost only
O(1), since their kernel integral is bounded. At C_0 r<=|y|<=d, all three
positive-cluster CDFs equal one on the positive y side and zero on the
negative side. Their weights sum to one exactly, giving

    -kappa log N/pi+O(1).

The remaining region |y|>=d has a bounded integrable kernel. Thus the
positive-cluster Hilbert term, before its factor one half, is

    -[kappa f(Na)+(1-kappa)bar f+kappa]log N/pi+O(1).

Combining it with the local logarithm proves CQG2.1. All transition
comparisons use V'<-c and bounded fixed derivatives; the small r B terms
preserve these properties. Constant multiples in the scale endpoints
change only the O(1) remainder.

On the low plateau of f the coefficient in CQG2.1 is strictly negative.
Periodic averaging gives a fixed positive measure of such a in I, and
the selected central component has posterior mass f_min/2. Therefore

    integral_a integral_v rho_a^N(v)U_-(a,v)dv da
                                         >=c log N-C -->infinity. (CQG2.2)

## CQG3. Uniform global logarithmic and subcritical inverse budgets

The branch-center maps are

    a -> plus_or_minus V(a)+r[B(a)+c_j].

For sufficiently small r they are uniformly Morse: away from fixed
neighborhoods of 0 and pi their first derivatives are bounded away from
zero, and in those neighborhoods their second derivatives are bounded
away from zero. Consequently every such center pushforward of uniform
a has the uniform small-ball bound C sqrt(delta). This follows from
the elementary linear estimate away from critical points and the
quadratic estimate at a nondegenerate critical point.

All posterior weights are at most one, so discarding them only increases
this bound by the fixed number of branches. Convolving with the narrow
probability bump preserves the same bound. Thus the global probability
marginal rho_bar^N obeys

    sup_v rho_bar^N((v-delta,v+delta))<=C sqrt(delta), 0<delta<=1.

It follows by layer-cake that, uniformly in N,

    integral rho_bar^N(dv)rho_bar^N(dw)log_+(1/|v-w|)<=C,
    integral rho_bar^N(dv)rho_bar^N(dw)|v-w|^(-p)<=C_p,
                                                     0<p<1/2. (CQG3.1)

The second assertion includes the bounded large-distance contribution.
These are genuine smooth-marginal estimates, not statements about atomic
approximations or a changing normalization.

## CQG4. Uniform favorable shape energy

The velocity transform factors exactly as

    R_N(a,xi)=cos(xi V(a))P_N(a,r xi),

where P_N is FQM's internal transform. Both factors have modulus at most
one. The fractional product estimate gives

    ||D_a^(1/2)R_N||_2^2
       <=2||D_a^(1/2)cos(xi V)||_2^2
                              +2||D_a^(1/2)P_N(a,r xi)||_2^2.

The first term is bounded by C|xi|^4 for |xi|<=1 and C|xi| for |xi|>=1,
using L2–H1 interpolation and the bounded first derivative of V. Its
integral against |xi|^(-2-sigma) is finite. The second term contributes
at most C r^(1+sigma)N by FQM3 and velocity rescaling. Since the quadrant
bracket is at most two,

    D_sigma(rho^N)<=C+C N^(1-kappa(1+sigma))<=C.   (CQG4.1)

## CQG5. Consequence

Equations CQG2.2, CQG3.1 and CQG4.1 refute the moment-plus-shape-plus-global
pair-log interpolation proposed in GPL4. They also show that adding any
fixed global inverse-velocity pair moment of order below one half does
not repair that snapshot inequality. The obstruction is spatial selection
among narrow local clusters; global velocity spreading can coexist with it.

No actual time persistence or repeated regeneration has been established.
The positive global time budget GPL1–3 is unaffected. A successful route
must use more than these instantaneous global velocity quantities and
the fixed quadrant shape energy.
