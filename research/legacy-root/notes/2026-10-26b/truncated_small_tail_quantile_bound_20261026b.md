# A sharper original-kernel small-tail budget for physical-bin transport

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: exact auxiliary bound, self-checked. This refines the small-tail
option in physical-bin whole-remainder transport; it proves no global
kinetic contraction. The independent-tail option remains available.

Let 0<sigma<2 and 0<a<=A. At the two current states let the original
even residual densities satisfy a|w|^(-1-sigma)<=k_i(w)<=
A|w|^(-1-sigma). Partition each residual into |w|<epsilon, a finite
physical annulus, and the large tail. No symmetry in the two base
states or regularity of their coefficients is assumed.

For the positive small tail define

    F_i(x)=integral_x^epsilon k_i(w)dw,  0<x<epsilon,

and its decreasing inverse x_i(q), q>0. Density comparison implies

    (epsilon^(-sigma)+sigma q/a)^(-1/sigma)
      <= x_i(q)
      <= (epsilon^(-sigma)+sigma q/A)^(-1/sigma).       (TSQ1)

Couple equal ranks with the same sign, using the two simultaneous marks
(x_0(q),x_1(q)) and their negatives, each with dq intensity. Each small
tail marginal is exactly the original one. For a slice g with global
second derivative bound H2, the coupled action is

    integral_0^infinity Delta_(x_0(q)-x_1(q)) g(W)dq
      <= H2 integral_0^infinity |x_0(q)-x_1(q)|^2 dq.  (TSQ2)

The joint jump law here is centrally symmetric, so its coordinate
compensators cancel. This small-tail control can be combined with an
arbitrary, possibly noncentral, exact finite-annulus coupling, whose
even coordinate marginals independently cancel their compensators.

Put D=A^(1/sigma)-a^(1/sigma). For fixed q the map

    f(u)=u/(sigma q+epsilon^(-sigma)u^sigma)^(1/sigma)

has derivative

    f'(u)=sigma q
       (sigma q+epsilon^(-sigma)u^sigma)^(-1-1/sigma)
       <= (sigma q)^(-1/sigma).

Applying this between a^(1/sigma) and A^(1/sigma) in TSQ1 gives

    |x_0(q)-x_1(q)|
       <= min{epsilon, D(sigma q)^(-1/sigma)}.        (TSQ3)

For D>0 split the squared envelope at
q_*=D^sigma/(sigma epsilon^sigma). Direct integration yields

    integral_0^infinity min{epsilon^2,
                     D^2(sigma q)^(-2/sigma)}dq
      = 2 D^sigma epsilon^(2-sigma)/[sigma(2-sigma)]. (TSQ4)

For D=0 the actual small-tail kernels coincide and the action is zero;
TSQ4 holds by its zero limit. Hence a valid uniform small-tail upper
budget is

    H2 epsilon^(2-sigma)
       min{2A/(2-sigma), 2D^sigma/[sigma(2-sigma)]}.  (TSQ5)

The first term is the older independent-even-tail bound, retained
because the second constant need not improve it for every sigma and
contrast. A still sharper exact comparison constant is

    C_sigma(a,A)=integral_0^infinity
       [(1+sigma t/A)^(-1/sigma)
        -(1+sigma t/a)^(-1/sigma)]^2 dt,

obtained directly from TSQ1 by q=epsilon^(-sigma)t. Thus H2 times
epsilon^(2-sigma) C_sigma(a,A) is another valid upper budget. Its
finiteness follows from TSQ3; no numerical evaluation of this constant
is needed for TSQ5.

For a finite original-kernel cutoff eta<epsilon, inverse tails are
extended by zero beyond their finite masses. Their same-rank coupling
still has exact truncated marginals. For each fixed q these inverses
eventually equal the full inverses as eta decreases. Moreover each
coordinate inverse is bounded by
min{epsilon,(A/(sigma q))^(1/sigma)}, which is square integrable in q.
The quadratic difference bound and dominated convergence therefore
justify convergence of the compensated paired action. A shared
additive baseline below eta can be retained as in SCI; no unconstructed
rough-kernel Markov process is introduced by this calculation.

The estimate controls only the omitted small-tail action for an
already specified receiving slice. It does not control the physical
annulus, the large tail, the transport derivative, angular continuity,
or a positive homogeneous exponent.
