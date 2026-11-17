# Independent audit of the sharp binary-power rate defect

Date: 2026-11-17 UTC. Reviewer: `/root/material_time`.
Identifier: **ARBD28**.
Verdict: **NO_GAP_FOUND** for the frozen auxiliary theorem and its stated
scope.

Reviewed source in full:

    notes/root_sharp_finite_mark_binary_power_rate_defect.md
    RBD28 version 1
    blob 71dc4b885976bbe939525fba351400f25eae260d.

## 1. Receiver tangent step and integration

For 0<p<=1/2, phi(u)=[u(1-u)]^p is concave: u(1-u) is
nonnegative and concave on [0,1], and r^p is increasing and concave.
Its perspective R(P_0,P_1)=P phi(P_1/P) is therefore concave and
homogeneous of degree one. Its stated derivative follows directly
from R=P^(1-2p)P_0^pP_1^p. Nonnegativity of the first variations
uses 1-2p>=0.

The supporting tangent inequality is
R(N)<=R(P)+grad R(P).(N-P)=grad R(P).N.
This is valid for arbitrary positive source and receiver arrays, with
no spatial relation between them. The incoming term is nonnegative;
the outgoing term is at most Lambda E. Thus the extended-integral
convention is legal and no infinite difference is used.

For a common mass-preserving receiving kernel K(z,dy), integrating
the tangent inequality in y gives R(N(z)) because K(z,R^n)=1.
A translation is the special deterministic kernel. This verifies the
source of RBD4 and also explains why removal of the receiving gain
would invalidate the conclusion.

## 2. Reconstructed sharp maximization

Dividing the scalar deficit by R gives

    (1-2p)Abar+p(A_0+A_1)
                    -(A_0 A_1)^p Abar^(1-2p).

For fixed rates its dependence on Abar is convex, including the
endpoint p=1/2 where it is constant. It suffices to compare the
two dominant-color limits.

Writing B>=A>0 and k=B/A, the difference between the dominant-B
and dominant-A limits divided by A is

    f(k)=(1-2p)(k-1)-k^(1-p)+k^p.

I independently differentiated:

    f(1)=f'(1)=0,
    f''(k)=p(1-p) k^(p-2)[k^(1-2p)-1]>=0.

Thus the dominant larger rate gives the worst endpoint. Its rate
derivatives are exactly

    partial_B d=(1-p)[1-(A/B)^p]>=0,
    partial_A d=p[1-(B/A)^(1-p)]<=0.

The maximum over the rate square is consequently

    c_p=(1-p)Lambda+p lambda-Lambda^(1-p)lambda^p.

For strict positive posterior probabilities the endpoint may only
be approached. Taking the smaller-rate posterior probability to zero
shows that this remains the least uniform scalar constant. The source
correctly limits this sharpness claim to the pointwise algebraic
deficit, not attainment by an arbitrary Gaussian current.

## 3. Small-power asymptotics and full stable tail

With k=Lambda/lambda,

    c_p=p(lambda-Lambda)+Lambda[1-exp(-p log k)]
       <=p[Lambda log k-Lambda+lambda].

The quotient c_p/p has exactly the displayed limit at zero.
At p=1/2 the formula is
(sqrt(Lambda)-sqrt(lambda))^2/2. The bracketed first-order coefficient
is nonnegative, zero at equal rates, and quadratic in k-1 near one.

The stable tail mass is

    int_(|w|>b/kappa) |w|^(-d-sigma)dw
      =|S^(d-1)| b^(-sigma) kappa^sigma/sigma.

Multiplication by the per-mark lower bound proves RBD10. In the
unregularized case the negative part is integrable on this tail, so
the observation-integrated current admits the stated extended limit
even if the positive receiving gains are infinite.

## 4. Actual observation and regularization scope

For a retained latent coefficient q_w in [lambda,Lambda], positivity
of the common Gaussian observation gives
lambda P_i<=S(q_w mu_i)<=Lambda P_i. Thus the actual observed posterior
coefficient A_i lies in the exact required interval. No derivative,
frozen latent coefficient, new law, or replacement receiving mark is
introduced.

The fixed symmetric mixture regularization in GFC28 preserves the
same interval for the mixed arrays. Since the mixtures are fixed
linear maps of the original two colors, their current, multiplied
by the fixed normalization constant, is the current of the regularized
original functional. The finite-first-variation convention is therefore
consistent with the claimed ordinary pairings.

Finally, the killed-receiver limitation is substantive and correct.
At equal rates, deleting every receiving gain leaves -lambda E,
whereas c_p(lambda,lambda)=0. The O(p) rate-mismatch result cannot
silently replace the complete killed-jump clock. No Borel trace,
Gaussian-Fisher identity, or fine-face assertion has been inferred.
