# Root audit of signed product transport potentials

Date: 2026-11-13 UTC. Reviewer: /root.
Source: SPT v1, 724318f8ca9608eca8322fee95c9a2bb2db46289.
Verdict: **NO_GAP_FOUND within the stated fixed-product and diagnostic scopes**.

## Finite product identity

With R=F-bV, F=I-u+b(Y-m), and p_O=G+b'V, the conditional V average
of RV p_O is a(Fb'-bG); the first and third velocity moments vanish.
The subsequent O conditioning uses E[F|O]=0 and E[G|O]=u'+bm',
giving exactly SPT2. The copy derivative has sign
E1'=-2E[R Y p_O], so T1-E1'=2E[R V p_O].

Differentiation of the Y convolution yields
u'=Cov(I,Srho|O) and m'=1/tau+Cov(Y,Srho|O), including the explicit
derivative in the second formula. For Gaussian Y the remainder becomes
-(2a/tau)(1+a/b0)E[C^2/A^2]. The actual product V need only have the
listed moments; no Gaussian law for V is required here. Compact spatial
sources, a positive variance lower bound, and fixed finite moments justify
these affine calculations. This does not extend the all-degree
bounded-score proof to Gaussian scores without further work.

## Fourier calculations

Directly differentiating P1 verifies SPT5 and both endpoint values in
SPT6. For the specified Gaussian variance mixture, phi'<=0 and
phi''+y2 phi>=0 by the monotone covariance inequality, so the current is
nonnegative and the absolute integral is the same finite boundary value.
This explains why a large pointwise pulse is not an integrated obstruction.

The raising-coefficient calculation in SPT7 agrees with the degree-one
formula, including its sign and spatial-phase factor. The derivative
identity SPT8 telescopes for every odd derivative separation. Thus a
finite quadratic primitive exists at each fixed degree, without an
unproved sign or degree-uniform bound. The displayed Gaussian/Hermite
formula differentiates to the stated current and has the claimed
geometric degree bound. That example remains a diagnostic, not the
general actual continued law.

## Actual-law gate

For a general phase population, differentiating
p=u+b(D-d) at fixed D gives u'-bd'+b'(D-d). Pairing with RV proves
SPT11 with the actual H_V and K_V. Their product-source special values
are correct, but generally cease to hold after physical continuation.
The copy derivative is explicitly distinguished from the total physical
derivative, so no generator or source contribution was erased.

The total-degree global polynomial normal-equation cancellation SPT12
is valid. JBP subsequently supplies a separate full construction using
a weight on the ballistic observation; its polynomial closure defect
remains open. SPT itself makes no such construction claim.

**Remaining obligation:** control the mixed residual defect in SPT11
on the actual continued native population, or obtain a different signed
integrated regression estimate. The exact target remains unresolved.
