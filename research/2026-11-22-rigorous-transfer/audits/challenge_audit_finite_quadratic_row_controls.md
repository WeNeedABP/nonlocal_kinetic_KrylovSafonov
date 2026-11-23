# Independent audit of finite-quadratic row controls

Date: 22 November 2026. Auditor: `/root/proof_challenge`.
Reviewed identifier: **FQC35**.

Source: `notes/communication_unscaled_height_under_finite_quadratic_row_controls.md`,
exact Git blob `2dd4190c1ce6916b2e2e69a64be80140bc3004f2`.

**Verdict: NO_GAP_FOUND under the stated existence, true-exit,
integrability and uniform Xi_* premises for the actual changed law.**
The estimates retain an unscaled p-height moment and the complete
original exponential jump energy on that changed law. They do not
prove spatial communication or identify the changed law with the
original one. No repair was requested.

## 1. Scalar maximization, including deletion

After dividing FQ4 by a^p and setting u=b/a, the expression is

    (q+theta)u^p-qp u-q(1-p)-theta.

When q+theta>0, differentiating gives
`u=(1+theta/q)^(1/(1-p))`; substitution gives FQ3.
When q+theta<=0, its derivative is strictly negative for u>0,
so the supremum over u>=0 is attained at zero. This is exactly
the positive-part branch in FQ3. Thus the estimate is valid also
for -1<=theta<-(1-eta), including theta=-1.

Taking u=1 shows Psi>=0. At theta=0 its value and first derivative
vanish, and its second derivative is finite and positive. Continuity
on the rest of a bounded interval [-1,M] proves Psi<=C theta^2.
No false lower restriction theta>=-q is needed.

## 2. The actual generator and its small-mark convention

The theorem uses the uncompensated correction
`integral theta(phi'-phi)K`. At a fixed classical stage a finite
quadratic small-mark rate makes this correction absolutely integrable
near zero, because

    integral_(|w|<=1) |theta| |w| K
      <=(integral theta^2 K)^(1/2)
         (integral_(|w|<=1)|w|^2 K)^(1/2)<infinity.

The second factor is finite for sigma<2. In a compensated formulation,
the corresponding first-moment drift is part of this same generator
and cannot be removed. The note states this requirement explicitly.

Existence of an actual law with these characteristics is a premise.
The proof does not extract such a law from unproved convergence, and
the likelihood remark is not used in the estimates. Full large-mark
integrability and the native subcritical growth assumption remain
necessary for the unbounded height field.

## 3. Stopped source and original Bregman deficit

The original chain identity gives

    G H^p=pH^(p-1)GF-D<=pA-D,

since H>=1. Integrating the scalar control inequality supplies at
most qD+Xi H^p from the changed row, leaving exactly

    G_theta H^p<=pA-eta D+Xi H^p.

This verifies FQ6, with D evaluated in the original complete row at
the actual changed sources.

For y(t)=E H_stopped^p, the live moment is at most y(t), because
true exit values are nonnegative and remain frozen. Stopped Dynkin
therefore gives

    y(t)+eta E integral_0^(t wedge exit)D
       <=m+pAt+Xi_* integral_0^t y(s)ds.

Let phi solve phi'=pA+Xi_*phi, phi(0)=m. Gronwall gives y<=phi.
Substituting this into the entire right side gives phi(t), not an
additional exponential factor. Since
`phi(t)<=exp(Xi_*T)(m+pAT)`, both FQ7 and FQ8 follow.
The true exit term is dropped only after this estimate.

The fixed-stage localization and subsequent Fatou passage for the
nonnegative deficit are consistent with the stated order. No
uniform classical derivative bound is being assumed.

## 4. Power deficit to full exponential jump energy

After division by a^p, FQ9 is equivalent to

    p u+2(1-p)u^(p/2)>=(2-p)u^p.

Weighted arithmetic--geometric mean with weights
p/(2-p) and 2(1-p)/(2-p) proves this exact inequality. Its asymmetric
Bregman orientation is unchanged.

For f(z)=exp(-z^(2/p)/2),

    |f'(z)|^2=p^(-2) z^(4/p-2) exp(-z^(2/p)).

With r=z^(2/p), this is p^(-2) r^(2-p) exp(-r),
whose maximum occurs at r=2-p. Hence the stated L_p^2 is correct.

Now
`G_alpha=exp(alpha/2) f((alpha H)^(p/2))`.
The Lipschitz inequality and FQ9 give FQ10, with exp(alpha)<=e
for alpha<=1. Integrating over every original mark and then using
FQ8 proves FQ11 exactly. In particular the receiving energy has not
been replaced by the changed-row energy or truncated at a favorable
mark range.

FQ12 is Markov's inequality applied to the true stopped p-moment.
On a compact with alpha F<=M_*, the elementary inequality
`alpha F<=M_*^(1-p)alpha^p H^p` gives the additional near-bit
fidelity bound. The constants depend on the fixed p<1 as stated.

## 5. Large-tail deletion

For theta=-1 on |w|>L the quadratic rate is finite, and the scalar
price is Psi(-1) times that tail rate. The separate first-moment
calculation is also correct:

    G_(<=L)F=GF-integral_(|w|>L)(F'-F)K
             <=A+q_LF,

using F'>=0. True stopped Gronwall yields the stated first moment.
Deleting the symmetric tail preserves increment evenness of the
remaining actual row; in the symmetric compensated convention
its velocity drift is zero. The truncation is not described as
a constant-coefficient replacement.

## 6. Exact limitation

A finite quadratic change can be paid by this source ledger, but
an order-one change on every sufficiently small stable mark generally
has infinite quadratic rate. The result therefore does not replace
an arbitrary original row by a reference row. Nor does control of
moments and jump energy supply overlap of the actual-calendar-time
spatial marginals. That additional geometric or trace statement
remains the required next step.

