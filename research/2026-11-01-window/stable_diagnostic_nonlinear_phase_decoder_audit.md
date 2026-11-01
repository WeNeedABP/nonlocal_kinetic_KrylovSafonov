# Independent audit of the nonlinear phase decoder exclusion

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_nonlinear_phase_decoder.md`.
Verdict: NO_GAP_FOUND in NPD1--3 under the stated SHE actual-law
hypotheses and regularity of the limiting phase.

## Scalar pushforward

For F=phi_t+v.grad_x phi, the assumed C^(k+1) regularity makes
F C^k. At a zero of F, the noncritical spacetime condition rules
out grad_x phi=0, because that would leave F=phi_t!=0.
Consequently every zero of F is velocity-transverse, and SHE
excludes its occupation after compact and normal-size exhaustion.

The composition phi(t,X_t) is locally absolutely continuous on
each path interval inside U, with derivative F almost everywhere.
Its derivative is nonzero for almost every such time on almost
every path by Tonelli. Applying the one-dimensional area formula
on compact subintervals makes the preimage of any scalar null
set have zero time measure. The open path-time set inside U is
a countable union of intervals, so exhaustion is legitimate.
Any integrable signed density f with respect to occupation still
assigns zero mass to those preimages. Thus the scalar pushforward
is a finite absolutely continuous measure, and its Fourier
transform tends to zero. No full spacetime density is inferred.

## Moving phases and the weak test

The test amplitude b chi_delta(F)/F extends smoothly through
F=0 because the cutoff vanishes in a whole neighborhood of zero.
It has the C1 time/position regularity and C2 velocity regularity
needed by the actual weak equation. This remains true when k=1:
phi C2 is enough for the transport derivative of F, while F is
affine in velocity. No higher time derivative is used.

The oscillatory factor is independent of velocity, so the jump
operator differentiates only the fixed amplitude. Its symmetric
small-mark remainder is bounded by C_delta|w|^2/lambda_j; its
large-mark increment by C_delta/lambda_j. The upper stable bound
makes the entire integrated collision term O_delta(1/lambda_j).
The compactly supported time test has no temporal boundary term.

The leading transport derivative is exactly the stated factor
F_j/F. Uniform gradient convergence gives uniform F_j-F on the
bounded-velocity test support; multiplying by the fixed cutoff
pays division by F at fixed delta. If the transport error instead
converges only in L1(occupation) on that support, the same fixed
bounded amplitude pays it. All other transport derivatives cost
1/lambda_j.

C1 phases may be approximated for each fixed j in C1 on the
compact support, and the fixed amplitude can be mollified in
C1_(t,x) and C2_v. The weak functional is continuous in these
norms under the stable upper bound. Thus the stated weak-test
regularization is valid; no unproved higher phase derivatives
are required.

Finally the removed resonance band shrinks to a set of zero
occupation by SHE. Taking j to infinity before delta to zero
proves convergence against smooth compact tests. Their L1-density
for the finite Radon occupation measure and the uniform
modulus-one bound give the claimed weak-* convergence.

## Decoder conclusion and boundary

Cesaro means inherit weak-* convergence to zero. A nonzero
pointwise limit on a positive-occupation set would contradict
dominated convergence against L1 tests supported on that set.
The stated subsequence criterion is the standard contradiction
argument applied to any test whose scalar integrals failed to
vanish.

The proof needs a regular noncritical limiting phase or the
explicit transport-error variant. It does not cover noncompact
normalized phase gradients, critical limits, or arbitrary Borel
decoders, and does not turn scalar pushforward absolute
continuity into absolute continuity of the entire occupation.

