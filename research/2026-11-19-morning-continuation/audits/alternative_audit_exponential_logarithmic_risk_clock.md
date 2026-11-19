# Independent audit of the exponential observer's true risk clock

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.

Candidate: ERK32 version 1,
`../notes/native_exponential_observer_logarithmic_risk_clock.md`,
exact Git blob `223869adf863fdf10c981bca93d44ca80ecd050d`.

Verdict: **NO_GAP_FOUND**. The complete candidate was read. Its ETO
observer source was independently audited at the exact cited bytes
in `alternative_audit_exponential_causal_observer_endpoint.md`,
`6638bdd6c7b40d26703aa4b88d61ba2a2dcb997c`; the complete STC
source was reread for that audit. The full ZDH and BCT sources were
read at the versions stated in ERK. The estimate is a true
optimized-risk upper clock, not a completed native contradiction.

## 1. Exact endpoint and physical scaling

For convolution by K, integrating the transported input derivative
by parts gives `[v.grad_x,K*]F=int(v-v').grad_x K(z-z')F(z')dz'`.
At m=0 the actual positive causal slope and age generators coincide.
Thus the genuine vertical birth satisfies
`B_hK_h=partial_hK_h-z_v.grad_(z_x)K_h`, with the stated minus
sign. This is not an independent choice of a comparison generator.

Differentiating the exact kinetic dilation produces the divergence
term `-d(1+2/sigma)` and the two Euler derivatives with coefficients
`1+1/sigma` and `1/sigma`. Multiplication by h cancels the physical
shear scale: `h z_v.grad_(z_x)` becomes
`xi_v.grad_(xi_x)`. Consequently ERK3 has every factor and sign
correct, including the common radial scale c. The bounded full
normalized score yields ERK4.

The resulting right side is L1 because the observer has a genuine
exponential norm moment. The full paired endpoint generator is
also L1: at zero use the L1 second derivative and `sigma<2`; in
the outer region use the finite endpoint jump rate and translation
invariance of the L1 norm. Thus the kernel identity is the true
full-mark action, not only a formal expression against tests.
The restriction m=0 is explicit and essential to this particular
identity; no extra amplitude term is silently bounded.

## 2. Joint output weight and entropy estimate

The joint measure Lambda in ERK has mass S and normalized noise
law exactly p, irrespective of the original priors. Its actual
decision-weighted submeasure W has mass E and satisfies W<=Lambda.
The Brier identity gives `E<=S/4`. In particular the true optimizer
is used once, and all physical sources and receiving fibers remain.

For E>0, Jensen under the probability W/E and domination by Lambda
give directly

    eta E^(-1) integral |xi|dW
       <= log[E^(-1) integral exp(eta|xi|)dW]
       <= log(M_eta S/E).

This is ERK6. The alternative beta-factorization proof in the note
has the same sign and treats zero beta sets correctly. If E=0,
W is the zero measure and the conclusion is its continuous limit.
No density or regularity of a source prior is required.

Moving the even endpoint's kernel action into the convolution is
justified by the preceding full L1 bound and finite source mass.
Integrating ERK4 against W and using ERK6 proves ERK7, including
its absolute value. Nonnegativity of the unpadded optimized
endpoint is a separate valid fact and is not needed for the bound.

## 3. Native mass and padding are retained correctly

For ZDH's nonnegative complementary original fields,
`F_0+F_1>=s_alpha` implies
`exp(-kappa F_0)+exp(-kappa F_1)<=1+exp(-kappa s_alpha)`.
Integrating against a probability or live subprobability gives
the stated structural total mass bound, independent of the
testing parameter theta. This uses the actual ODP/ZDH law.

With an externally padded optimizer, the real decision-weighted
mass is at most the total padded risk. The clock
`x[1+log(C S_*/x)]` is increasing on the relevant risk interval
after the declared enlargement of C. Its negative bound can
therefore be expressed with the total risk. This does not delete
the additional padding/reference endpoint or source currents;
ERK explicitly retains them. The real-source identity is not
misidentified as the total padded identity.

## 4. Nonlinear current and exact comparison

The full physical logarithmic kernel clock is available for
sigma>1 by ETO. The actual-row reserve is nonnegative, and m=0
has no own-amplitude term. Combining those facts with the endpoint
bound yields ERK8 after enlarging one fixed logarithm constant.
No epsilon fraction of the native receiving capacity has been
borrowed or counted a second time.

On a justified debt-free diagonal, writing `L=log(K_*/E)` gives
`L'<=c_src+Gamma L/(H-t)`. The exact integrating factor is
`(H-t)^Gamma`; its derivative cancels the second term. Integration
therefore gives

    L(t)<= (H/h)^Gamma L(0)
       +c_src[H^(Gamma+1)/h^Gamma-h]/(Gamma+1).

This verifies ERK9 and the additive physical-source contribution.
Positive regularization or the usual Osgood comparison yields the
same conclusion for its integrated form and excludes a first zero
at a positive age. Finite-stage exit and padding terms have to be
paid before using this debt-free expression, as stated.

The resulting lower floor is of stretched-exponential order in
inverse age. The previously established fixed-power fine estimates
do not contradict it. No favorable size of Gamma, no varying-
parameter fine-face compatibility, and no source/capacity
correlation are asserted. The unrestricted target and the
sigma<=1 endpoint regime remain open.
