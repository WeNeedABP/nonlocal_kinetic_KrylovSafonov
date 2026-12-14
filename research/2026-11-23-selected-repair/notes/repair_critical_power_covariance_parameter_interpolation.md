# Joint power and isotropic covariance variation has a square-root cost

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **CGI37**.
Status: proved fixed-prior parameter/covariance inequality. No complete
physical-current estimate or native closing argument is asserted.

## 1. Exact object and scope

Use the full IPF35 source, exact
`70e26e371c0f9e102cdb6995ff78046a0bc8a26f`, and matching audit
`e6c6f608ad3b0cdbf485434f654274cbfa738f37`; IPJ37, exact
`dbab1a19e0c740898338632ca84c38be0a37c33e`; and LCP37, exact
`a2e3c5c89d39451b0cd822ef9924c5cdfd30816e`, for the exact
Gaussian heat derivative. The full texts were read. The Gaussian
entropy estimate used below is proved directly in Section 3.

Hold fixed a finite actual source measure mu of mass M and its
actual complementary fields u_0,u_1 in [0,1], u_0u_1=0. There are
two allowed bases:

    (a) b=u_0^r+u_1^r, fixed r>0, c>r,
        k(p)=r+(c-r)/p;
    (b) b=1, fixed c>0, k(p)=c/p.

In case (b) r=0 is notation for the unweighted base, not a
substitution u_0^0+u_1^0. Throughout 0<p<=1/2. Put

    P=K_Gamma(b mu), a_i=K_Gamma(u_i^k mu), x_i=a_i/P,
    R_i=P x_i^p, N_i=int R_i, N=N_0+N_1,
    U_(c,i)=int u_i^c dmu, U_c=sum_i U_(c,i), Z=N-U_c.

Slots of zero colored mass are omitted. A zero base mass gives
the trivial zero functional. Otherwise P>0 and 0<=x_i<=1.
The independent intrinsic posterior floor is NOT included in this
note: its baseline and explicit p dependence would require a
different derivative. A fixed positive-semidefinite covariance
floor is permitted below.

## 2. Exact relative entropy and the power derivative

At a fixed positive covariance let Q_b and Q_i be the actual
posteriors of b mu and u_i^k mu. Define

    K_i=int R_i(y) KL(Q_i(.|y)||Q_b(.|y))dy,
    K_total=sum_i K_i.                                    (P1)

In case (a), on the own-color source support b=u_i^r, so the
conditional density ratio is u_i^(k-r)/x_i. In case (b) it is
u_i^k/x_i. Direct differentiation at fixed Gamma therefore gives

    partial_p N|Gamma=-K_total.                           (P2)

For example, p k'(p)=-(k-r), exactly canceling the height part
in the logarithm of that conditional ratio. Also

    0<=K_i<=int P x_i^p(-log x_i)<=M/(e p),
    K_total<=2M/(e p).                                    (P3)

Here the source log height is nonpositive, and
sup_(0<x<=1) x^p(-log x)=1/(e p). This is a uniform absolute
bound, not a posterior-density bound at each source.

Define two finite measures on source and output:

    dM_i=K_Gamma(y-z)u_i(z)^k x_i(y)^(p-1)dmu(z)dy,
    dB_i=K_Gamma(y-z)u_i(z)^c dmu(z)dy.                    (P4)

Their masses are N_i and U_(c,i). Their exact logarithmic ratio is
(1-p) times the conditional log ratio in P1. Hence

    int log(dM_i/dB_i)dM_i=(1-p)K_i.                       (P5)

Conditional Holder gives N_i>=U_(c,i). Therefore the relative
entropy of the normalized probabilities satisfies

    D_i:=KL(M_i/N_i || B_i/U_(c,i))
       =(1-p)K_i/N_i-log(N_i/U_(c,i))
       <=(1-p)K_i/N_i.                                   (P6)

If U_(c,i)=0, then the colored slot is absent; otherwise this
normalization is legitimate. All source measures in P4 are the
actual ones. In particular B_i is a reference for a calculation,
not an alternative physical law.

## 3. A Gaussian entropy bound with its sharp leading coefficient

If a probability Q has relative entropy D against a probability
whose own-noise marginal is the standard n-dimensional Gaussian,
then the entropy variational inequality gives, for 0<t<1/2,

    t E_Q |xi|^2 <=D-(n/2)log(1-2t).                      (P7)

This follows directly from rs<=r log r-r+exp(s), or from Jensen
after normalizing the exponential test. In particular

    E_Q |xi|^2<=2D+C_n[1+log(1+D)].                        (P8)

For D<=1 take t=1/4. For D>=1 take
t=(1-1/(1+D))/2. Then 1/t=2(1+1/D), which proves P8 with
the displayed coefficient 2 before D and a dimension-only
constant in the logarithmic remainder.

Under B_i/U_(c,i) from P4, xi=Gamma^(-1/2)(y-z) is exactly
standard Gaussian, independent of its source. Apply P8 and P6
to M_i/N_i. Since its output disintegration is R_i Q_i, the
result is

    A_i:=int R_i E_(Q_i)|xi|^2
       <=2(1-p)K_i
             +C_n N_i[1+log(1+K_i/N_i)].                  (P9)

Summing and using N<=2M, P3, and concavity of
(n,k)->n log(1+k/n), gives

    A:=sum_i A_i
       <=2(1-p)K_total+C_n M[1+log(1/p)]
       <=C_n M/p.                                       (P10)

The base noise has a separate simple bound. Since x_i^p<=1,

    A_b:=sum_i int R_i E_(Q_b)|xi|^2
       <=2 int P E_(Q_b)|xi|^2
       =2n int b dmu<=2nM.                               (P11)

Thus no unweighted moment has been inserted in place of a
posterior-weighted one. Each of the two weights is explicit.

## 4. The Gaussian Fisher quantity and the joint derivative

Let m_i=E_(Q_i)xi and m_b=E_(Q_b)xi. Jensen and Cauchy give

    I:=sum_i int R_i |m_i-m_b|^2
       <=A+2sqrt(A A_b)+A_b
       <=2(1-p)K_total+C_n M/sqrt(p).                     (P12)

In the last step use P10--P11 and
1+log(1/p)<=C/sqrt(p) on (0,1/2]. The bound is uniform in
the covariance, the prior, c,r,k, and every source rarity.

Fix a positive matrix Sigma and a positive-semidefinite matrix
Gamma_floor, independent of p, and set

    F(p)=N_(p,k(p))(p Sigma+Gamma_floor).                   (P13)

The exact Gaussian derivative in a positive direction B is

    partial_Gamma N:B
       =[p(1-p)/2]sum_i int R_i
                 |grad log x_i|_B^2.                     (P14)

For Gamma_floor=0, differentiation of P13 and P2 gives the exact
identity F'(p)=-K_total+(1-p)I/2. For a nonzero fixed floor,
Sigma<=Gamma/p and P14 is nonnegative in positive directions,
so the same expression is an upper bound. By P12,

    F'(p)<=-p(2-p)K_total+C_n M/sqrt(p)
                                      <=C_n M/sqrt(p).    (P15)

The same statement holds for Z because U_c is independent of p.
The exact full-gradient formula, not an unbounded old Euler
backprojection, is used here. The bounds P3 and P10 make the
derivative integrable on every compact positive p interval.
Approximation by compact positive Gaussian arrays and these
bounds justify the statement for general finite actual measures.

In particular for 0<p_1<p_0<=1/2,

    F(p_1)>=F(p_0)-2C_n M(sqrt(p_0)-sqrt(p_1)).            (P16)

The estimate is one-sided. F need not be monotone in p; even
two saturated Gaussian atoms can have a positive small-p
derivative along the critical covariance scale. No monotonicity
claim is needed for P15--P16.

## 5. A precise calendar-time interface, without double copy

At one actual time freeze mu and the fields. If an observer is
represented as Gamma(t)=p(t)Sigma(t)+Gamma_floor, the contribution
from varying ONLY p and its isotropic covariance prefactor is

    p'(t)[partial_p N+partial_Gamma N:Sigma(t)].             (P17)

For decreasing p this is bounded below by

    |p'|p(2-p)K_total-C_n M |p'|/sqrt(p).                  (P18)

The negative term integrates to at most 2C_n M sqrt(p_initial),
independently of the speed of decrease. The estimate is pointwise
in every positive Sigma, so it also survives averaging a declared
independent normalized covariance law whenever the exact parameter
representation and differentiation are justified.

P17 is ONE component of the derivative of the whole observed
functional. It must not be added to an already counted full
boundary-copy current. The remaining normalized-covariance change
p partial_Gamma N:Sigma'(t), the actual physical/shared-field
current, and the original source and baseline ledgers are still
present. A revealed future observer may require a law-level
scaling argument to identify these components; this note does
not change its retained marks or assert that such a physical
observer law has already been constructed.

The normalized covariance must shrink to obtain a native fine
face, and P15 does not pay that shrinkage. Thus the square-root
parameter cost removes one possible weighted-KL difficulty but
does not constitute a closing current theorem.
