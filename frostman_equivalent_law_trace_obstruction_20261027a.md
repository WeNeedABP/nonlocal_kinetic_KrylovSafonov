# Uniform Frostman bounds still do not transfer an exact label through equivalent laws

Date: 2026-10-27. Author: `/root/final_geometry`.
Status: complete elementary measure-theoretic obstruction; separate review
requested. It strengthens FLO's static example by retaining a UNIFORM positive
Frostman exponent. It is not an actual kinetic process or a target counterexample.

The new ATF deduction gives positive spatial Frostman exponents at almost every
time, while FRF gives overlap after a shrinking Gaussian observation under
changing reset laws. This example shows that a fixed visible Borel label,
equivalent laws, a power-law reference noisy-label trace, and uniform Frostman
bounds are still compatible with failure of that trace along changing laws.
Actual kinetic characteristics would have to provide an additional argument.

## FET1. Two separated Cantor tail alphabets

Let

    C_0={sum_(j>=1) a_j16^(-j): a_j in {0,1}},
    C_1=C_0+2/15.

Thus C_1 has base16 tail digits in {2,3}; C_0 lies in[0,1/15] and C_1 in
[2/15,3/15]. Give each its fair independent-digit probability nu_i. Each
measure has the elementary Frostman bound

    nu_i(B_r(y))<=C r^delta,       delta=log(2)/log(16)=1/4,
    0<r<=1.                                                (FET1.1)

Indeed level-m cylinders have mass2^(-m), length at most16^(-m)/15,
and pairwise gaps at least a fixed multiple of16^(-m). A radius between
16^(-m-1) and16^(-m) meets only a fixed number of such cylinders. This gives
(FET1.1), including radii between exact generation scales.

For n>=1 put a_n=16^(-n), epsilon_n=a_n^2. Let U_n be uniform on the grid
{k a_n:k=0,...,16^n-1}, let I be fair binary, and, conditionally on I=i,
let Z_i have law nu_i independently of U_n. Define the level-n position

    X_n=U_n+epsilon_n Z_i.                                 (FET1.2)

All these positions lie in[0,1]. Define the fixed Borel color sets

    E_i=union_(n>=1) union_(0<=k<16^n) [k a_n+epsilon_n C_i]. (FET1.3)

They are countable unions of compact sets and each is dense in[0,1].
They are disjoint: every member of E_0 has base16 digits eventually in
{0,1}, whereas every member of E_1 has them eventually in{2,3}. Ambiguous
terminating expansions cause no exception, since the alternate all15 tail
belongs to neither of these eventual alphabets. Hence the single Borel
function chi=1_(E_1) correctly reads I in every level-n experiment.

For later use, the opposite-color finite cores with n<=M are separated by
at least

    dist(E_0^(M),E_1^(M))>=16^(-2M)/15.                     (FET1.4)

After the first2M digits, either core has the form integer*16^(-2M)
plus16^(-2M)C_i. The tail difference C_0-C_1 lies in[-3/15,-1/15],
whose distance from every integer is at least1/15. This proves (FET1.4).

## FET2. Uniform Frostman estimates survive every level and mixture

Write mu_(i,n) for the conditional law in (FET1.2). If r<epsilon_n, a ball
meets at most a fixed number of grid cells, so

    mu_(i,n)(B_r)<=C a_n (r/epsilon_n)^delta
                        =C a_n^(1-2delta) r^delta<=C r^delta.

For epsilon_n<=r<a_n the bound C a_n is at most C r^delta, since
r^delta>=a_n^(2delta)>=a_n. For r>=a_n the ball meets at most
C(r/a_n+1) cells and therefore has mass at most C r<=C r^delta.
Thus every conditional mu_(i,n), and every mixture of them, obeys ONE
common bound

    mu(B_r)<=C r^(1/4).                                     (FET2.1)

This is uniform in n and in the color. The color sets themselves have
Hausdorff dimension exactly1/4, by the cylinder bound and their countable
union representation. There are no atoms hidden in this construction.

## FET3. One fixed equivalent-law reference has a power noisy trace

Let N be independent of the fair I with P(N=n)=2^(-n), and conditional on
N=n use (FET1.2). Denote its position by X. Then I=chi(X) almost surely,
and both conditional position laws have full support on[0,1]. Let G be
an independent standard Gaussian and set

    R_P(r)=E_P Var(I | X+rG).

The nearest finite-core classifier is correct if N<=M and the Gaussian
displacement is less than one third of (FET1.4). Therefore

    R_P(r)<=2^(-M)+C r16^(2M).                              (FET3.1)

The bound uses the classifier's error to bound the optimal squared-error
Bayes risk; the Gaussian tail is paid by its first absolute moment.
Choose M equal to the integer part of
log_16(1/r)/(2+1/4), and adjust constants for the remaining r. Then

    R_P(r)<=C r^(1/9),          0<r<=1.                     (FET3.2)

Hence the fixed reference has a power zero-noise trace, stronger than a
reciprocal logarithmic trace, while also satisfying the uniform Frostman
restriction in FET2.

## FET4. Equivalent laws lose the label at shrinking observation scales

Let P_n=P(. | N=n), let eta_n=2^(-n), and define

    Q_n=(1-eta_n)P_n+eta_n P.

These laws are equivalent to P and preserve the same fair tag probabilities.
Their densities are

    dQ_n/dP=eta_n+(1-eta_n)2^n 1_(N=n),                   (FET4.1)

bounded above separately for each n and strictly positive. The upper bounds
are not uniform. The fixed identity I=chi(X) still holds under EVERY Q_n,
and all their conditional position laws retain the SAME Frostman constant
in (FET2.1).

Couple U_n with an independent uniform U on[0,1] by rounding down to the
grid. Then |U-U_n|<=a_n, and |X_n-U|<=2a_n. Consequently the tagged law
under P_n, after Gaussian convolution at width r, is within L1 distance
C a_n/r of the independent tagged law (I,U+rG). The latter has binary
Bayes risk exactly1/4. The map ab/(a+b) is Lipschitz in the sum norm, so
for any fixed0<kappa<1 and r_n=a_n^kappa,

    |E_Qn Var(I | X+r_n G)-1/4|
                    <=C a_n^(1-kappa)+C eta_n ->0.        (FET4.2)

The ordinary tagged laws also converge weakly to a fair independent tag
times Uniform[0,1]. Yet their zero-noise risks are all zero. Thus even a
shrinking observation scale can destroy the exact label while all the
uniform Frostman constraints remain intact.

## FET5. Exact limitation of this diagnostic

This example does not have kinetic trajectories, stable characteristics,
or genuine reset marks. Its role is to reject a purely measure-theoretic
closure of FRF using ATF/Frostman information and the reference trace alone.
In particular it does not show that the actual same-kernel kinetic laws can
implement these color codes. That implementation is exactly what a target-
closing argument must still exclude. Uniform integrability or stronger
law-specific information could prevent the example; neither is supplied
by the stated Frostman and equivalence properties.
