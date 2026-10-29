# A Hilbert-window example with persistent radial oscillation and infinitely many rough bands

Date: 2026-10-28. Author: `/root/row_budget`.
Status: exact coefficient-class example; written check, separate audit requested.
It is not an irregular solution or a counterexample to the exact target.
Its role is to check what the HSH hypothesis adds and what it does not imply.

## HBE1. Construction

Fix d>=1, s in (0,1), and 0<lambda<Lambda. Put

    a0=(lambda+Lambda)/2, epsilon=(Lambda-lambda)/8,
    S=|S^(d-1)|, R=a0+epsilon, B=epsilon^2 S.

Let r_0,r_1,r_2,... be independent mean-zero Rademacher functions on
a phase cube C compactly contained in B1 times B1, with normalized
Lebesgue measure. For example use successive binary digits of one
rescaled coordinate of C; assign values in {-1,1} on dyadic exceptions.
Extend all r_n by zero outside C. The coefficient below is time independent.

Let c(q)=1 on each [m,m+1/2), and c(q)=-1 on [m+1/2,m+1), m integer.
Then c has period one, mean zero on every interval with integer endpoints
of length one, and c^2=1 almost everywhere.

Choose an integer G>L_*(d,s,lambda,Lambda,R,B)+1, where L_* is any
sufficient HSH length. Let

    E_n=[-nG,-nG+1), n>=1,
    k(z,w)=a0+epsilon r_0(z)c(log|w|)
             +epsilon sum_(n>=1) r_n(z)1_(E_n)(log|w|). (HBE1.1)

The bands are disjoint, so the sum has at most one nonzero term at any
increment. The multiplier is measurable and increment-even. Its values
lie in [a0-2epsilon,a0+2epsilon], a subinterval of [lambda,Lambda].

## HBE2. HSH applies with a fixed two-dimensional baseline

The baseline h=a0+epsilon r_0(z)c(log|w|) has factors

    b(z)=(sqrt(a0),sqrt(epsilon)r_0(z)),
    c_H(w)=(sqrt(a0),sqrt(epsilon)c(log|w|)).

Their norms are at most sqrt(R). The remainder equals the final band
sum in HBE1.1. A logarithmic window of length L_* can intersect at most
one band because the open distance between adjacent bands is G-1>L_*.
Thus every row has squared remainder integral at most epsilon^2 S=B
on such a window. HSH's hypothesis holds, uniformly over the arbitrary
Rademacher base dependence. Its theorem therefore gives a structural
Holder estimate for every classical solution with this coefficient.

The choice of G uses only an existential sufficient length; the example
does not supply or assume a numerical value for that length.

## HBE3. No bounded Hilbert plus global square-Dini representation

The SAME coefficient has no representation

    k(z,w)=<B(z),C(w)>_H+e(z,w),
    ||B||<=M_B<infinity, ||C||<=M_C<infinity,
    esssup_z integral_(|w|<1)|e(z,w)|^2 dmu_log<infinity. (HBE3.1)

This remains true if the factors and remainder depend on physical time,
with finite uniform bounds, by fixing one good time and applying the
argument below. The H space may be any real separable Hilbert space.

Average C over the n-th full radial band using normalized logarithmic
measure and call the vector C_n. Its norm is at most M_C. Define

    u_n=integral_C r_n(z)B(z)dz_normalized,
    e_n=(1/S) integral_C integral_(log|w| in E_n)
                                  r_n(z)e(z,w)dmu_log dz_normalized.

Pairing the band-average identity with r_n gives

    epsilon=<u_n,C_n>+e_n.                             (HBE3.2)

The constant a0 and r_0 term vanish by Rademacher orthogonality; the
n-th band term contributes epsilon. This calculation does not require
the mean-zero property of c, though that property also makes its radial
band average vanish.

Hilbert-valued Bessel gives

    sum_n ||u_n||^2<=integral_C ||B(z)||^2 dz_normalized<=M_B^2.

Hence the sequence <u_n,C_n> is square summable. Jensen on each normalized
phase-band product and disjointness of the bands give

    sum_n |e_n|^2
       <=(1/S) integral_C integral_(|w|<1)|e(z,w)|^2
                                      dmu_log dz_normalized<infinity.

The right side of HBE3.2 is therefore an ell2 sequence, while its left
side is the fixed positive epsilon for every n. This contradiction
proves the claim. In particular the total sparse residual budget cannot
be absorbed into some different bounded Hilbert factor by merely
changing the representation.

## HBE4. Persistent radial variance and the deterministic-baseline obstruction

At any base inside C, r_0 is either plus or minus one. On each complete
unit period not intersecting a rough band, k=a0+epsilon r_0 c(q).
For any angular reference A(theta), integration over that full period
gives

    integral_m^(m+1) |k(exp(q)theta)-A(theta)|^2 dq
                        =epsilon^2+(a0-A(theta))^2>=epsilon^2.

A long logarithmic interval of length L contains at least
(1-1/G)L-O(1) complete unit periods disjoint from the rough bands.
Consequently its OPTIMIZED radial variance around any angular reference
is at least

    epsilon^2 S [(1-1/G)L-O(1)].                       (HBE4.1)

Thus the example does not have one finite radial-variance budget uniform
as L tends to infinity. This is a precise asymptotic comparison with RWV;
it does not claim failure of RWV at its particular unknown finite threshold
for every possible choice of its budget parameter.

Similarly, for any deterministic increment baseline a(w), averaging the
squared difference over C gives, on every increment outside band endpoints,

    integral_C |k(z,w)-a(w)|^2 dz_normalized
       =(a0-a(w))^2+epsilon^2 c(log|w|)^2
          +epsilon^2 sum_n 1_(E_n)(log|w|)
       >=epsilon^2.

Integration over a length-L log window shows that the supremum over rows
of its square error is at least epsilon^2 S L. This applies even if
the deterministic baseline is separately chosen for that window. Thus
the bounded Hilbert baseline carries a persistent radial/base interaction
that cannot be replaced by uniformly bounded deterministic-baseline
window error as L grows.

## HBE5. Exact interpretation

The example satisfies HSH at fixed R,B and sufficiently separated bands,
has infinitely many full-amplitude arbitrary base-dependent bands, lies
outside every bounded-Hilbert-plus-global-square-Dini class, and has
linearly growing optimized radial variance. These are coefficient facts.
They do not prove any irregularity; HSH instead supplies regularity for
the stated class. No numerical relationship among the existential length
thresholds in HSH, RSH and RWV is inferred.
