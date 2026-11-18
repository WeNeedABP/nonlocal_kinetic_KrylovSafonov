# Endpoint-direction generator growth for the full kinetic stable kernel

Date: 2026-11-18 UTC. Author: /root, developing the endpoint-coarea
observation of /root/alternative.
Identifier: EGM31, version 1.
Status: complete auxiliary proof; independent audit requested.
This is a kernel estimate obstruction, not a target counterexample.

## 1. Precise statement

Fix 0<sigma<2 and a>0. In one position and one velocity dimension
let K_r be the full kinetic stable observer with characteristic function

    Khat_r(xi,eta)
       =exp(-a c_sigma integral_0^r |s xi+eta|^sigma ds).

Thus K_r is the law density of (integral_0^r s dL_s,L_r), where
L has symmetric Levy measure a |w|^(-1-sigma)dw. Write D=(1,1) and

    L_D f(y)=(1/2) integral
       [f(y+D w)+f(y-D w)-2f(y)] |w|^(-1-sigma)dw.

There are fixed constants c,C,n_0>0 such that

    K_1(y)<=C(1+|y|)^(-2-sigma),                         (EGM1)
    L_D K_1(n,n)>=c n^(-1-sigma),       n>=n_0,           (EGM2)
    [L_D K_1/K_1](n,n)>=c n,            n>=n_0.           (EGM3)

In particular neither a global relative absolute generator bound
|L_D K_1|<=C K_1 nor a global relative absolute age derivative bound
|partial_r K_r|<=C K_r/r can hold. Indeed the exact age derivative
at r=1 is a L_D K_1.

The spatial relative derivative bounds used by FSO31 remain valid.
There is no inconsistency: an incoming large mark from the kernel
core is the cause of (EGM2).

The only inherited non-elementary kernel input used below is FSO31 v3,
`886f185b8dce8a461e410146edb7e2fae466f03c`: K_1 is continuous and
strictly positive, and its relative first and second spatial
derivatives are globally bounded. The polynomial upper bound is
proved directly here, without importing isotropic stable estimates.

## 2. The two-dimensional Levy density

The map (s,w)->(s w,w), 0<s<1, has Jacobian absolute value |w|.
Consequently the Levy measure of the two-dimensional vector at age
one has the actual Lebesgue density

    l(x,v)=a |v|^(-2-sigma) 1_{0<x/v<1}.                 (EGM4)

It is symmetric under (x,v)->(-x,-v). Since |v| and |(x,v)| are
comparable on this cone,

    0<=l(y)<=C |y|^(-2-sigma).

This full two-dimensional density statement is particular to one
position and one velocity dimension. It is not asserted for arbitrary
dimension, where the instantaneous time/mark parameter count differs.

Split this Levy measure at |y|=1. Its large part has finite mass
lambda_b>0 and a probability density j satisfying

    j(y)<=C w(y),          w(y)=(1+|y|)^(-2-sigma).       (EGM5)

Its small part is a symmetric bounded-jump Levy law, with characteristic
function exp(-Psi_s). The full characteristic exponent obeys

    Psi_full(xi,eta)=a c_sigma integral_0^1 |s xi+eta|^sigma ds
                    >=c |(xi,eta)|^sigma.

For the last inequality, the integral is positive on every nonzero
vector, is continuous on the unit circle, and is homogeneous of degree
sigma. Removing the finite large-jump part changes this real exponent
by a bounded amount. Hence

    exp(-Psi_s(zeta))<=C exp(-c |zeta|^sigma).             (EGM6)

The small-jump exponent is smooth. Its first derivative has at most
linear growth, using |sin(zeta.y)|<=|zeta||y| and the finite second
moment of the truncated Levy measure. Every derivative of order at
least two is bounded, since integral_(|y|<=1)|y|^k l(y)dy is finite for
k>=2>sigma. Therefore each derivative of exp(-Psi_s) is a polynomially
bounded factor times the right side of (EGM6). This characteristic
function is Schwartz, and Fourier inversion gives a nonnegative
Schwartz probability density k_s.

## 3. Compound Poisson convolution preserves the upper power tail

The integrable weight w in (EGM5) satisfies

    w*w<=C_w w.                                         (EGM7)

For example, split a convolution integral into |z|>=|y|/2 and
|y-z|>=|y|/2, which cover the whole domain. On each piece one of
the two factors is at most C w(y), and the other is integrable.

Thus j^{*m}<=C^m C_w^(m-1)w for every m>=1. Summing its compound
Poisson series with weights exp(-lambda_b)lambda_b^m/m! yields
a finite multiple of w for the non-atomic large-jump component.
The atom at zero is retained separately.

Finally k_s*w<=C w. One direct bound uses

    (1+|y|)<= (1+|y-z|)(1+|z|)

and the finite (2+sigma)-moment of the Schwartz density k_s.
Also k_s<=C w. Convolving the whole compound Poisson law, including
its atom, with k_s proves (EGM1).

Every part of this argument is an upper bound for the full actual
kernel. It neither drops large jumps from the final law nor claims
that a one-jump approximation is an equality.

## 4. Negative paired curvature is controlled, but incoming gain is larger

FSO's relative derivative bounds imply, along D,

    |partial_D log K_1(y)|<=C,
    |partial_D^2 K_1(y)|<=C K_1(y).

For |w|<=1, Taylor's integral formula and the first bound along the
intervening segment give

    |K_1(y+D w)+K_1(y-D w)-2K_1(y)|
                                         <=C w^2 K_1(y).

For |w|>1, nonnegativity alone gives the negative-part bound 2K_1(y).
Therefore, with delta_D,w^2 denoting the paired increment,

    integral [delta_D,w^2 K_1(y)]^- |w|^(-1-sigma)dw
                                               <=C K_1(y). (EGM8)

Now take y_n=(n,n). Strict positivity and continuity give an epsilon>0
and m_0>0 such that K_1(D u)>=m_0 for |u|<=epsilon. If
w is in [n-epsilon,n+epsilon], then y_n-Dw lies in this fixed
core segment. By (EGM1), K_1(y_n) tends to zero, and hence for all
large n,

    delta_D,w^2 K_1(y_n)
       >=K_1(y_n-Dw)-2K_1(y_n)>=m_0/2.

The positive-part integral over this literal mark interval is at
least c n^(-1-sigma). Combining it with (EGM8) and (EGM1),

    L_D K_1(y_n)
       >=c n^(-1-sigma)-C n^(-2-sigma)
       >=c' n^(-1-sigma).

This proves (EGM2). Dividing by the positive kernel and using its
UPPER bound (EGM1) proves (EGM3). No lower asymptotic for
K_1(n,n) is needed.

## 5. Consequence for the current research gate

A compact-point prior already produces a translated K_r. Therefore
a global estimate for posterior population variation based on
|A_i|/P_i<=C/r cannot be imported from an isotropic stable kernel
analogy, even for this constant-coefficient observer. The endpoint
direction is special: the current mark can jump directly from
(n,n) back to the kernel core, while the age-integrated kinetic
Levy law has the additional time-to-space Jacobian in (EGM4).

This does not invalidate RWT/NUT/UAS/OES. Those arguments use compact
population lower bounds together with honest integrated generator
tails or matching-tag quotient cancellation, not the false global
relative generator bound. Nor does this lemma decide the sign of
the complete covariance/production current, where positive physical
production can compensate a large kernel gain.

It rules out one precise shortcut for the common unnoised log-odds
material test. Any replacement must retain its actual weighted
variation or establish a different integrated estimate. The original
classical Holder problem remains open.

