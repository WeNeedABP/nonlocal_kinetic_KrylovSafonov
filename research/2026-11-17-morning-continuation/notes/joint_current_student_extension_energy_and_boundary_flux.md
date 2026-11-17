# Student extension energy, affine-risk concavity, and the actual boundary flux

Date: 2026-11-17 UTC. Author: /root/joint_current.
Identifier: **SEE27**, version 1.
Status: complete auxiliary observation theorem; independent audit requested.
The native communication gate and exact Hölder target remain unresolved.

At one unchanged physical prior, the Student observation kernel solves a
weighted harmonic extension equation. The optimized affine risk solves
the corresponding equation with an EXACT negative predictor-energy
source. Its global square-function budget has finite, identified endpoints.
The zero-noise weighted normal derivative can nevertheless be positive
or infinite; no reflecting boundary condition is supplied by the identity.

## 1. Fixed-prior assumptions and definitions

Let (X,V,G) have one probability law, where X is in R^d, V in R^m,

    E|V|^2<infinity,       EG^2<infinity,

and the unconditional affine Gram matrix of phi(V)=(1,V) is positive
definite. A singular unconditional Gram can instead be reduced to its
fixed nondegenerate feature span; no statement below needs a varying
rank convention. In the native application these are the same actual
ordinary variables and field/bit used by ZAF. The physical law, G and
all original records are fixed during the noise differentiation.

Fix b=d+beta with beta>0 and observe Y=X+epsilon Z, where

    k_epsilon(r)=c_(d,b) epsilon^beta
                              (epsilon^2+|r|^2)^(-b/2)

is the normalized Student density and Z is independent of the physical
law. At every epsilon>0 let

    F_epsilon(y,v)=theta_epsilon(y) dot phi(v)

be the conditional L2 affine predictor of G, with e=G-F_epsilon(Y,V),

    R(epsilon)=E e^2,
    EpsilonEnergy(epsilon)
       =E[|partial_epsilon F_epsilon(Y,V)|^2
                              +|grad_y F_epsilon(Y,V)|^2].       (SEE1)

The derivative partial_epsilon is at fixed output y and feature v.
It is not a derivative of a sampled path Y=X+epsilon Z.

The density k_epsilon is strictly positive. Thus every posterior law
is equivalent to the physical prior, and its affine Gram is positive
definite. Its conditional second moments are finite at every output
because the kernel is bounded for fixed epsilon. This defines the
predictor without assuming any spatial density of X.

## 2. Exact weighted extension equation

The normalized kernel obeys, pointwise for epsilon>0,

    [partial_epsilon^2+(1-beta)epsilon^(-1)partial_epsilon
                                      +Delta_y] k_epsilon=0.     (SEE2)

This can be checked directly. With q=epsilon^2+|y-X|^2,

    k_epsilon'/k_epsilon=beta/epsilon-b epsilon/q,
    k_epsilon''/k_epsilon
       =beta(beta-1)/epsilon^2-b(2beta+1)/q
                                      +b(b+2)epsilon^2/q^2,
    Delta_y k_epsilon/k_epsilon
       =-bd/q+b(b+2)|y-X|^2/q^2.

The epsilon^(-2) terms cancel after adding the weighted first
derivative. The remaining terms cancel since b=d+beta.

For the optimized affine risk the resulting identity is

    BOX:
    R''(epsilon)+(1-beta)epsilon^(-1)R'(epsilon)
                         =-2 EpsilonEnergy(epsilon).             (SEE3)

### 2.1 Complete optimizer calculation

At a fixed output define the UNnormalized moment densities

    M(y)=E[phi phi^T k_epsilon(y-X)],
    c(y)=E[G phi k_epsilon(y-X)],
    h(y)=E[G^2 k_epsilon(y-X)],
    theta=M^(-1)c.

Then R=int[h-c^T M^(-1)c]dy. Differentiation gives

    R'=int[h'-2theta^T c'+theta^T M'theta]dy,

    R''=int[h''-2theta^T c''+theta^T M''theta]dy
                                  -2 int (theta')^T M theta' dy. (SEE4)

The last square is essential. It follows from
M theta'=c'-M'theta; it is not an assumption that the optimizer
stays fixed when epsilon changes.

Applying SEE2 to each moment density gives

    R''+(1-beta)epsilon^(-1)R'
       =-int E[e(y,V)^2 Delta_y k_epsilon(y-X)]dy
                                     -2E|partial_epsilon F|^2.

Twice integrating by parts in y yields

    int E[e^2 Delta_y k_epsilon]dy
       =2E|grad_y F|^2-2E[e Delta_y F]
       =2E|grad_y F|^2.                              (SEE5)

The last expectation is zero by the conditional affine normal
equations, since Delta_y F is affine in V at every output. This
proves SEE3 with both negative squares and the stated signs.

### 2.2 Legality and removal of spatial cutoffs

All first and second parameter/output derivatives of the kernel,
divided by the kernel, are bounded by C/epsilon and C/epsilon^2
on a fixed positive epsilon interval. Consequently

    partial_j F=Pi_aff,y[e partial_j log k_epsilon],
    partial_epsilon F=Pi_aff,y[e partial_epsilon log k_epsilon]

give global derivative bounds in L2 by the projection contraction.
Second derivatives obey the same C/epsilon^2 bound in the conditional
affine norm: differentiate M theta'=c'-M'theta once more and use
|M'|<=C epsilon^(-1)M as quadratic forms. The first-derivative
bound pays the resulting M'theta' term. In particular all displayed
integrals are finite at every fixed epsilon>0, and the second-
derivative products are integrable by Cauchy--Schwarz.

One can first work on a compact output ball, where the continuous
positive Gram has a positive smallest eigenvalue. Smooth cutoffs
then remove the spatial boundary in SEE5: their derivatives are
O(1/L) and O(1/L^2), and the terms are dominated by the finite
integrals of e^2, |grad F|^2, and the kernel-relative derivatives.
Conditional normal equations remove the interior e Delta F term.
The same bounded-score perturbation argument as SSC27 justifies
the parameter envelopes in equivalent L2 norms. No derivative of
the physical row or a density of X is used.

## 3. Concavity, monotonicity, and the endpoints

Put r=epsilon^beta and mathscrR(r)=R(r^(1/beta)). Then

    beta^2 epsilon^(2beta-2) mathscrR''(r)
                              =-2 EpsilonEnergy(epsilon)<=0.     (SEE6)

Thus the assertion supplied directly by SEE3 is concavity in
epsilon^beta. Monotonicity is a separate consequence: 0<=R<=EG^2
on the WHOLE positive scale axis, so a negative derivative of the
concave function mathscrR would force it below zero at large r.
Therefore R is nondecreasing. Both finite limits R_0 and R_infinity
exist. They have the following exact interpretations.

### 3.1 The zero-noise endpoint

Define

    R_X=inf_(a,b) E|G-a(X)-b(X) dot V|^2,             (SEE7)

where measurable coefficient functions are permitted and the loss
is finite. Then

    R_0=R_X.                                        (SEE8)

For the lower bound, condition any noisy affine predictor on (X,V).
Since the noise is independent, its conditional mean still has the
form a_tilde(X)+b_tilde(X) dot V. Conditional Jensen gives R>=R_X.

For the upper bound, choose an approximately minimizing X-affine
predictor with finite loss. Common truncation of its coefficient
vector (and then of X) gives bounded compactly supported measurable
coefficients, while the resulting predictor converges in L2: the
truncation multiplies the WHOLE affine predictor by one indicator.
Approximate those coefficients by bounded continuous compactly
supported functions in the finite weighted spatial measure

    E[(1+|V|^2) 1_(X in dx)].

For each such continuous coefficient pair, replacing X by
X+epsilon Z converges in the required L2 norm by bounded convergence
and the integrable bound C(1+|V|^2). Using it as a noisy candidate
and then removing the approximation proves limsup R<=R_X.
This is a fixed-law endpoint statement, not a uniform native rate.

### 3.2 The infinite-noise endpoint

Let

    R_V=inf_(a in R,b in R^m) E|G-a-b dot V|^2.       (SEE9)

Then

    R_infinity=R_V.                                 (SEE10)

Here is a direct proof that does not assume bounded X or V. Rescale
the observed coordinate to Y/epsilon; this leaves the predictor
class unchanged. Its moment densities become

    M_epsilon(y)=E[phi phi^T k_1(y-X/epsilon)],
    c_epsilon(y)=E[G phi k_1(y-X/epsilon)],
    h_epsilon(y)=E[G^2 k_1(y-X/epsilon)].

The bounded kernel and the given second moments give pointwise
dominated convergence to k_1(y) times the corresponding
UNconditional moments. The global affine Gram is positive definite,
so c_epsilon^T M_epsilon^(-1)c_epsilon converges pointwise to
k_1(y)c_0^T M_0^(-1)c_0. It is bounded by h_epsilon(y).
Moreover h_epsilon converges in L1 to k_1(y)EG^2: its pointwise
limit has the same integral EG^2, so the elementary nonnegative
Scheffe argument applies. Generalized dominated convergence
(or Fatou for the explained density and its complement in h)
therefore passes its integral to the limit. This proves SEE10.

## 4. Global energy budget and the separate boundary flux

For a bounded increasing concave mathscrR with the finite endpoints
above, r mathscrR'(r) tends to zero both at zero and at infinity.
At zero use r mathscrR'(r)<=mathscrR(r)-mathscrR(0). At infinity use
r mathscrR'(r)<=2[mathscrR(r)-mathscrR(r/2)]. Hence

    epsilon R'(epsilon) ->0 at both endpoints.       (SEE11)

Multiply SEE3 by epsilon, integrate over a finite interval, then
use SEE11 and monotone convergence. The exact square-function
identity is

    BOX:
    int_0^infinity epsilon EpsilonEnergy(epsilon) d epsilon
                     =(beta/2)(R_V-R_X).             (SEE12)

In particular the spatial-gradient part alone has this finite upper
budget. For a bounded binary target the right side is at most beta/8.
No fourth moment or zero-noise covariance floor is needed for this
observation theorem.

The WEIGHTED normal derivative is different from epsilon R'. Put

    q(epsilon)=epsilon^(1-beta)R'(epsilon).

It is nonnegative and nonincreasing, with q(infinity)=0. SEE3 gives

    q(epsilon)=2 int_epsilon^infinity
                        u^(1-beta)EpsilonEnergy(u)du.             (SEE13)

Its zero-noise limit can be finite positive or infinite. Tonelli
also gives the exact representation

    R(epsilon)-R_X
       =(2/beta)[ int_0^epsilon u EpsilonEnergy(u)du
              +epsilon^beta int_epsilon^infinity
                              u^(1-beta)EpsilonEnergy(u)du ].     (SEE14)

Thus the finite SEE12 budget does NOT establish a zero normal flux
at epsilon=0. A boundary comparison that needs that condition must
prove it separately.

## 5. Genuine product-edge calibration of a nonzero normal flux

Take d=1, beta=1, hence the Cauchy observation kernel
k_epsilon(x)=epsilon/[pi(epsilon^2+x^2)]. Give the two positions
X=+a and X=-a equal masses, where a>0, and let I be their original
bit. Let the common velocity receiver be independent, centered,
with positive finite covariance. Its affine slope is zero at every
output, so the risk is the scalar Brier risk.

The exact integral in SSC14 evaluates to

    R(epsilon)=epsilon/[4 sqrt(a^2+epsilon^2)].       (SEE15)

Consequently R_X=0, R_V=1/4, but

    q(0)=lim_(epsilon->0) R'(epsilon)=1/(4a)>0.       (SEE16)

This is a genuine original product-birth observation example. It
does not assert an evolved native counterexample. It does prove
that a zero weighted normal derivative is not a generic consequence
of finite moments, binary labels, a product receiver, concavity,
or the complete Student extension energy identity.

## 6. Exact pressure interface and its boundary limitation

At a native fixed physical time use SSC's projected pressure

    P= int m tr(H Sigma^(-1)H^T),
    H=E[e A tensor A|Y],

whenever it is finite. Its actual transport current satisfies

    |T|<=2 sqrt(P E|grad_y F|^2)
        <=sqrt{2 P[-R''-(1-beta)epsilon^(-1)R']}.    (SEE17)

For every delta>0, Young therefore gives

    |T|<=delta[-R''-(1-beta)epsilon^(-1)R']
                                             +P/(2delta).        (SEE18)

This is a weighted-extension version of the inherited Gaussian
heat/pressure geometry, with the complete Student boundary behavior
now specified. Insert it in ZAF's full physical ledger only at the
SAME prior, field and observation. The original physical feature
work and any external source remain. Turning the result into a
comparison in physical time and epsilon still requires both noise
boundaries; SEE16 prohibits inserting a reflecting zero-noise
boundary condition by assumption.

The exact original problem is not resolved by SEE12 or SEE18.

## Sources and provenance

- SSC27 v1, joint_current_student_scale_and_projected_pressure.md,
  7f2a7d1cf6e1cb03c7d0df73693e9423e7c9ed90: the same Student law,
  score projection, projected pressure and moving-noise conventions.
- ARS26 v2, 1d6a1b228045c2575974a15936762c43e79e1c7d, and its
  HPG26 antecedent 3fb9425f337c5384ea615b9d7ca9849f0522181e:
  inherited Gaussian heat/Fisher and pressure-Cauchy geometry.
- ZAF26 v2, d2c5c15fb8a85feff665ae64adb598835bb55ad9:
  actual ordinary affine physical ledger and exact source.

The weighted Student kernel equation and all endpoint/energy claims
needed here are proved directly above; no external extension theorem
is being imported. The author derived the second-parameter envelope
and the parent requested the separate monotonicity and endpoint checks.
No novelty or formal-verification claim is made.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
