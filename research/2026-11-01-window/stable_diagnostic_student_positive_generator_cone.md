# The exact positive-generator cone for Student covariance tangents

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: exact static observation lemma and a restricted rate obstruction;
independent audit requested. No bound for the actual chronological
Student shear current is proved.

## SPCG1. Signed tangent kernel and its radial coefficient

Use the degree-three Student observation in ambient dimension D>=1.
For A>0 and a symmetric tangent H, RCA gives

    L_(A,H)=(1/2)H:D^2(I+|A^(1/2)D|)^(-1).

Whiten coordinates so A=I and put B=A^(-1/2)HA^(-1/2).
The resolvent kernel is the mixture of Poisson densities

    q(z)=c_D int_0^infinity e^(-a) a
                              (a^2+|z|^2)^(-(D+1)/2) da.

For z=r theta!=0, its signed tangent jump kernel therefore has the
form, with a positive dimensional constant c,

    j_B(r theta)=c J0(r)[(D+3) R(r) theta^T B theta-tr B],
    J0(r)=int_0^infinity a e^(-a)(a^2+r^2)^(-(D+3)/2)da,
    R(r)=r^2 J1(r)/J0(r),
    J1(r)=int_0^infinity a e^(-a)(a^2+r^2)^(-(D+5)/2)da.  (SPCG1)

This follows by two ordinary derivatives of each Poisson density;
the representation is the even compensated jump operator already
justified in RCA, including its action at zero.

After a=ru, R(r) is the expectation of (1+u^2)^(-1) under the
probability density proportional to

    u(1+u^2)^(-(D+3)/2)e^(-r u),  u>0.

Exponential tilting towards smaller u increases the expectation of
this decreasing function. Explicitly its r derivative is minus its
covariance with u, which is nonnegative by the independent-copy
identity for covariance of opposite-monotone functions. For r>0
all moments needed in that differentiation are finite. Dominated
convergence at r=0, and concentration at u=0 as r tends to infinity,
give

    R(0+)=(D+1)/(D+3),  R(infinity)=1,
    R is strictly increasing.                        (SPCG2)

The first value uses int_0^infinity u(1+u^2)^(-p)du=1/[2(p-1)].

## SPCG2. Necessary and sufficient positivity

The tangent operator is an even Levy Markov generator exactly when

    tr B <= (D+1) lambda_min(B).                      (SPCG3)

For necessity, nonnegativity of its off-origin jump density and
SPCG2, in a smallest-eigenvalue direction as r tends to zero, give
SPCG3. If lambda_min(B)<0, then tr B>=D lambda_min(B)>
(D+1)lambda_min(B), so the condition cannot hold. Thus SPCG3 implies
B>=0 (and B=0 when its smallest eigenvalue is zero). For B>=0,
SPCG2 gives

    (D+3)R(r) theta^T B theta-tr B
           >=(D+1)lambda_min(B)-tr B>=0,

which proves sufficiency. Its jump kernel has the integrability
required of a Levy measure by RCA2. Conversely a negative value on
an open off-origin set contradicts the Markov maximum principle
using a nonnegative smooth test supported in that set. No local
diffusion term can repair that off-origin sign.

For example a positive tangent supported only in the spatial block
of a full-phase observation has smallest eigenvalue zero and positive
trace, so it is not a positive Student observation generator.

## SPCG3. Radial dissipation dominates every signed tangent

The positive radial tangent B=I has jump density comparable to

    min(|z|^(-D-1),|z|^(-D-3)).

This also follows directly from RCA8: restrict its positive a
integral to [1,2] for both small and large |z| to obtain the lower
bound; the upper bound is RCA2. Consequently

    |j_B(z)|<=C_D ||B|| j_I(z).                     (SPCG4)

Let m,n be any finite positive pair observed by this Student kernel
and any other fixed common observation, and set r=n/m. In the
finite-cap application all entropy derivatives are finite. The exact
common translation-generator pairing is

    -partial_H H_psi(m,n)
       =int j_(A,H)(w) int m(z)
                     D_psi(r(z)||r(z+w)) dz dw,

where D_psi(a||b)=psi(a)-psi(b)-psi'(b)(a-b)>=0.
The identity follows by changing variables in both density-generator
terms. Even compensated second differences justify it for the signed
kernel; bounded Student scores and the finite cap give integrability.
Hence the radial covariance dissipation J_rad=-partial_A F is
nonnegative and

    |partial_H F|<=C_D ||A^(-1/2)HA^(-1/2)|| J_rad.  (SPCG5)

The radial mass bound J_rad<=C_D mass(n) follows independently from
RCA6. SPCG5 retains a dissipation quantity instead of discarding it
for that mass bound; it does not automatically telescope it for a
time-dependent physical prior.

## SPCG4. Restricted rate obstruction at diagonal kinetic covariance

In phase dimension D=2d take A=diag(S^2 I_d,R^2 I_d). The kinetic
shear tangent H_s=J_kin A+A J_kin^T whitens to

    B_s=[[0,c I_d],[c I_d,0]],  c=R/S.

Suppose a BLOCK-DIAGONAL covariance expansion has normalized tangent
B_f=diag(a I_d,b I_d), and one wants the kernel difference between
that expansion and either shear sign to be nonnegative. By SPCG3,
this is equivalent to

    sqrt((a-b)^2+4c^2) <= (a+b)/(2d+1).             (SPCG6)

Indeed the trace is d(a+b), and the least eigenvalue of B_f plus or
minus B_s is [a+b-sqrt((a-b)^2+4c^2)]/2. In particular a+b>=
2(2d+1)c, and |a-b|<=(a+b)/(2d+1); both normalized expansion rates
must therefore be bounded below by a positive dimensional multiple
of R/S. Purely spatial expansion cannot dominate the shear by a
positive Student generator while the velocity covariance stays fixed.

For the radial choice a=b=lambda this is lambda>=(2d+1)R/S.
A radial scale flow fast enough to absorb the shear thus has a large
velocity expansion rate as S tends to zero. This is only an
obstruction to this diagonal positive-generator absorption argument.
A general covariance flow may use off-diagonal shear and retain the
velocity scale, but then its actual spatial/shear boundary and
chronological entropy faces must be controlled separately. Neither
SPCG5 nor SPCG6 proves or disproves FSC7.
