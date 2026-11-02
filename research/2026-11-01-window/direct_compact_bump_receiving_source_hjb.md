# A retained receiving source in the compact velocity HJB envelope

Date: 2026-11-02. Author: `/root/direct_route`.
Status: exact local supersolution inequality and controlled-cost bound;
it supplies no spatial receiving-measure comparison.

## CBH1. Setup and the source that survives taking a velocity infimum

Use CLO's compact bump phi supported in a fixed velocity ball V,
0<=phi<=1, with L_K phi>=-C_0 phi for every admitted row. Its support
lies inside the original equation's source velocity domain. Let
u>=0, U=u+delta, and Tu=L_Ku+h with |h|<=H. Define

    m(t,x)=inf_(v in V) U(t,x,v)/phi(v).

The infimum is attained strictly inside V: U>=delta, whereas phi
vanishes at its boundary. It is continuous on compact source patches,
by uniform exclusion of a boundary collar and compact minimization.

Choose a fixed receiving ball J disjoint from the support of phi, with
all increments from V to J bounded above and below. Put

    A(t,x)=integral_J U(t,x,v')dv'.

At any minimizing velocity v*, R(v')=U(v')-m phi(v')>=0 globally,
R(v*)=0, and on J one has R=U. The lower row floor gives

    L_K U(v*) >= m L_K phi(v*) + c_J A(t,x).

For a smooth lower test psi touching m at (t,x), the function
U-psi phi has a local minimum zero at (t,x,v*). Therefore the source
PDE and phi(v*)<=1 imply

    partial_t psi+v*.grad_x psi
       >=-C_0 m +c_J A-H/phi(v*)
       >=-(C_0+H/delta)m+c_J A.                     (CBH1)

Consequently m is a viscosity supersolution of the explicit equation

    partial_t m+max_(v in closure V) v.grad_x m
             +C_delta m >= c_J A,
    C_delta=C_0+H/delta.                            (CBH2)

The source term is a Lebesgue velocity average at the SAME (t,x).
It has not been replaced by a pointwise infimum or discarded. The
appearance of H/delta is recorded and must be paid in any application.

## CBH2. Controlled backward integral cost

For a compact cylinder on which the setup holds, consider absolutely
continuous backward paths gamma with gamma(t)=x and gamma'(s) in
closure V almost everywhere, stopped if they reach the spatial
boundary. The elementary deterministic control value with running
cost c_J A and discount C_delta solves the equality in CBH2. Standard
viscosity comparison here can also be proved by polygonal dynamic
programming, since the velocity set is compact, A is continuous, and
the Hamiltonian is globally Lipschitz in its gradient argument.

Thus, when every admissible path over the indicated interval remains
in the source patch, (CBH2) implies

    m(t,x) >= inf_gamma {
       exp(-C_delta h)m(t-h,gamma(t-h))
       +c_J integral_(t-h)^t exp(-C_delta(t-s))A(s,gamma(s))ds }.
                                                               (CBH3)

For a general patch, use the actual first-exit boundary values in the
same formula; they are nonnegative. For every epsilon>0, an epsilon-
minimizing path consequently obeys

    integral_(t-h)^t A(s,gamma(s))ds
       <= c_J^(-1) exp(C_delta h)[m(t,x)+epsilon]                 (CBH4)

when it does not exit. The analogous stopped bound always holds.
There is no claim that every prescribed path has this property.

## CBH3. Exact scope

This strengthens bare controlled-inf propagation: a small terminal
velocity envelope yields one backward controlled curve along which
the FULL receiving-ball velocity mean has small time integral.
At many points of that curve, one can therefore select a receiving
velocity in J with a small value of U.

It does not produce an absolutely continuous family of spatial curves,
a bound on a spatial supremum, or a same-position coupling of the
curves selected for two complementary deficits. Two low-cost curves
may meet only at a single time. Nor does an infimum over controlled
paths turn into an estimate along any freely prescribed path. These
are the same spatial/branch interfaces left open in CLO and SLM.
