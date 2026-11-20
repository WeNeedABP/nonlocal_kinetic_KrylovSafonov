# Independent audit of stable dyadic Pearson regularisation and mismatch payment

Date: 20 November 2026. Reviewer: `/root/native_challenge`.

Reviewed the COMPLETE SDP34 version 2 source
`notes/mollification_stable_dyadic_pearson_and_potential_mismatch.md`,
exact **43a0b940e5202ef055057cb3d4a0ec0ec0901d2a**. Also read the
COMPLETE SKR28 v2 **d6d1362764f835a282ded962c6af64925e17fe31** and
reopened its primary source, Hou--Zhang,
<https://arxiv.org/html/2410.18614v2>, Theorem 1.1, specifically both
the lower bound (1.13) and every fixed mixed derivative upper bound
(1.14). SFG34 **b715ed6c7c674e64fbdeef3a071d94cff10c7f6d** and
TCM34 **307fc8cd6a3eb7f8a852e707097c9946581b17b1** were read fully.

**Verdict: NO_GAP_FOUND in the stated same-observer auxiliary theorem
and once-paid physical-baseline allocation.** Version 2 explicitly
repairs the possible double-counting reading by reserving lambda_0
before applying SFG to the residual row. The earlier bytes remain
preserved and are not silently covered as an identical ledger.

## 1. Primary source and actual dyadic convolution

For the autonomous isotropic stable amplitude, Hou--Zhang bounds the
density below and each fixed mixed derivative above by the same
positive kinetic profile after scaling. Their quotient gives the
relative derivative bounds used here. This is only a kernel theorem
for the auxiliary constant-amplitude process, not the original rough
physical row.

The shear in D2 has the correct sign: Fourier transforming
K_(h/2)(x+(h/2)v,v) replaces eta by eta-(h/2)xi, giving exactly the
exponent integrated over [h/2,h]. A v derivative of the sheared
kernel adds (h/2) times an x derivative; the extra factor cancels its
additional h^(-1) scale. Thus D3 follows for the complete increment
kernel, including all receiving tails.

Conditional variance on the actual convolution K_h=L_h*K_(h/2)
gives D5 exactly. The quotient gradient is a centered feature times
the relative score. The Hessian is its centered relative Hessian
minus the two symmetric log-density-gradient terms. Relative
derivatives bound both terms by the SAME conditional variance,
proving D6 and D7. Integrating the dyadic difference after h=2u
gives D8, without needing to identify P(0+) with an original density.

## 2. Soft-tail moment and relative observer comparison

The generalized cutoff has potential moment threshold
q<sigma+2L-2. The required M+2 moment, with M=2(d+sigma), is finite
exactly under L>d+sigma/2+2. Thus the stricter cutoff in D10 is real
and sufficient; the earlier exponent 4 is not used in high dimensions.

The even Taylor formula removes the linear term. The full shifted
relative second derivative is bounded by
`C h^(-2/sigma)|w|^2(1+h^(-1/sigma)|w|)^M K_h`.
Scaling w=R u, R=varrho h^(1/sigma), and varrho<=1 bounds its
expectation by C varrho^2 K_h. This proves D12 and both sides of
D13 uniformly for every positive source measure, including singular
ones. The fixed-order extra derivative statement follows by the same
argument with the corresponding primary-source derivative order.

## 3. Exact common-action meaning of the mismatch

At the output of a common velocity kernel, theta is the conditional
mean of the pre-colour pi. Jensen proves D14 on that same output.
The SFG kernel domination Psi_R<=C R^sigma|w|^(-d-sigma) proves D15.

There is a direct exact check: the quadratic entropy's outgoing
concavity gap equals `int mbar(theta-pi)^2`. Its full common-jump
tangent equals `int f(y)P(dw)[pi(y+Dw)-pi(y)]^2`, by expanding its
two first variations pi^2 and (1-pi)^2. The tangent is the finite
entropy gain plus this gap, and the finite gain is nonnegative.
Thus D14 is an actual physical common-channel action bound, not an
unrelated source comparison. This identity was independently derived
by this reviewer before reading SDP and is recorded in version 2.

## 4. The Hessian pairing, powers, and allocation

SFG's actual residual flux obeys B_h<=C Z_R mbar_h I. Cauchy--Schwarz
uses D15 for the ratio mismatch and D7, together with D13, for its
Hessian factor. The resulting prefactor is
`Z_R R^(sigma/2)h^(-2/sigma)
 =C varrho^(2-sigma/2)h^(-1/2)`.
Young's inequality therefore leaves exactly
`C epsilon^(-1)varrho^(4-sigma)[P(h/2)-P(h)]/h`.
D8 proves D18. All exponent and normalization factors agree.

For a physical allocation, version 2 first reserves the original
lambda_0 stable branch and forms B_h ONLY from k-lambda_0. Therefore
the epsilon A_sigma expenditure is drawn from a once-counted original
reserve, not also included in the finite matrix. The analytic bound
itself applies to a full-row matrix, but that alone would not create
another physical reserve; this distinction is now explicit.

The theorem pays exactly TCM's mass/potential ratio Hessian term.
It does not pay R_pot, a moving-radius coefficient source, or the
physical residual tail. Weighted endpoints require the separately
proved weighted dyadic identity rather than replacing a divergent
weight by its supremum without accounting for that factor. No
uncoloured full-phase Lq passage is claimed. The declared scope is
consistent with the repository's singular adjoint examples.
