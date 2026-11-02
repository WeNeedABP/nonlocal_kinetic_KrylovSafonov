# A smooth memoryless transport perturbation already permits a spatial atom

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: elementary exact example for ALTERED transport. The original
research problem has transport v; this note does not give an example
in that class.

## SFA1. One fixed smooth coefficient

Fix r>0. Choose an even smooth cutoff chi with 0<=chi<=1, chi=1 on
[-r/2,r/2], and chi=0 outside [-r,r]. Set

    g(v)=(1-chi(v))v,    b(v)=g(v)-v=-chi(v)v.

Then b is smooth, deterministic, memoryless, and |b|<=r. It is
independent of the spatial variable, so its spatial Lipschitz constant
is zero. The altered transport g vanishes identically on a velocity
interval while the velocity dynamics below retain full stable noise.

Let L be a scalar symmetric stable process of any fixed order
0<sigma<2 and positive amplitude. From initial velocity zero put

    C_t=L_t,    X_t=x_0+integral_0^t g(C_s)ds.

For every fixed T>0,

    P(X_T=x_0)>0.                                           (SFA1)

The same single g works for every T. No control optimization, moving
terminal feedback, or history variable is used.

## SFA2. Elementary positive probability of the flat-band event

Split L at a small mark radius epsilon into independent processes:
its compound Poisson jumps of size greater than epsilon, and its
centered small-jump martingale M^epsilon. Symmetry leaves no truncation
drift. The first process has no jumps before T with probability

    exp[-T nu(|w|>epsilon)]>0.

The second has

    E|M^epsilon_T|^2
       =T integral_(|w|<=epsilon) w^2 nu(dw)
       =C T epsilon^{2-sigma}.

By the L2 maximal inequality, choose epsilon so small that

    P(sup_(s<=T)|M^epsilon_s|>r/2)<=1/2.

The two events are independent. Their intersection consequently has
probability at least

    p_T=(1/2)exp[-T nu(|w|>epsilon)]>0.

On that event |C_s|<=r/2 throughout, hence g(C_s)=0 and X_s=x_0.
This proves SFA1. In fact the spatial space-time occupation measure
also charges the deterministic line x=x_0 with mass at least T p_T.
The velocity law still has its full stable lower and upper bounds.

## SFA3. A direct Fourier and smooth-solution consequence

Let mu_T be the law of A_T=integral_0^T g(L_s)ds. It has an atom at
zero of mass at least p_T. Because g is odd and L symmetric, mu_T is
symmetric. Write phi_T(xi)=integral cos(xi a)mu_T(da). Dominated
convergence gives the elementary Cesaro identity

    (1/(2R)) integral_(-R)^R phi_T(xi)dxi
       =integral sin(Ra)/(Ra) mu_T(da)
       ->mu_T({0})>=p_T,

where the integrand at a=0 is one. Therefore arbitrarily large
frequencies satisfy phi_T(xi)>=p_T/2.

For each such frequency define the bounded classical solution of the
ALTERED equation

    partial_t u+g(v)partial_x u=L_stable,v u

by

    u_xi(t,x,v)=E cos[xi(x-integral_0^t g(v+L_s)ds)].

At v=0 and t=T its values at x=0 and x=pi/xi differ by
2phi_T(xi)>=p_T. Thus this fixed smooth altered transport does not
have a uniform positive spatial Holder gain for bounded smooth initial
data after a fixed positive time.

Here classical regularity for each fixed xi does not require a moment
of L. Spatial derivatives are immediate; velocity derivatives are
obtained under the expectation because all positive-order derivatives
of g are bounded. For a direct time-derivative justification, truncate
g smoothly outside large velocity intervals, with uniform bounds on
its positive-order derivatives. The bounded-potential Fourier-mode
equation is classical for each truncation. On compact (t,v) sets the
solutions and their first two velocity derivatives converge uniformly,
using the stable maximal bound and the pathwise boundedness of cadlag
paths on compact times. The symmetric stable generator converges as
well: use the uniform second-derivative bound for small marks and
boundedness for large marks. The Fourier-mode equations then give
local uniform convergence of the time derivatives. This proves the
claimed classical interface and the displayed equation.

## SFA4. Exact implication

The failure comes from removing the kinetic dependence of spatial
transport on velocity on an open band. Arbitrarily small L-infinity
transport error does not preserve this dependence. Spatial regularity
of the error alone cannot prevent the example, since b is independent
of x. Even requiring a nondecreasing transport does not exclude a flat
band: choose chi nonincreasing in |v| on its transition annulus, giving
g'(v)>=0 everywhere and g'=0 on the inner band.

This does not refute a fixed-Lipschitz controlled occupation-overlap
theorem, nor establish its existence. It shows that any proposed
transfer of kinetic regularity through a transport relaxation must
also retain quantitative velocity nondegeneracy. The original equation
has g(v)=v exactly; its target remains unchanged.
