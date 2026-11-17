# Independent audit of the Student profile hierarchy

Date: 2026-11-17 UTC. Auditor: /root.
Object: SPB27 v1, notes/joint_current_student_profile_birth_and_refit_hierarchy.md.
Frozen blob: 8d66ebbb186bbdbfa6c00b7bd6280e27c4a9805e.
Verdict: **NO_GAP_FOUND for the stated exact observation identities.**

I read the full note and checked the normalization, differentiation,
integrability, and every finite or infinite summation used.

The normalizing ratio c_(d,b+2)/c_(d,b)=b/(b-d) gives SPB2--4
directly. Orthogonality for the optimizer of the incoming profile gives
the refit in SPB5; legality follows from the bounded kernel ratio to the
current profile. Thus the scale derivative contains the incoming risk
PLUS its exact nonnegative optimizer refit, with the signs in SPB6--8.

The proposed mixture weights are negative-binomial probabilities:
their sum is exp(-beta z)(exp(-2z))^(-beta/2)=1. Substituting the
normalizing ratio into the kernel series gives the exact smaller-width
Student kernel, including its normalization. Direct differentiation
gives birth rates beta+2n; the process is nonexplosive because the
inverse-rate series diverges. The mean and geometric tail at each
fixed z justify the finite-time statements, but not uniform assertions
as z tends to infinity.

The unrevealed mixture risk decomposes into the average component
risk plus the exact average refit. Integrability of the common predictor
under each positive-weight component follows from its mixture L2
integrability. Tonelli applies to the nonnegative residual terms.
The broad component weight is exp(-beta z), so the coarse-risk lower
bound has exactly that factor. The component index is not revealed.

For the finite hierarchy, division by beta+2n makes the adjacent risk
terms telescope to R_(N+1)-R_0. Every refit survives. The total weighting
is (1/2)log(N+1)+O_beta(1), and the upper boundary of a truncated birth
mixture is -(beta+2N)pi_N. Both potential failure points are explicitly
retained in the note.

This audit does not establish any new physical current inequality,
uniform high-profile constants, or a zero-noise trace. The identities
act on independent observation channels over ONE unchanged physical
prior; they neither renew that prior nor change an actual source term.
The target remains unresolved.
