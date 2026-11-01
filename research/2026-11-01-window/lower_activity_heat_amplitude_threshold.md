# Exact static threshold for ODG gain versus a Gaussian amplitude factor

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: elementary calibration of two proved auxiliary constants. This
is NOT an actual two-time entropy comparison and gives no new Holder
range by itself.

Let alpha=sigma/2 in (0,1), and let ODG's coefficient be

    lambda_alpha(c)=E[(G_c |.|^alpha)(Z)^2]/E|Z|^(2alpha),
    delta_alpha(c)=lambda_alpha(c)^(-1)-1,
    Z standard normal, c>0.

Suppose an actual proposed edge (if separately identified) costs an
amplitude factor (1+c)^p, p>0. The strict numerical condition would be

    delta_alpha(c)>(1+c)^p-1,
    equivalently lambda_alpha(c)(1+c)^p<1.           (HAT1)

For alpha>1/2 there exists SOME c>0 satisfying HAT1 if and only if

    p<alpha(1-alpha)/(2alpha-1).                     (HAT2)

For 0<alpha<=1/2, HAT1 holds for all sufficiently small positive c,
for every fixed finite p. In particular, if the amplitude theorem
permits every exponent p>1, the possible range of this specific
coefficient mechanism is exactly

    alpha<(sqrt(5)-1)/2,
    sigma<sqrt(5)-1.                                (HAT3)

The endpoint is excluded. Optimizing a non-small c cannot improve
HAT3 within this same estimator/amplitude-factor comparison.

Proof. Expand phi(z)=|z|^alpha in orthonormal Gaussian Hermite
polynomials, phi=sum_n a_n H_n. Mehler's identity for standard normal
variables of correlation rho gives

    E[phi(Z1)phi(Z2)]=sum_n a_n^2 rho^n.

Only even n occur, all coefficients in this sum are nonnegative, and
sum a_n^2=E|Z|^(2alpha). In ODG's three-Gaussian representation the
two variables have variance 1+c and correlation (1+c)^(-1).
Consequently, putting b_n=a_n^2/E|Z|^(2alpha),

    lambda_alpha(c)=sum_n b_n (1+c)^(alpha-n),
    b_n>=0, sum_n b_n=1.                             (HAT4)

Let r=log(1+c). The product in the equivalent inequality HAT1 is the positive
exponential mixture

    f_p(r)=sum_n b_n exp((alpha+p-n)r), f_p(0)=1.

It is convex, indeed log-convex, on r>=0. When alpha>1/2, Gaussian
Sobolev Parseval and phi'=alpha sign(z)|z|^(alpha-1) give

    sum_n n b_n
       =E|phi'(Z)|^2/E|phi(Z)|^2
       =alpha^2/(2alpha-1).

The normal moment recurrence was used in the last equality. Hence

    f_p'(0)=alpha+p-alpha^2/(2alpha-1)
            =p-alpha(1-alpha)/(2alpha-1).             (HAT5)

If this derivative is negative, HAT1 holds for small r>0. If it is
nonnegative, convexity gives f_p(r)>=1 for every r>=0. At equality
it is strictly greater for r>0 because the Hermite mixture is not
supported at one degree. This proves the if-and-only-if assertion.

For alpha<=1/2, phi is not in Gaussian H1: its weak derivative has
infinite squared norm near zero. Thus sum n b_n=infinity. The finite
positive-degree part of the derivative cannot offset the diverging
negative tail, giving f_p'(0+)=-infinity. Equivalently, truncate the
Hermite series, use monotone convergence of its weighted degree sum,
and then pass in the positive exponential mixture. Therefore f_p(r)<1
for all sufficiently small r>0. Finally solving the inequality in
HAT2 with some p>1 gives alpha^2+alpha-1<0, namely HAT3.

This calculation does not identify an actual costly edge with the
factor (1+c)^p. GHC/RCI still distinguish current vertical deletion
from terminal tilted heat, and their Gaussian correction must not be
counted twice. HAT only says exactly when THESE scalar constants could
absorb one another if that separate same-law interface were proved.
