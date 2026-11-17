# Sharp quadratic-label concavity and its uniform small-power gate

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **QLC28**, version 2.
Status: proposed auxiliary algebraic sharpening; independent audit
requested. The current reduction remains conditional and does not
resolve the target.

This revisits the exact CTJ/MET correction because EPT28 now allows
p to decrease with rank. It tracks every p factor and shows precisely
why that new endpoint/source calibration does not itself improve the
old quadratic-label positivity gate.

## 1. Exact least concavity constant

Let a_0,a_1>0, p=a_0+a_1<1,
R(P)=P_0^(a_0)P_1^(a_1), and let N_i take values in a real Hilbert
space of positive dimension. On the convex cone P_i>0, ||N_i||<=M P_i,
M>0, define

    A_i=N_i/P_i,
    V=R sum_i a_i||A_i||^2,
    Q_C=C R-V.                                       (QLC1)

Then Q_C is jointly concave in (P,N) on this cone if and only if

    C>=(p+2)M^2.                                     (QLC2)

This statement concerns this specific quadratic correction; it is not
an obstruction to all nonlinear coefficient potentials.

Along an affine line, use CTJ's exact notation

    dP_i=P_i s_i,     dN_i=P_i(T_i+A_i s_i),
    m=sum_i a_i s_i,  S=sum_i a_i s_i^2,
    F=S-m^2,         T=sum_i a_i||T_i||^2.

Direct differentiation gives

    Q_C''/R
      =-[C-sum_i a_i||A_i||^2]F
           -4sum_i a_i(m-s_i)<A_i,T_i>-2T.            (QLC3)

The relevant identity can be sharpened to

    sum_i a_i(m-s_i)^2
       =S-(2-p)m^2<=S-m^2=F.                         (QLC4)

No factor 1/(1-p) is needed in this step. Put
U_i=(m-s_i)A_i and complete the square:

    Q_C''/R
      =-2sum_i a_i||T_i+U_i||^2
         -[C-sum_i a_i||A_i||^2]F
         +2sum_i a_i||U_i||^2
      <=-[C-(p+2)M^2]F.                              (QLC5)

This proves sufficiency.

For necessity take both A_i=A e for one unit Hilbert vector, with
0<A<M, and choose nonzero s_i with m=0. Put T_i=s_i A e.
Then F=S>0, the square in QLC5 vanishes, and the exact value is

    Q_C''/R=[(p+2)A^2-C]S.

Every such point is in the interior of the cone, and the affine line
stays in the cone for a sufficiently small two-sided interval.
Let A increase to M. Concavity forces QLC2. The same argument works
for scalar labels and does not rely on a boundary tangent direction.

## 2. Quantitative density and label reserves

For 0<=kappa<2 and theta>=0, choose

    C=[p+4/(2-kappa)+theta]M^2.                       (QLC6)

Young's inequality in QLC3, using QLC4, yields

    -Q_C''>=R[theta M^2 F+kappa T].                  (QLC7)

Indeed
4<U,T>+(2-kappa)T >= -4||U||^2/(2-kappa)
in the weighted Hilbert norm. This proves the exact displayed
constant. The limiting choice kappa=theta=0 agrees with QLC2.

For the convenient choice kappa=theta=1, put

    C_b=(p+5)M^2.
    -Q_b''>=R[M^2 F+T],
    5M^2 R<=Q_b<=(p+5)M^2 R.                        (QLC8)

This improves CTJ's sufficient constant
M^2[p+4/(1-p)+1] while retaining the same two reserves.
Its order is still M^2, not p M^2, as p decreases.

## 3. A uniform-p global endpoint label estimate

Specialize to equal exponents a_0=a_1=p/2 and 0<p<=p_0<1.
For X=(P,N), X'=(P',N') in the cone, let D_Q(X,X') be the
one-sided concavity gap

    Q(X)+DQ(X)(X'-X)-Q(X').

Then for Q_b in QLC8,

    D_(Q_b)(X,X')
       >=c_*(p_0) R(P) sum_i a_i||A_i'-A_i||^2,      (QLC9)

with a positive constant independent of p, M and Hilbert dimension.
An explicit choice is

    d_0=1-1/sqrt(2),
    c_*(p_0)=min(2^(-p_0)/8,(1-p_0)d_0^2/8).        (QLC10)

Here A_i' denotes the endpoint, not a line derivative.

If each density ratio x_i=P_i'/P_i lies in [1/2,2], then along
X(s)=(1-s)X+sX',

    R(P(s))>=2^(-p)R(P),
    dA_i(s)/ds
       =x_i/(1-s+s x_i)^2 (A_i'-A_i).

The scalar coefficient is at least min(x_i,x_i^(-1))>=1/2.
Integrate the label part of QLC8 against 1-s. This gives the first
constant in QLC10.

For the complementary ratio range, write
K=product_i x_i^(a_i). Weighted AM-GM applied to
1,sqrt(x_0),sqrt(x_1) gives

    sqrt(K)<=(1-p)+sum_i a_i sqrt(x_i).

Subtracting its square from the weighted second moment proves

    D_R(P,P')/R(P)
      =1-p+sum_i a_i x_i-K
      >=(1-p)sum_i a_i(sqrt(x_i)-1)^2.                (QLC11)

At least one ratio outside [1/2,2] contributes at least d_0^2,
so this is at least (1-p_0)p d_0^2/2. On the other hand
sum_i a_i||A_i'-A_i||^2<=4pM^2. The density reserve
D_(Q_b)>=M^2 D_R, also obtained by integrating QLC8, proves the
second constant in QLC10. This completes the global estimate
without a lower density ratio.

Under a common symmetric translation generator and verified
integrability, QLC9 yields exactly the MET source-weighted label
energy estimate with this uniform c_*. A nonconstant output weight
still retains its exact generator correction; QLC9 does not delete it.

## 4. Every p factor in the existing current reduction

The MET density gap is D_R=O(p) for fixed density ratios as p tends
to zero. Its coefficient energy includes the color weights
a_i=p/2 and is also O(p) for fixed bounded label differences.
For p<=min(1/2,ell/(2L)), MET's explicit physical coefficient-error
constant 6/(ell-pL) is bounded by 12/ell. The endpoint transfer
constant c_* above is bounded away from zero on that entire interval.
Thus neither of these coefficients supplies a hidden factor p.

Suppose the already conditional SAME-current inequality is

    partial_t E>=m_* partial_eta E-K_0 F_label
                                     +other retained terms,

and let K=K_0/c_*. Substitution of the full common auxiliary
Q_b dissipation gives the same corrected quantity as MET:

    S=(m_*-K C_b)E+K int V.                          (QLC12)

Since 0<=int V<=pM^2 E while C_b=(p+5)M^2, the sufficient lower
bound remains

    S>= [m_*-K(p+5)M^2]E.                            (QLC13)

Reducing p alone does not make this positive for arbitrary M or
contrast. Even the exact least concavity constant in QLC2 stays
asymptotic to 2M^2; a nonzero label reserve requires the larger
constant in QLC6. Increasing C by adding another multiple of R
cancels from the corrected quantity, exactly as MET14--15 records.

For a vector of N independent centered cell labels of half-contrast h,
one may take M^2=N h^2. The potential V is then at most pN h^2 E,
but the required concavity correction remains of order N h^2 E.
Normalizing the vector to unit norm moves the same N factor into
the increment factors' quadratic norm. This calculation does not
create a uniform finite-rank gate from ellipticity alone.

The conclusion is narrower than an impossibility claim: the
specific CTJ/MET Young/concave-correction route still needs a
stronger same-current estimate. EPT28's uniform small-p product
faces and dynamically compensated reference remain valid and may
support a different finite-rank construction.

## Sources and next test

Version 2 makes the nontrivial Hilbert label-space convention explicit
in the iff statement. In the zero-dimensional space the quadratic part
vanishes and the least constant is zero. The scalar and matrix
applications and every formula below the convention are unchanged.
Version 1 is preserved at
`../versions/product_sharp_quadratic_label_concavity_constant_v1.md`,
blob `7131c7e80686aae8a6d501357510cc30567ea910`.

- CTJ, `research/2026-11-09-signed-current/notes/covariance_transport_and_linear_label_jensen_gap.md`,
  blob `fc1c2b70cc772bb32d4d8de868738af9bc837bd2`;
  matching audit `0ebe7e842d6c2a8c3a7f54fed13c87b832d136f8`.
- MET, `research/2026-11-09-signed-current/notes/monomial_minimum_endpoint_transfer_and_constant_gate.md`,
  blob `80f3cf15137f7752bf8904da876eb90bc2a4e544`;
  matching audit `96c1cc47517bcecffc43447ccd5d1db84601cd22`.

Both complete sources and matching audits were read before this
sharpening. The next test is an exact signed finite-channel current
that retains the coefficient-density cross term rather than paying
it by this global quadratic-label correction. No such closing
estimate is asserted here.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
