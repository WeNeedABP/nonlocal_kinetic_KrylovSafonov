# Independent audit of the coefficient-bit Gaussian identities

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Target: BCV27 version 1,
`../notes/alternative_centered_coefficient_bit_and_semiconvex_score_identity.md`,
frozen blob `26a80737e803e717c29fc3b48f445d21c3d0dee7`.

**Finding: NO_GAP_FOUND within the exact auxiliary scope stated.**

I read the complete note and reconstructed all nonlinear heat,
physical-current, and weighted-divergence identities. The distinction
between the fixed directional heat derivative and a full kinetic
covariance derivative remains essential; the note retains it.

## 1. The literal coefficient bit and its risk

The randomized latent bit with probability a_lat/(2b) is legitimate
when b>Lambda/2. Its observation densities are the positive mixtures
PA/(2b) and P(2b-A)/(2b). Conditional Bayes gives the two stated
posteriors. The explained risk is

    Cov(I,J|Y)^2/Var(J|Y)=C^2/[A(2b-A)],

so BCV5 is an exact homogeneous law-of-total-variance identity.
There is no change to the physical row, original I, or underlying
prior. Conditional Cauchy--Schwarz and the bounded-label variance
bound give C^2<=U(A-lambda)(Lambda-A). For b>=Lambda,
the ratio of the right-hand coefficient to A(2b-A) is at most
Lambda/b, proving BCV6 and its retained coarse-risk fraction.

## 2. Nonlinear heat differentiation

Every linear posterior h obeys h_tau=h''+2g h'. Applying this
to E[I a_lat|Y] and subtracting u A gives

    C_tau=C''+2g C'+2u'A'.

For F(C,A)=C^2/D, D=b^2-(A-b)^2 and a=A-b, the Hessian terms are

    F_CC=2/D,
    F_CA=4a C/D^2,
    F_AA=2C^2/D^2+8a^2 C^2/D^3.

Thus their gradient quadratic is exactly
(2/D)[C'+2a C A'/D]^2+2C^2(A')^2/D^2.
The covariance source contributes -4C u'A'/D to -Psi_tau.
Completing the remaining scalar square proves BCV7, including
its negative -2(u')^2 term. Alternatively BCV5 and the two
positive-channel Brier heat identities give BCV8 with the same
sign. Positivity of Psi does not imply monotone heat decay.

## 3. Physical Brier cancellation and the score identity

From C=U Delta,

    U(Delta'+Delta g)=C'+Cg-Delta(1-2u)u',
    [uA_0+(1-u)A_1]-Delta(1-2u)=A.

Substitution into the previously audited full Brier current gives
BCV9 exactly. The total coefficient A in its negative square is
correct; it is not the reverse-weighted coefficient left over
from a partial expansion.

For the scalar score, expand the square and integrate
int P g (C^2)' by parts. Its g^2 contribution cancels the
explicit square term and leaves

    int P(C'+Cg)^2=int P(C')^2-int P C^2 g'.

Gaussian-mixture semiconvexity then gives BCV11. The heat formula
for int P C^2 retains -4int P C u'A', proving BCV12. No claim
that this cross term vanishes is made.

For each matrix row in BCV13, integrate one weighted divergence
in D_j and then the resulting second derivative in D_k. The two
terms containing g_k D_j C_ik cancel. The remaining terms are
precisely the permuted gradient product and the restricted
Hessian of log P shown in BCV13. The elementary permutation
Cauchy bound and D^2 log P>=-kappa Id give BCV14. No positive
definiteness of the permuted gradient product is needed.

## 4. Positive coefficient mixture

The density n=PA is the Gaussian smoothing of the positive
measure a_lat dmu. It satisfies the same directional Gaussian
semiconvexity lower bound. Its posterior r=E[I a_lat|Y]/A
obeys the linear-posterior heat equation with score
g_n=g+A'/A. Hence d=r-u obeys

    d_tau=d''+2g_n d'+2(A'/A)u'.

Differentiation of int n d^2 yields BCV16. Rewriting
C'+Cg=A(d'+d g_n) gives BCV17. Expanding r'=u'+d' in
BCV18 recovers the complete physical current exactly:
the coefficient-gradient terms cancel while -2int P C g u'
remains. The positive-mixture Hardy identity BCV19 is the
same scalar integration by parts with density n. It does not
authorize forgetting BCV16's source term.

## 5. Legality and the unclosed interfaces

The bounded labels and the denominator lower bounds at fixed b
control every rational coefficient in these derivatives. At a
positive Gaussian covariance, posterior derivatives are bounded
in the required integrated norms by Gaussian noise moments.
Finite spatial cutoffs can therefore be removed using weighted
Cauchy--Schwarz and their vanishing derivative bounds, with no
latent spatial or velocity moment assumption. The formulas are
fixed-prior auxiliary identities, not an assertion of physical
coefficient differentiability.

The original field's fine face from GGF pays the endpoint size
of these bounded-coefficient potentials. A scalar coefficient
bit does not automatically provide the all-direction matrix
potential, and a sign-indefinite directional heat derivative
cannot be replaced by a full-rank kinetic covariance derivative
using a Loewner comparison. The density score in BCV18, extra
covariance directions, and complete killed/source current remain
explicitly unresolved. No unrestricted target theorem follows
from this audit.
