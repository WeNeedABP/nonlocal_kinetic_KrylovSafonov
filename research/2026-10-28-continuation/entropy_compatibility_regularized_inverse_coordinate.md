# Adding epsilon t gives a full superquadratic inverse coordinate

Date: 2026-10-28. Author: /root/entropy_compatibility.
Status: exact auxiliary coordinate theorem; boundary lifting remains open.

## ERI1. Hypotheses and the regularized inverse

Use the whole-graph hypotheses, notation, and finite source identity
of HHE and IHL on a compact positive-time strip (a,b) times a bounded
y interval. Write

    r=H_t=rho(b_velocity-c)^2>=0,
    p=H_y=rho(c-b_velocity),
    C=1_(p>0)(p,-r),       div C=q>=0.

Assume the paid inverse-gap moment integral rho|b_velocity-c|^(-q0)
is finite for some q0>0. To avoid conflicting symbols, q is the
physical source measure/density and q0 is the positive exponent.
For epsilon>0 put F_epsilon=H+epsilon t and define its clipped inverse

    T_epsilon(h,y)=a+integral_a^b 1_(F_epsilon(t,y)<h)dt.

The IHL1 distributional inverse formulas apply with vertical derivative
r+epsilon. Since this is strictly positive almost everywhere, there is
no singular h derivative. On the active image, up to null sets,

    T_h=1/(r+epsilon) composed with (T,y),
    T_y=-p/(r+epsilon) composed with (T,y).             (ERI1.1)

Both derivatives vanish on the clipped inactive parts. Consequently
T_h is bounded by 1/epsilon, while the exact vertical area formula gives

    integral |T_y|^(2+q0) dh dy
      = integral |p|^(2+q0)/(r+epsilon)^(1+q0) dt dy
      <= integral rho|b_velocity-c|^(-q0) dt dy.        (ERI1.2)

Here the integrand is zero when r=p=0. Thus the clipped inverse belongs
to the full isotropic Sobolev space W^{1,2+q0} on compact inverse
rectangles. It has a continuous, locally Holder representative by the
planar Sobolev embedding. This is stronger than unregularized IHL's
anisotropic BV statement, and it is obtained without freezing a kernel.

The continuous set {a<T_epsilon<b} is open and agrees almost everywhere
with the active inverse image. At exceptional y values the inverse may
have flat h intervals, corresponding to jumps of the chosen convex
subgradient H. Therefore global homeomorphism and inverse-Lipschitz
claims are not made. On almost every vertical line the original F is
AC, strictly increasing, and its inverse is the ordinary one.

## ERI2. A superquadratic transformed Hamiltonian and current

On the active inverse domain define

    H_tilde(h,y)=h-epsilon T_epsilon(h,y),
    theta(h,y)=1_(p(T_epsilon(h,y),y)>0),
    C_tilde=theta(-epsilon T_y,-1+epsilon T_h).

Then H_tilde belongs locally to W^{1,2+q0},
0<=partial_h H_tilde<=1, and

    C_tilde=1_(partial_y H_tilde>0)
                  (partial_y H_tilde,-partial_h H_tilde). (ERI2.1)

In particular C_tilde belongs locally to L^{2+q0}. Its second component
is bounded. The exact ordinary vector-measure pushforward identity is

    G_#(DG C_tilde dh dy)=C dt dy,
    G(h,y)=(T_epsilon(h,y),y).                         (ERI2.2)

Indeed DG C_tilde=theta(-T_y,-1+epsilon T_h), which equals
C(T,y)/(r(T,y)+epsilon); the vertical area formula proves (ERI2.2).
This computation is integrable, including the first component, because
T_y is in L^{2+q0}. No product of two physical L1 Hessians appears.

Likewise define the ordinary positive density

    q_tilde=q(T,y)/(r(T,y)+epsilon).                  (ERI2.3)

Then G_#(q_tilde dh dy)=q dt dy. For every smooth physical test phi,

    -integral C_tilde dot grad(phi composed with G) dh dy
            =integral phi(G) q_tilde dh dy.           (ERI2.4)

The gradient on the left is legitimate: G is W^{1,2+q0}, the smooth
outer function has bounded derivative on the relevant compact set,
and the product is integrable by Holder since 2+q0>2.

If IHL's full unregularized inverse source has an L^{1+delta} bound,
then the regularized source does too, since

    integral |q_tilde|^(1+delta) dh dy
       =integral q^(1+delta)/(r+epsilon)^delta dt dy
       <=integral q^(1+delta)/r^delta dt dy.           (ERI2.5)

The source vanishes on r=0 by the IHL hypotheses. Thus the bounded-jump
sigma<=1 refinements from ihl_full_source_integrability.md carry over.

## ERI3. Exact remaining boundary-lift problem

The unresolved step is to extend (ERI2.4) from tests phi composed with G
to all smooth compactly supported tests in (h,y). If that were legal,
C_tilde would have finite divergence q_tilde. Its W^{1,p} Hamiltonian
and Lp current with p=2+q0>2 would then allow the usual Hamiltonian
product tests by ordinary Sobolev approximation: gradients of the
approximants converge in Lp and their product with C_tilde converges
in L^{p/2}, hence in L1 locally. This pays a commutator that was not
integrable in the physical W^{1,1} coordinates.

The preceding implication is conditional on the finite-boundary lift.
Full inverse Sobolev regularity and the vector pushforward formula do
not by themselves prove that lift. In particular, a naive bi-Lipschitz
truncation needs a lower bound for T_h. ERI gives an upper bound only.
Cutting {T_h<eta} corresponds to cutting large physical r+epsilon;
no quantitative density-tail estimate has been obtained to compensate
the inverse derivative factor 1/eta. This is an explicit remaining
obstruction to that attempted approximation, not a counterexample to
all possible lifting arguments. No complete graph exclusion or target
resolution is asserted.
