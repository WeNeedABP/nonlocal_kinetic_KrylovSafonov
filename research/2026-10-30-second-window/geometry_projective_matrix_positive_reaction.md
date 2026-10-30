# A bounded projective moment matrix with positive collision reaction

Date: 2026-10-30. Author: `/root/clock_replica_regularization`.
Status: proved pointwise full-row matrix inequality and its actual-law
moment consequence. A determinant transport estimate is still missing.
This construction uses no velocity killing or hard velocity boundary.

## PMR1. Statement

Let `0<sigma<2`, and let an increment-even row satisfy

    k(w)=k(-w),       lambda<=k(w)<=Lambda,
    L f(v)=PV integral [f(v+w)-f(v)]k(w)|w|^(-d-sigma)dw.

The row may depend measurably on time, position and the current velocity;
the following calculation freezes that dependence at the receiving
state. Define

    R(v)=(1+|v|^2)^(1/2),
    psi(v)=(1,v)/(1+|v|^2) in R^(d+1),
    Q(v)=psi(v)psi(v)^T.

There are positive structural constants c,C such that, in Loewner order,

    L Q(v)+C Q(v)
       >=c R(v)^(-sigma-4) I_(d+1).                     (PMR1)

The functions Q and each physical flux `v_i Q` are globally bounded.
The entries of Q are C2 with globally bounded first and second
derivatives, so LQ is globally bounded for every admissible frozen row.

An affine velocity hyperplane is still detected exactly: if a positive
velocity measure eta is supported on `n.v=b`, then

    (-b,n)^T [integral Q(v)eta(dv)](-b,n)=0.              (PMR2)

Conversely, a nonzero kernel vector c of this matrix means
`c_0+c_v.v=0` eta-almost everywhere. If eta is nonzero, the velocity
part c_v cannot vanish. Thus the matrix detects precisely affine
hyperplane confinement, even though its test and flux are bounded.

## PMR2. Exact local normalization of one scalar projection

Fix `c=(c_0,c_v) in R^(d+1)` and put

    g(v)=c.psi(v),             A=g(v),
    b=v/R(v),                 B=c_v/R(v),
    D=B-2A b.

At the frozen point v, write w=R(v) z. Direct algebra gives

    g(v+Rz)-g(v)
       =[D.z-A|z|^2]/[1+2b.z+|z|^2].                   (PMR3)

For |z|<=1/4 the denominator lies in [1/2,2], uniformly in |b|<1.
The carré du champ is

    Gamma g(v)=integral [g(v+w)-g(v)]^2
                                      k(w)|w|^(-d-sigma)dw.

Using the lower kernel bound and the denominator upper bound in PMR3,
then integrating over the symmetric ball |z|<=1/4, gives

    Gamma g(v)
      >=c_1 R(v)^(-sigma)(|D|^2+A^2).                  (PMR4)

Indeed, the cross term between D.z and A|z|^2 integrates to zero
against the radial stable measure. The two remaining integrals are
strictly positive multiples of |D|^2 and A^2. Their finiteness uses
sigma<2 for the linear term; the quadratic term is even more integrable.

To compare this expression to the original vector c, invert the
definitions:

    c_v=R D+2A v,
    c_0=A(1-|v|^2)-R D.v.

Since R>=1, this implies

    |c|^2<=C_d R^4(A^2+|D|^2),
    Gamma g(v)>=c_2 R^(-sigma-4)|c|^2.                  (PMR5)

## PMR3. The first-order reaction is controlled by the carré du champ

Split Lg into |w|<=R/4 and |w|>R/4. On the small part use the centered
second difference, which is legitimate because the row is increment
even. The normalized rational function in PMR3 has second derivatives
bounded by `C(|A|+|D|)` on |z|<=1/4. Consequently

    |L_small g(v)|<=C R^(-sigma)(|A|+|D|),
    |L_small g(v)|^2<=C R^(-sigma) Gamma g(v),            (PMR6)

where the second line uses PMR4. No derivative of k is taken.

The measure of the large-jump part is at most C R^(-sigma). Its
Cauchy--Schwarz estimate is therefore

    |L_large g(v)|^2
       <=C R^(-sigma) integral_(|w|>R/4)
                        [g(v+w)-g(v)]^2k(w)|w|^(-d-sigma)dw
       <=C R^(-sigma) Gamma g(v).                       (PMR7)

Thus

    |Lg(v)|^2<=C_0 R^(-sigma) Gamma g(v).                (PMR8)

All these integrals are finite: g is bounded C2 for fixed c, and the
large-jump measure is finite. PMR8 uses the lower stable bound through
PMR4 and the upper bound in the two estimates of Lg.

## PMR4. Positive matrix reaction

The exact carré-du-champ identity gives

    L(g^2)=2g Lg+Gamma g.

By PMR8 and Young's inequality,

    2g Lg>=-(1/2)Gamma g-2C_0 R^(-sigma)g^2,

and hence, using PMR5,

    L(g^2)+2C_0 R^(-sigma)g^2
       >=(1/2)Gamma g
       >=(c_2/2)R^(-sigma-4)|c|^2.                     (PMR9)

Since R^(-sigma)<=1, PMR9 proves PMR1 with C=2C_0. The argument
holds for every vector c with the SAME constants, so this is a
Loewner matrix inequality, not merely a finite family of scalar tests.

The norm of Q is `|psi|^2=R^(-2)<=1`; therefore
`|v_i Q|<=|v|R^(-2)<=1`. Its C2 bounds follow directly from the
rational formula with denominator 1+|v|^2. The usual small/large
stable split consequently gives a structural uniform bound on LQ.

## PMR5. Actual occupation measures and the remaining transport gate

Let mu(dt,dx,dv) be an actual finite-on-compact-time kinetic occupation
measure with its bounded-test forward/Dynkin identity. Define
matrix-valued base measures

    M(dt,dx)=integral Q(v)mu(dt,dx,dv),
    F_i(dt,dx)=integral v_i Q(v)mu(dt,dx,dv),
    S(dt,dx)=integral LQ(t,x,v)mu(dt,dx,dv),
    m_w(dt,dx)=integral R(v)^(-sigma-4)mu(dt,dx,dv).

Their exact distributional equation, including the original initial
and terminal traces when the time interval has endpoints, is

    partial_t M+sum_i partial_(x_i)F_i=S.                (PMR10)

All matrix tests and physical fluxes used to obtain this equation are
bounded. No moment at velocity infinity is needed for these particular
terms. PMR1 gives the positive measure inequality

    S+C M>=c m_w I_(d+1).                               (PMR11)

The scalar measure m_w is equivalent to the unweighted base
occupation: its weight is strictly positive at every finite velocity.
At a compact source for which conditional velocity moments have been
paid, one may obtain further quantitative comparisons, but they are
not needed for the qualitative equivalence just stated.

On the singular-base hyperplane from PSH, M is rank deficient by
PMR2. PMR11 supplies a positive reaction in every missing direction,
with a bounded scalar loss C M. This avoids the unbounded reaction
created by hard velocity killing. It is still compatible with a flux
that immediately carries the new direction away from the singular
carrier.

In particular, PMR10--11 do NOT by themselves justify differentiating
log det M, restricting their divergence to the singular part of the
base measure, or discarding a normal-current trace. A pressure or
determinant argument must still control that actual transport flux
and its physical-time boundaries. The exact original target remains
unresolved.
