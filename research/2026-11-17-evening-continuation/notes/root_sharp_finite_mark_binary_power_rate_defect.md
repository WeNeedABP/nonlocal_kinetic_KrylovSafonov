# The exact finite-mark rate defect for degree-one binary powers

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **RBD28**, version 1.
Status: complete proposed auxiliary finite-channel theorem; independent
review requested. It concerns the full receiving current, not a killed
current, and does not resolve the original Holder target.

## 1. Positive two-color arrays and the full current

Fix 0<p<=1/2 and positive integrable arrays P_0,P_1 on R^n. Write

    P=P_0+P_1, u=P_1/P,
    R(P_0,P_1)=P[u(1-u)]^p, E=int R,
    R_i=R[(1-2p)/P+p/P_i].                            (RBD1)

The function R is concave and homogeneous of degree one: it is the
perspective of the concave function [u(1-u)]^p. Its first variations
R_i are nonnegative and sum_i P_i R_i=R.

Let N_i=A_i P_i with lambda<=A_i<=Lambda. For a fixed translation h,
the complete oriented current is

    J_h^+=sum_i int R_i(y)[N_i(y-h)-N_i(y)]dy.         (RBD2)

No receiving mass has been removed. The even current is the average
of the two orientations. The theorem also applies to a common
mass-preserving Markov receiving kernel in place of translation, by
the same integration argument.

The integrals are ordinary when the first variations are bounded,
as under the fixed symmetric ratio regularization used in GFC28.
Otherwise the incoming terms can be treated as nonnegative extended
integrals; the sender integral is at most Lambda E. For Gaussian
observations GFC28 supplies the more precise finite-shift integrability
argument. This note does not subtract two infinite quantities.

Concavity and Euler's identity imply, at every positive receiving
vector P(y) and sending vector N(z),

    sum_i R_i(P(y))N_i(z) >= R(N_0(z),N_1(z)).         (RBD3)

Integrating the receiver and then the sender gives

    J_h^+ >= -int D_p(P,A),
    D_p(P,A)=sum_i R_i(P)A_iP_i-R(A_0P_0,A_1P_1).    (RBD4)

The deficit is nonnegative by the same tangent inequality. No
Gaussian property, spatial regularity, or coefficient derivative
was needed in this step.

## 2. Exact least scalar mismatch constant

Set Abar=(1-u)A_0+u A_1. Direct substitution gives

    D_p/R=(1-2p)Abar+p(A_0+A_1)
                         -(A_0A_1)^p Abar^(1-2p).    (RBD5)

For fixed A_0,A_1, this is a convex function of Abar on their
closed intervening interval. Indeed 1-2p lies in [0,1], and its
power with a minus sign is convex. Consequently its maximum is
at one of the two endpoints. Suppose A<=B denote the smaller
and larger rates. The endpoint values are

    d_small=(1-p)A+pB-A^(1-p)B^p,
    d_large=(1-p)B+pA-B^(1-p)A^p.                    (RBD6)

For 0<p<=1/2, d_large>=d_small. To verify this put k=B/A>=1.
Their difference divided by A is

    f(k)=(1-2p)(k-1)-k^(1-p)+k^p.

We have f(1)=f'(1)=0 and

    f''(k)=p(1-p)k^(p-2)[k^(1-2p)-1]>=0.

Thus f>=0. Moreover d_large increases with B and decreases with A:
its partial derivatives are
(1-p)[1-(A/B)^p] and p[1-(B/A)^(1-p)], respectively.
It follows that

    0<=D_p(P,A)<=c_p(lambda,Lambda) R(P),
    c_p=(1-p)Lambda+p lambda-Lambda^(1-p)lambda^p.     (RBD7)

This is the LEAST uniform constant in the pointwise scalar bound
RBD7: take the dominant color rate Lambda, the other rate lambda,
and let its posterior probability tend to zero. The claim of
sharpness is for this algebraic mismatch bound. It is not a claim
that every current inequality in RBD4 is attained by an actual
Gaussian native law.

Combining RBD4 and RBD7 proves for either orientation and its even
average

    J_h >= -c_p E.                                   (RBD8)

The constant does not depend on h, on dimension, on masses, or on
the spatial variation of the two observed rates.

## 3. Uniform small-power estimate and stable tails

Let k=Lambda/lambda. The elementary inequality exp(x)>=1+x yields

    c_p <= p[Lambda log k-Lambda+lambda]
         =:p c_rate.                                 (RBD9)

This is its exact first-order limit as p tends to zero. In particular
the clock vanishes at equal rates and is quadratic in the relative
contrast near one. At p=1/2, c_p=(sqrt(Lambda)-sqrt(lambda))^2/2.

For an original stable mark measure nu(dw)=|w|^(-d-sigma)dw and a
linear observation displacement h=Lw, take any kappa>0 and b>0.
The full larger-mark current obeys

    int_(|w|>b/kappa) J_(Lw) nu(dw)
      >= -[|S^(d-1)|/sigma] b^(-sigma) kappa^sigma
                                      c_p E.          (RBD10)

Every original receiving gain is retained. For a bounded-history
row q(z,w) in [lambda,Lambda], Gaussian observation gives precisely
N_i=S(q_w mu_i) and A_i=N_i/P_i in this interval; its arbitrary
dependence on the original latent state and mark is harmless here.
The same original colored priors are used throughout.

RBD10 combines with a separately proved small-mark Gaussian bound
having an O(p)|Gamma^(-1/2)Lw|^2 cost to give a full stable O(p)
clock. GFC28 v1 records such a candidate with a retained discrete
reserve and is under its own independent review. RBD does not
identify that reserve with a backward Gaussian Fisher derivative.

## 4. Why killed receivers cannot be silently included

RBD3 uses the incoming gain. If a physical jump is killed and its
literal receiving entropy sink is subtracted, the remaining term
is the sender loss -sum_i R_i N_i. That loss can be of order E,
uniformly as p tends to zero. Equal rates already show the issue:
the complete current has a zero rate-mismatch bound, but removing
all incoming mass gives -lambda E.

Therefore this O(p) tail theorem is not an O(p) version of SGC's
combined large-killed-jump clock. A proposed use must retain the
true sinks separately, or use a different complete source/current
identity. It also does not supply a small-p fine face: rare posterior
mass and positive regularization baselines require their own bounds.

Provenance: the receiver tangent calculation was derived directly
by root during the current window and communicated to product_current
before GFC28 was frozen. The bounded incoming-tilt mechanism has an
inherited BPC antecedent, as GFC28 credits. This note sharpens the
scalar rate constant and explicitly records the killed-current
limitation; it does not claim the general concavity mechanism as new.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
