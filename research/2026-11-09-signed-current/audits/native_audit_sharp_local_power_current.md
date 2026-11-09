# Independent audit: sharp local power clock with the full negative term

Date: 2026-11-09 UTC. Auditor: native_regularization.
Source: notes/sharp_local_power_clock_with_full_negative_collision.md.
Audited blob: **e1532a3a30cdd79af7c3f6ce0c28b0b6e7a379af**.
Verdict: **NO_GAP_FOUND in the stated local/frozen scope**.

The source was read completely. The coefficient-selected posterior,
paired current, two small-parameter limits, and finite Euclidean
approximation were independently reconstructed.

## 1. Common row and paired equality

Spatial Haar is independent of all latent velocities and copy noise,
so after the genuine joint kinetic copy it remains independent Haar;
the observed velocity density is exactly that copy's stable marginal.
This is not a replacement of the joint copy for arbitrary spatial
priors.

The physical coefficient is one smooth function of the incoming
velocity. Its values on the three latent atoms give the exact
coefficient measures q_i P_i. Subtraction of A0 leaves both residual
rates strictly positive. In the homogeneous entropy perspective
P phi(P1/P), its first derivative in color i is exactly
phi(u)+(i-u)phi'(u). This yields LPC8 with all physical negative
terms included.

The stable marginal ratio R is positive, even and continuous.
R(a)/R(0) tends to infinity as a tends to infinity. Therefore the
mark w_* can be chosen at a finite value before either small
parameter, and both even receiver odds are exactly r times the
incoming odds. The two receiving posteriors equal the residual-
coefficient selected posterior beta. The receiving cross-entropy
gap consequently vanishes at BOTH paired receivers, rather than
being discarded.

## 2. Exact asymptotics and a joint-limit check

Using beta-u=U(eta1-eta0)/a_u and
U_beta/U=eta0 eta1/a_u^2 reconstructs LPC10. Sending the minority
weight to zero gives eta0[1+p(r-1)-r^p]. Its p derivative at zero
is eta0[r-1-log r]>0.

For clarity, the uniform neighborhood statement can be checked
jointly in the two small parameters. At a receiver let k denote
the EXACT odds ratio R(v+w)/R(v), put
d_k=1+(k-1)u and H_k=k/d_k^2. Then the receiver posterior is
u_k=ku/d_k. An exact normalized expression for the paired current is
\[
\frac{J_p}{p P U^p}
=a_u\frac{1-\operatorname{av}_\pm H_{k_\pm}^p}{p}
 +(\eta_1-\eta_0)(1-2u)
 -\operatorname{av}_\pm
 H_{k_\pm}^p(\eta_1/k_\pm-\eta_0)
                [1-(k_\pm+1)u].
\]
Here av is the equal-weight average over the two receivers.
This follows by simplifying
(1-2u_k)(eta1 u-a_u u_k)/U_k.

On a compact positive interval of odds ratios, this formula
extends continuously to (p,u)=(0,0), because
(1-H^p)/p tends uniformly to -log H. Its limit is exactly LPC13.
Thus the neighborhood can indeed use fixed p_0 and epsilon_0,
not merely an epsilon choice depending on p. This checks the
potentially delicate interchange behind LPC14.

The strict positive lower bound is local in outputs and in a
finite mark interval away from zero. It is a statement about
the positive part there. No sign of the remaining full mark
integral is inferred.

## 3. Finite Euclidean approximation

For the broad spatial density f_R, multiplying the output density
at x=0 by R leaves the bounded factor f(-y_x/R) inside the genuine
joint-copy convolution. Dominated convergence gives f(0) times
the stable velocity marginal, at all velocities needed by the
paired current. The coefficient measures retain their exact
values because the original latent velocity atoms have not moved.

Positive limiting densities make posterior ratios continuous.
The current is homogeneous in the incoming colored densities,
so R J_(p,R) converges to f(0)J_p for each fixed p,epsilon.
Choosing a sufficiently large finite R preserves strict local
positivity; continuity then gives an open Euclidean output/mark
neighborhood. The source explicitly allows that spatial scale
to depend on the desired approximation and the small parameters.

## Scope

The audit verifies sharp local order p while retaining the full
strict negative residual collision. It does not verify or claim
a positive ENTIRE signed mark integral, a physical-time strip
obstruction, a native common-field construction, or a true
first-product-source example. Those premises remain additional.

