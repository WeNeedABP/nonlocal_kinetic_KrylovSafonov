# Future-free-flight entropy: exact commutator and a coherent-tube obstruction

Date: 2026-10-25. Author: /root/signed_transport/entropy_algebra.
Status: author-checked auxiliary identities and countercheck.
This note does not prove or refute AT_theta or the original Holder estimate.

The proposed repair is to integrate APC's bounded coherence entropy along
virtual free transport. This removes spatial derivatives from the *physical
transport derivative of the new potential*, but changes the collision
direction. The exact change is decisive.

## FFE1. Definitions and bounded endpoint

Work in one spatial dimension. For a smooth nonnegative phase density f,
with total mass M<=1 and sufficient decay, let

    (S_s f)(y,v)=f(y-sv,v),   s>=0.
    m_s(y)=integral (S_s f)(y,v)dv,
    pi_(s,y)(dv)=(S_s f)(y,v)dv/m_s(y).

Use an even smooth compact plateau bump 0<=psi<=1, psi=1 on [-1,1].
For either a fixed r>0 or APC's radius r(m)=r_*(1+m)^(-theta), define

    J_s(y)=E_(pi_s tensor pi_s) psi((V-W)/r(m_s(y))),
    E_s(f)=integral m_s J_s dy,
    P_tau(f)=integral_0^tau E_s(f) ds.

Use the evident zero value where m_s=0. Since 0<=J_s<=1,

    0<=E_s(f)<=M,     0<=P_tau(f)<=tau M.                    (FFE1.1)

For a purely freely transported curve f_t=S_t f, the semigroup identity
gives E_s(f_t)=E_(s+t)(f). Therefore, whenever the derivative exists,

    (d/dt)P_tau(f_t)|_(t=0)=E_tau(f)-E_0(f).                (FFE1.2)

More generally this identity holds in integrated form in t for continuous
E_s, which avoids differentiating the local density. The same construction
for D_s=M-E_s gives derivative D_tau-D_0. The identity is useful and exact,
but it concerns P_tau, not the unpaid derivative of E_0 in APC.

## FFE2. The collision direction after virtual free flight

Assume initially enough regularity and positivity of m_s to justify the
following first variations and centered integrals. They can also be stated
with finite jump cutoffs before taking any limit. Let

    U_s(y,v)=integral psi((v-u)/r(m_s(y))) pi_(s,y)(du).

At fixed s, the first variation of E_s with respect to the sheared density
S_s f is

    A_s(y,v)=2U_s(y,v)-J_s(y)
                         +m_s r'(m_s) partial_r J_s(y).    (FFE2.1)

For fixed r the final term is zero. For APC it is

    -theta [m_s/(1+m_s)] r partial_r J_s.

To verify FFE2.1, write E_density=B/m with
B=double_integral psi((v-u)/r(m))f_v f_u dvd u.
Variation of its two factors yields 2U; variation of 1/m yields -J; and
variation of the radius yields m r'(m)partial_r J. No density-derivative
term is omitted.

A jump at the actual current base (x,v) to (x,v+w) changes future coordinates
from (y,v) to (y+s w,v+w), where y=x+s v. Thus the current first variation of
P_tau is

    W_tau(x,v)=integral_0^tau A_s(x+s v,v) ds,              (FFE2.2)

and, for the actual source kernel k(x,v,w), its collision contribution is

    C P_tau
      = integral f(x,v) integral k(x,v,w)
                    [W_tau(x,v+w)-W_tau(x,v)]dw dxdv.     (FFE2.3)

When k is increment even this is exactly half the centered integral.
At each fixed s the inner centered difference is

    A_s(y+s w,v+w)+A_s(y-s w,v-w)-2A_s(y,v).              (FFE2.4)

The coefficients may be arbitrary measurable source-dependent coefficients.
The formula differentiates the entropy functional, not the coefficient.
All integrals can first be written with epsilon<|w|<R; passage to the full
principal value requires the corresponding regularity/integrability of W.

Equation FFE2.4 is a difference along the direction (s,1). It is not the
vertical velocity difference at fixed future y that appears in APC2.
Boundedness of A_s and W_tau alone controls large jumps, not the singular
small-jump integral. Consequently FFE1.1 does not bound FFE2.3 uniformly.

## FFE3. Exact vanishing on a fully coherent future posterior

The distinction in FFE2 cannot be suppressed even for very regular
probability densities. Fix s>0 and r>0. Let

    f(x,v)=g(x)h(v),

where g>=0 is a smooth probability density supported in [-epsilon,epsilon]
and h>0 is a smooth probability density on R, for example a Gaussian.
Take 2epsilon/s<r. Then m_s(y)>0 at every y, and

    supp pi_(s,y) lies in
          {v: |v-y/s|<=epsilon/s}.

Every pair in this posterior differs by less than r. Therefore

    J_s(y)=1,   E_s(f)=1.                                 (FFE3.1)

More strongly, whenever x is in supp g and y=x+s v, the same support
geometry gives

    U_s(y,v)=1,   A_s(y,v)=1.

After any jump w, the future point is (y+s w,v+w), and

    (y+s w)-s(v+w)=y-sv=x.

The jump preserves the actual spatial strip. Hence the identical argument
gives A_s(y+s w,v+w)=1 for every w. Both centered increments in FFE2.4
vanish pointwise on the source support. Thus

    C E_s(f)=0                                           (FFE3.2)

for **every** increment-even stable-like source kernel, and in fact for
every jump kernel for which the expression is defined. This is exact,
not a small-epsilon limit.

The same countercheck works for APC's adaptive radius. If H=||h||_infinity,
then

    m_s(y)<=H/s,
    r(m_s(y))>=r_*(1+H/s)^(-theta).

Choose

    2epsilon/s<r_*(1+H/s)^(-theta).                       (FFE3.3)

All pair tests and source-to-posterior tests remain in the plateau, and
partial_r J_s=0. Therefore A_s=1 on every source and every shifted
destination, and FFE3.2 still holds.

For any fixed virtual-time interval [a,tau], a>0, one may choose epsilon
so that

    2epsilon/a<r_*(1+H/a)^(-theta).

Then FFE3.1--3.2 hold simultaneously for every s in [a,tau]. Only the
vanishing early virtual-time interval can contribute to the collision
derivative of P_tau in this family. No estimate for its size is claimed.

## What this calculation excludes, and what it leaves open

Future-free-flight averaging has a bounded endpoint and a clean physical
transport identity. It cannot inherit APC's negative coherent-core collision
source at positive virtual flight times. In FFE3 the posterior is entirely
within the core and all its complementary velocity-pair mass is zero,
but the collision derivative is exactly zero. An inequality asserting a
strict negative multiple of m_s r(m_s)^(-sigma) there, with no additional
spatial-shift term, is false.

This is a counterexample to that proposed auxiliary collision inequality,
not to the original target or AT_theta. A successful future-flight argument
must keep the oblique difference FFE2.4 and obtain an estimate for its
additional spatial displacement. It may still use the early virtual-time
layer, a different kinetic test, or a nonlocal signed interaction. The
bounded endpoint alone pays none of those terms.

