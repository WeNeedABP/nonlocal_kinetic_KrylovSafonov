# A positive-data resolvent keeps complementary currents at one physical state

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: exact positive-kernel and minimum-contact reduction, self-checked;
independent review requested. The signed commutator at the selected
minimum and the final contact/localization construction remain unpaid.

This is a companion to PRC, not a target proof. It uses the positive
complementary deficits themselves. The velocity regularizer has exactly
the stable tail, which allows both a generator bound and comparison
with the actual receiving row. It keeps the complementary unlogged
currents cancelling at the SAME physical point.

## PUG1. A positive velocity kernel with three uniform properties

Fix 0<sigma<2 and set

    k(z)=c_(d,sigma)(1+|z|^2)^(-(d+sigma)/2),
    k_R(z)=R^(-d)k(z/R),       R>0,

normalized to have integral one. There are finite structural constants
C_0,C_1,C_2 such that

    k_R*k_R<=C_0 k_R,
    k_R(w)<=C_1 R^sigma |w|^(-d-sigma),                  (PUG1.1)
    integral |k_R(z+w)+k_R(z-w)-2k_R(z)|
                          |w|^(-d-sigma)dw
                              <=C_2 R^(-sigma)k_R(z).   (PUG1.2)

For completeness it suffices to prove the statements at R=1.
The first follows by splitting the convolution into |y|>=|z|/2
and |z-y|>=|z|/2; in each part one factor is at most C k(z),
and the other has integral one. The second follows immediately from
the displayed formula for k.

For the third, |w|<=1 is paid by
sup_(|u-z|<=1)|D^2k(u)|<=C k(z) and the finite second stable moment.
For |z| large and 1<|w|<=|z|/2, both translated kernels are at most
C k(z), and the stable mass is finite. On |w|>|z|/2, the portion
where |z+w|<=|z|/2 contributes at most
C|z|^(-d-sigma) integral k<=C k(z); on its complement
k(z+w)<=C k(z), and likewise for z-w. The unshifted term is
immediate. Bounded |z| uses the same near/far split. Scaling proves
(PUG1.2). No first moment of k is used.

The tail exponent d+sigma is important. A heavier tail would fail
the second comparison in (PUG1.1); a faster tail would fail the
uniform generator-to-k ratio at large z.

## PUG2. Convolving a positive function pays every actual even row

Let A be any bounded positive function and G=k_R*A. Tonelli and
(PUG1.2) give

    integral |delta_w^2 G(v)|nu(dw)
                              <=C_2 R^(-sigma)G(v).     (PUG2.1)

Thus for ANY increment-even original row with upper bound Lambda nu,

    |L_K G(v)|<=C Lambda R^(-sigma)G(v),
    |N_K(-log G)(v)|<=C Lambda R^(-sigma).               (PUG2.2)

The second identity uses N_K(-log G)=-L_KG/G. These estimates are
uniform in the positive lower bound of A. They retain the actual
departure row, rather than changing it to a symmetric receiver law.
Also

    k_R*G<=C_0 G.                                       (PUG2.3)

## PUG3. The finite-past positive resolvent and its exact current

Use one constant reference operator

    D_ref=T-(lambda/2)L_nu

and its backward kinetic semigroup S_s. For a positive deficit
delta<=U<=2+delta define

    A(t,z)=integral_0^T r exp(-rs)S_s U(t-s,.) (z)ds
                                              +delta exp(-rT),
    G=k_R*_v A.                                        (PUG3.1)

The lower tail cap gives the favorable inequality

    D_ref A=r(U-A)+r exp(-rT)[delta-S_T U(t-T)]
                                                      <=r(U-A).

Consequently

    D_ref G<=r(k_R*_v U-G)+C_U,
    C_U=[T,k_R*_v]A.                                   (PUG3.2)

For fixed smooth bounded data with bounded derivatives, the current
has the exact expression

    C_U(t,x,v)=integral k_R(v-w)(v-w).grad_x A(t,x,w)dw.  (PUG3.3)

At sigma<=1, the kernel itself has no finite first moment. Nevertheless
(PUG3.3) is legitimate in this smooth reference setting: A_t and
L_nu A are bounded for the fixed data, and the actual reference
equation implies that w.grad_x A is bounded. Thus the integrand's
scalar product, after multiplication by k_R, is absolutely integrable.
Alternatively (PUG3.2) defines the commutator distributionally before
passing through a regularization. No finite-vector-flux assertion for
(w k_R)*A is made at infinite first moment.

For complementary U_0+U_1=2+2delta, using the SAME r,T,k_R and
lower cap delta for each gives

    A_0+A_1=G_0+G_1=2+2delta-2exp(-rT),
    C_(U_0)+C_(U_1)=0                                  (PUG3.4)

at every common physical (t,x,v). The sum is spatially and temporally
constant. This is an unlogged common-state cancellation, not a
comparison of currents evaluated at two different minima.

## PUG4. The source average is paid by the exact minimum residual

Suppose m=U/G has an ACTUAL global receiving minimum at an interior
classical point, with the correct past-time minimum sign. Thus

    D(w):=U(t,x,v+w)-m G(t,x,v+w)>=0,       D(0)=0.

The exact residual is

    E=int [U(v+w)/U(v)-G(v+w)/G(v)]K_v(w)dw
      =(1/(mG(v)))int D(w)K_v(w)dw>=0.                  (PUG4.1)

Since the two smooth functions touch to first order, the small-mark
integral is finite in the classical setting; the bounded positive
functions pay the tail. Using (PUG1.1), (PUG2.3), and K_v>=lambda nu,

    (k_R*U)(v)/G(v)
       =m(k_R*G)(v)/G(v)+(k_R*D)(0)/G(v)
       <=m C_0+(C_1/lambda)m R^sigma E.                 (PUG4.2)

This is an exact payment by the ACTUAL row at the actual physical
source, at the same time and position. No independent-center or
physical-maximizer density statement is needed.

## PUG5. The resulting minimum-contact inequality

Let the original equation be TU=L_KU+h at the selected point. The
minimum contact, including its one-sided time sign, gives

    (T-L_K)G/G >= E+h/U.                               (PUG5.1)

Indeed U-mG has a nonnegative receiving difference, and its transport
derivative is nonpositive at a past-terminal minimum. Combining this
with (PUG3.2), (PUG2.2) for the actual and reference rows, and
(PUG4.2) yields

    r(1-C_0m)
      +[1-r(C_1/lambda)m R^sigma]E
       <=C Lambda R^(-sigma)+C_U/G+|h|/U.              (PUG5.2)

In particular, if

    m<=min(1/(2C_0),lambda/(2r C_1 R^sigma)),

then

    r/2+E/2<=C Lambda R^(-sigma)+C_U/G+|h|/U.           (PUG5.3)

Choosing r as a sufficiently large structural multiple of
Lambda R^(-sigma) leaves a positive structural gap on the left.
A bound for the signed ratio C_U/G at this actual minimum, possibly
using the remaining positive E, is the exact unresolved current gate.
The equation does not permit that term to be dropped.

## PUG6. Shared receiving overlap supplies a small-ratio input

For a fixed compact family of two starting phase points, the positive
averaging measures in (PUG3.1) have a common physical receiving
component on any fixed age band inside (0,T). One can restrict the
initial k_R velocity draws to a fixed ball and then use CTO's compact
lower bound for the constant kinetic kernels. Both receivers at each
age use the SAME physical past time.

It follows that for some structural c_*>0,

    G_0(t,z_0)+G_1(t,z_1)>=c_*                         (PUG6.1)

on that compact family, independently of delta. If the original pair
has U_0(t,z_0),U_1(t,z_1)<=delta+epsilon, at least one ratio obeys

    U_i(t,z_i)/G_i(t,z_i)<=2(delta+epsilon)/c_*.         (PUG6.2)

Thus a near-extreme shared pair creates a small-ratio comparison
input. A complete argument still has to attain/localize the relevant
minimum inside the actual equation patch, keep its full receiving
comparison, control the source ratio, and pay C_U/G in (PUG5.2).

The cancellation (PUG3.4) is valuable structure but is not that last
payment: the two individual minimizing points may differ. The note
therefore gives a coherent actual-source reduction of the comparison,
without claiming a Holder estimate or a signed-current bound not yet
proved.
