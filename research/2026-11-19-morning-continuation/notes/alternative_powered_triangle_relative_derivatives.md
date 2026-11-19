# Relative derivatives of the powered triangular stable observer

Date: 2026-11-19 UTC. Author: `/root/alternative`.
Identifier: **HTK32**, version 1.
Status: written auxiliary kernel theorem; independent audit requested.
This concerns the independent observation law, not a heat kernel for an
arbitrary original rough kinetic row.

## 1. Exact inputs and the statement

Use HAT32 version 1,
`root_powered_triangle_observer_paid_horizon_order.md`, Git blob
`f2d483239ee24e3190f64f56c58f0141c39221b7`. Its parameters are
`d>=1`, `0<sigma<2`, `m>0`, `0<epsilon<=m`, `b>0`, and its Levy measure is

    M_h^b=b h^epsilon int_(-h)^0 (1+u/h)^m (D_u)_*nu du,
    D_u w=(u w,w),       nu(dw)=|w|^(-d-sigma)dw.         (HTK1)

Write K_h^b for its density, and put

    rho=(b h^(1+epsilon))^(1/sigma).

For every pair of multi-indices alpha,beta in the position and velocity
coordinates, respectively, there is a finite constant depending only on
`d,sigma,m,alpha,beta` such that, globally on R^(2d),

    |partial_x^alpha partial_v^beta K_h^b(x,v)|
       <=C_(alpha,beta) (h rho)^(-|alpha|)rho^(-|beta|)
                                                  K_h^b(x,v). (HTK2)

The density is smooth and strictly positive. In particular

    |grad_v log K_h^b| <=C b^(-1/sigma)h^(-(1+epsilon)/sigma),
    |grad_x log K_h^b| <=C b^(-1/sigma)h^(-1-(1+epsilon)/sigma).
                                                               (HTK3)

The mixed-derivative factor in (HTK2) is, explicitly,

    b^(-(|alpha|+|beta|)/sigma)
       h^(-|alpha|-(1+epsilon)(|alpha|+|beta|)/sigma).    (HTK4)

The proof transfers the elementary packet-promotion argument of TKH29 v2,
`research/2026-11-18-morning-continuation/notes/native_tempered_kinetic_horizon.md`,
blob `5ed5d24c8d0f77d25510feb963c16cd8cf63296e`. I read that entire source
and its two complete matching reviews, blobs
`17c1cad65a5eb7cd28a866d6f7479631c8197f5c` and
`ff838e81c9fa62bafcd9774251ddf90a675771b4`. The proof below retains the
full stable tails; no exponential moment of K_h^b is asserted or used.

## 2. Reduction to one fixed normalized law

The change of variables `u=h s` and `w=rho W` sends (HTK1) to

    M_*=int_(-1)^0 (1+s)^m (D_s)_*nu ds.                (HTK5)

Thus K_h^b is the push-forward of K_* by
`(X,V)->(h rho X,rho V)`. It suffices to prove

    |D^ell K_*|<=C_ell K_*                            (HTK6)

for every fixed derivative order. This fixed shape depends on d,sigma,m,
but not on b,h,epsilon. The deterministic scaling then proves (HTK2).

## 3. Two separated slope packets dominated by the true Levy measure

Choose

    I_1=[-1/4,-1/8],       I_2=[-3/4,-5/8].

The shape weight in (HTK5) is at least `4^(-m)` on both intervals.
Let r_j=2^(-j), j>=0, and let

    q(W)=c_d exp[-2 sqrt(1+|W|^2)]

be a normalized even probability density on R^d. It is strictly positive,
has finite moments of every order, and satisfies
`|D^ell q|<=C_ell q` for each fixed ell. For a small fixed delta>0 use,
independently in each interval, the finite packet Levy measures

    1_(I_l)(s) delta r_j^(-sigma) r_j^(-d)
                                      q(w/r_j)dw ds.  (HTK7)

Their sum is dominated by (HTK5) in slope/mark coordinates. Indeed

    sum_(j>=0) r_j^(-d-sigma)q(w/r_j)
                                     <=C|w|^(-d-sigma) (HTK8)

at every w!=0. For |w|<=1, split where `2^j|w|` first exceeds one:
the first part is a geometric sum and the second an exponentially
decreasing sum. For |w|>1 the exponential sum is bounded by an
exponentially decaying function, hence also by the stable power on the
right. Taking `C delta<=4^(-m)` proves domination.

Subtracting the packet sum leaves a nonnegative genuine Levy measure.
Its entire law is kept as an independent convolution factor. In
particular the original outer stable tails have not been removed.

The count N_(j,l) of packet j,l is Poisson of mean
`lambda_(j,l)=delta |I_l|2^(j sigma)`. All counts are independent.
Conditional on the counts, packet marks are independent with density
`r_j^(-d)q(./r_j)` and independent uniform slopes in I_l.
The sum of conditional second moments over all packets is finite almost
surely, because its expectation is bounded by

    C sum_(j>=0) 2^(-j(2-sigma))<infinity.

Symmetry gives zero conditional means. Thus the conditionally centered
infinite packet sum is well defined, along with the independent
remainder. There is no finite-activity replacement of the observer.

## 4. Conditional full-dimensional smoothing and count promotion

Let J be the first j for which both N_(j,1),N_(j,2) are positive.
It is finite almost surely: the probability that one of the two bins
at level j is empty is at most `2 exp(-c2^(j sigma))`.

Conditional on a count array with J=j, distinguish one mark from each
of its two nonempty level-j bins. For their slopes s1 in I1, s2 in I2,
the phase sum is the invertible linear image

    (w1,w2)->(s1 w1+s2 w2,w1+w2).                     (HTK9)

The inverse matrix is uniformly bounded since the intervals are
separated. The two-mark image density is everywhere positive, and its
derivatives of order ell are bounded in absolute value by
`C_ell 2^(j ell)` times itself. Convolving the remaining independent
marks and remainder, and averaging the distinguished slopes, preserves
that estimate. Let f_n be this conditional probability density for the
count array n. In particular

    f_n(z+e)>=exp(-C2^j|e|)f_n(z).                    (HTK10)

All these statements may be obtained first with finitely many other
packets and then passed through their conditionally convergent sum;
the distinguished two-mark density supplies the same uniform bounds.

Let F_j be the unnormalized density contribution from J=j. For j>=1,
promote an array with J=j by inserting one mark in each empty bin at
level j-1. At least one and at most two bins are empty. Earlier levels
are unchanged, so the promoted array has J=j-1. Keeping all other counts
fixed, the new Poisson probability divided by the old one is the product
of the corresponding means. For all sufficiently large j it is at
least `c2^(j sigma)`.

The new conditional density is f_n convolved with at most two added
marks. Each added phase displacement has size at most `C2^(-j)` with
fixed positive probability. Hence (HTK10) makes the new density at least
a fixed positive multiple of f_n, pointwise. A promoted pair of counts
has at most three preimages, corresponding to its possible previously
empty bins. Integrating these finite-bin comparisons over all other
counts yields

    F_j(z)<=C2^(-j sigma)F_(j-1)(z)                    (HTK11)

for every sufficiently large j. This comparison does not condition on
an infinite count array having positive probability.

Iterating (HTK11), for every fixed integer ell>=0, gives

    sum_(j>=0)2^(j ell) F_j(z)<=C_ell sum_j F_j(z)
                                             =C_ell K_*(z). (HTK12)

The products of the factors `C2^(-j sigma)` decay quadratically in the
exponent j, so every fixed derivative weight is summable. The preceding
conditional derivative bounds and (HTK12) prove (HTK6).

For completeness these densities have ordinary representatives. The
two distinguished marks bound f_n and every derivative by
`C_ell2^(j(2d+ell))`. Also
`P(J=j)<=2 exp(-c2^((j-1)sigma))` for j>=1. Thus the sum over j and
all its fixed derivatives converge uniformly, giving a smooth K_*.
The contribution from J=0 is strictly positive everywhere; its mass is
positive and its distinguished density is positive. Therefore K_*>0
everywhere, and the relative derivative assertions hold pointwise.

## 5. Translation comparison and full stable-mark generator bounds

The first derivative estimate integrates to the global comparison

    exp[-C(|dx|/(h rho)+|dv|/rho)]
      <=K_h^b(z+(dx,dv))/K_h^b(z)
      <=exp[C(|dx|/(h rho)+|dv|/rho)].                  (HTK13)

It is a density-ratio bound, not an exponential tail estimate. Every
positive convolution with an arbitrary finite positive prior inherits
it and the same relative derivative bounds.

For a slope s, `D_s w=(s w,w)`. The derivative frame `s grad_x+grad_v`
has score bound at most

    C rho^(-1)(1+|s|/h).                              (HTK14)

The L1 norm of the centered second difference of K_h^b is at most

    C min(|w|^2 rho^(-2)(1+|s|/h)^2,1).

For the small range use the second derivative estimate and translation
in L1; for the full exterior range use the probability mass of the
three translated terms. Radial integration gives the full-tail bound

    int ||delta_(D_s w)^2 K_h^b||_1 nu(dw)
       <=C rho^(-sigma)(1+|s|/h)^sigma
       =C [b h^(1+epsilon)]^(-1)(1+|s|/h)^sigma.       (HTK15)

In particular physical vertical marks s=0 and all observer slopes
|s|<=h have finite full generator action at each positive age, with
the explicit fine-age singularity retained. This bound justifies
positive-floor marked convolution calculations against arbitrary
finite source measures; it is not uniform as h decreases to zero.

## 6. Half-amplitude splitting and the exact reverse score factors

At fixed h, linearity of the Levy measure in b gives the genuine
convolution semigroup in amplitude, in particular

    K_h^b=K_h^(b/2)*K_h^(b/2).                          (HTK16)

The half-amplitude density has natural scale
`rho_half=2^(-1/sigma)rho`. Hence its velocity score is at most
`C2^(1/sigma)rho^(-1)`, its position score at most
`C2^(1/sigma)(h rho)^(-1)`, and every higher derivative has the explicit
additional factor `2^((|alpha|+|beta|)/sigma)` from (HTK2).

Let mu be a finite positive measure and let c be one fixed Hilbert-valued
latent feature obeying the coefficient-cone assumptions of RPI32,
`root_global_coefficient_jensen_gap.md`, blob
`a78d0ff5da41a1e8a4c3ff2fc4fd29ce95cea5c3`. Define

    f_b=mu*K_h^b,       q_b=(c mu)*K_h^b,
    B_b=q_b/f_b,        V_b(h)=int ||q_b||^2 f_b^(p-2),
    1<p<=3/2.

The finite measure and the positive-age L1-to-Linfinity observer bound
make these power integrals finite. Applying RPI32 with the exact split
(HTK16) now gives, without an external heat-kernel premise,

    int f_b^p ||grad_v B_b||^2
       <=C b^(-2/sigma)h^(-2(1+epsilon)/sigma)
                                [V_(b/2)(h)-V_b(h)],  (HTK17)

and

    int f_b^p ||grad_x B_b||^2
       <=C b^(-2/sigma)h^(-2-2(1+epsilon)/sigma)
                                [V_(b/2)(h)-V_b(h)].  (HTK18)

For the oblique derivative `s grad_x+grad_v`, multiply the first scale
factor by `(1+|s|/h)^2`. Constants include the fixed coefficient bounds
and the harmless half-amplitude factor. The prior and feature must stay
the same in the two potentials; no differentiated physical coefficient
or mark-weight change is hidden in these formulas.

## 7. What this supplies and what it does not

HAT32 has exact horizon/amplitude convolution order and positive
transport payment of its true age generator. HTK32 adds the relative
derivative input needed for its marked weak calculations and for the
RPI32 half-amplitude reverse score estimate. All are statements about
the specified independent observer.

The new scale is `rho=(b h^(1+epsilon))^(1/sigma)`. Its inverse powers
in (HTK15), (HTK17), and (HTK18) are actual costs, and its altered scale
must also be kept at native fine and coarse faces. These estimates do
not sum the arbitrary same-mark coefficient diagonal, pay a changing
feature measure, or decide the signed native Brier covariance current.
No original-law phase density or unrestricted Holder conclusion follows
from the observer's smoothness.
