# Scoped independent audit of the joint gray Schur reserve

Date: 22 November 2026. Auditor: /root/contact_envelope.
Reviewed source: root_quantitative_joint_gray_schur_reserve.md,
QSR35, exact **126221d7b37b9f8ff7032c9d3781e06b94688892**.
Verdict: **NO_GAP_FOUND in the stated finite-convexity,
constant-floor and corresponding passive-noise scope.**

I read the complete original d472de0b and expanded revision
589bde46, then inspected the final physical-direction clarification.
The source preserves the constant-floor height tangent, the actual
source prior and the full original-material limitation.

## 1. Hessian and finite Bregman remainder

Differentiating the loss gives the height block
diag(u+Rg_0,v+Rg_1)-(r/2)11^T, mixed column (-u,v), and decision
entry u+v, exactly as displayed. The ratio strip gives
(r/2)(xi_0+xi_1)^2<=E sum g_i xi_i^2. Weighted Cauchy--Schwarz uses

    u^2/g_0+v^2/g_1<=E(u+v).

Young with coefficient (1-kappa)(R-E) leaves the height reserve
kappa(R-E) and exactly c_R in Q2. The additional diag(u,v)
block is nonnegative and may be dropped. The example kappa=1/2,
R>=5E indeed gives c_R>=1/2.

The segment lies in the convex admissible domain. Integral Taylor
expansion converts the height part into the exact exponential
Bregman remainder B_i, with no missing factor. It converts the
decision part into the displayed D_dec on the SAME joint segment.
The source now explicitly assumes c_R>0 when treating both
reserves as nonnegative. The algebraic Hessian bound itself does
not need that positivity.

## 2. Constant-floor decision cancellation and full stable marks

For K(y-Az), translating the actual receiving source by e_w changes
the output variable by A e_w. The old-decision height/decision
finite difference in section 4 therefore has the correct orientation.
At each output y, its linear decision coefficient averages to

    exp(theta)a_0-exp(-theta)a_1=0.

The decision increment depends only on y,w, so this cancellation
is exact under a CONSTANT mark coefficient. It is not valid after
inserting a source-dependent row in that coefficient.

The full stable extension is correctly justified through the
Gaussian backprojections of bounded exp(plus/minus theta). It does
not assume globally bounded derivatives of theta for an arbitrary
finite prior. The fixed-classical caps and these backprojections
give a bounded paired O(|w|^2) core and bounded tail for the raw test
minus its averaged height tangent. After exact cancellation on each
finite annulus, monotone exhaustion of the two positive reserves
gives their full integrability and the full inequality. This is
valid for every 0<sigma<2 and every finite source prior under the
stated bounded classical cap hypotheses.

The tangent is beta times the dimensionless-height derivative
paired with the physical height increment. Its row remains the
constant floor. Neither the original kinetic material derivative
nor the original rough kernel has been replaced.

## 3. The passive comparison and its extra hypothesis

The additional GLOBAL range-width B of EACH height coordinate is
essential and correctly stated separately. It holds for original
caps and their common time-only buffer, but not for every pair
satisfying only the ratio strip. On the joint segment it gives
g_i(s)>=ell g_i(source). Applying this inside the same integral
Taylor expression yields exactly D_dec>=ell B_dec.

For a probability law S of translations, concavity and translation
invariance give N(a^S)>=N(a). Testing the new variational minimum
with the OLD theta gives the upper bound Q8. The displayed
pointwise bracket is nonnegative, since theta(y) minimizes the
old output cost. Its old-prior average equals B_dec by the same
Euler cancellation. For the infinitesimal paired translation this
is precisely the corresponding passive collision current.

Q8 is an entropy identity for arbitrary S. The final clarification
correctly restricts any attribution to the PHYSICAL stable-floor
reserve to the corresponding supplied translation directions.
A full-phase Gaussian addition cannot be funded merely by naming
a single velocity-direction floor. The actual calendar/mixture
construction and covariance-copy comparison remain separate.

## 4. Scope and provenance

This result supplies a quantitative positive reserve before any
source-dependent constraint repair. It does not make the variable-row
linear decision term vanish, control a negative-part-selected current,
or remove the original material subtraction. The NDS diagnostic
therefore remains compatible with every displayed inequality.

I authored JCL and contributed the backprojection/annular-limit
justification and the physical-direction qualification during this
review. I independently reconstructed the new Hessian constants and
finite passive comparison; this is not independent-origin verification
of every antecedent. No relative clock or target closure is inferred.

The audit was saved through the GitHub blob API during the observed
execution-environment outage. No local write or branch update is claimed.
