# A nonnormal focal matrix can encode general lower-dimensional coefficients

Date: 2026-10-28. Author: `/root/coupling`.
Status: exact algebraic warning and a conditional smooth-coefficient
reduction. No convergence assertion for arbitrary Borel base dependence.

## NFE1. Exact nilpotent coordinate calculation

In dimension two let

    S_N=[[0,N],[0,0]],       N->infinity.

Its focal coordinates are

    z1=x1+N v2-t v1,        z2=x2-t v2.

Define the two functions recoverable from (t,z) by

    B_N=z1/N=v2+x1/N-t v1/N,
    A_N=z2+(t/N)z1=x2+(t/N)x1-(t^2/N)v1.             (NFE1.1)

They converge locally uniformly to v2 and x2, respectively. Thus

    kappa_N(t,z,w)=k_target(t,A_N(t,z),B_N(t,z),w)

encodes arbitrary smooth dependence on (t,x2,v2) in the limit, while
each approximating coefficient depends only on t and its focal vector.
Evenness and any uniform stable bounds of k_target are unchanged by
this base substitution. This is why extending NFH uniformly to all
nonnormal matrices is a substantive new problem.

For a merely Borel k_target, locally uniform convergence of its input
arguments does NOT justify convergence of the composed coefficients.
No such assertion is made here. The exact nonlinear-phase freezing
countertest NSP4 illustrates the danger.

## NFE2. Exact stable lift of a one-dimensional kernel

Here is a precise conditional reduction using smooth base dependence.
Write a one-dimensional increment kernel as

    K1(t,x,v,w)=a(t,x,v,w)|w|^(-1-sigma),
    lambda<=a<=Lambda,       a(t,x,v,w)=a(t,x,v,-w).

Assume a is uniformly Lipschitz in (x,v) on the compact base region
under consideration, with a bound uniform over w!=0. No smoothness in
w is needed. Put

    c_sigma=integral_R (1+u^2)^(-(2+sigma)/2)du,
    kappa_N(t,z,w1,w2)
       =c_sigma^(-1) a(t,A_N(t,z),B_N(t,z),w2)
                           |(w1,w2)|^(-2-sigma).        (NFE2.1)

Values on the null set w2=0 may be defined by any stable baseline.
The lifted density is increment-even and satisfies two-dimensional
stable bounds lambda/c_sigma,Lambda/c_sigma, uniformly in N.
Moreover

    integral_R |(w1,w2)|^(-2-sigma)dw1
                  =c_sigma |w2|^(-1-sigma).             (NFE2.2)

Hence for U(t,x1,x2,v1,v2)=u(t,x2,v2), its lifted operator is EXACTLY
the one-dimensional operator with amplitude
a(t,A_N(t,x,v),B_N(t,x,v),w2), acting on u at the current (x2,v2).
This can be verified using the symmetric second difference; no
conditionally convergent first-difference interchange is required.
Also

    (partial_t+v.grad_x)U=u_t+v2 u_x.

## NFE3. The paid residual for classical solutions on a compact cylinder

Suppose u is bounded, solves the one-dimensional equation with K1 and
bounded source f on a region, and has a uniformly bounded second
velocity derivative on a slightly larger compact region. The latter
is used only for current velocities enlarged by the small-jump radius.
On a fixed compact cylinder with bounded t,x1,v1, (NFE1.1) gives

    |A_N-x2|+|B_N-v2|<=C/N.

Uniform base Lipschitz continuity of a and (NFE2.2) therefore bound
the lifted equation residual by

    ||error_N||_infinity
       <=(C/N) [||u||_infinity
                 +||u_vv||_(slightly enlarged compact)] ->0. (NFE3.1)

Indeed choose any fixed small cutoff eta>0 whose velocity enlargement
stays in the classical region. For |w2|<=eta the symmetric second
difference is bounded by the local Hessian norm times w2^2, and for
|w2|>eta it is bounded by 4||u||_infinity. Both integrals against
|w2|^(-1-sigma) are finite; the constant in (NFE3.1) may depend on eta.
The resulting lifted source is f(t,x2,v2)+error_N.

Consequently a Holder estimate UNIFORM over all nonnormal S_N in
dimension two would imply the corresponding one-dimensional estimate
on these compact cylinders for this uniformly base-regular coefficient
class, with constants independent of its base Lipschitz norm: apply
the hypothetical estimate to U, then let N tend to infinity. Compare
points with x1=v1=0. The vanishing residual removes the fixed Hessian
and Lipschitz constants from the limiting bound.

This is a conditional implication for the stated regular base class
and compact classical-solution setting. Upgrading it to every Borel
coefficient or every rough exterior datum requires a separate
approximation argument and is not claimed. The algebra alone already
shows that an unrestricted nonnormal extension cannot be justified by
the bounded-condition spectral argument used in NFH.
