# Independent audit of the future-clock entropy diagonal

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_future_clock_entropy_limit.md`, Git blob
`f9c7e181fdc3776aac9a139eac04dc7e023f6484`.

**Verdict: NO_GAP_FOUND for FCL1--4 under the stated future-only clock
independence.** This audit does not assert convergence of any spatial
current or interchange a derivative with the entropy limit.

## A. Random common Gaussian observation

For finite measures, the regularized perspective is the generalized
relative entropy of the augmented numerator m+n against m:

    F_psi(m,n)=int (m+n)log((m+n)/m)-n.

It has the variational representation

    sup_f {int f d(m+n)-int (exp(f)-1)dm},

with bounded continuous tests sufficient on Euclidean space. This
directly gives joint weak lower semicontinuity. Common Markov
observation contracts it. A Gaussian covariance tending to zero,
including singular covariances, makes the two convolved measures
converge weakly to their original values. These two inequalities
prove FCL1, without any spatial density assumption. The cap n<=m/h
and finite mass ensure a finite limiting entropy.

Thus the scalar entropy, as a function of covariance, is continuous
at zero along all nonnegative covariance sequences and bounded by
the fixed physical entropy. Covariance convergence in probability
therefore gives convergence in probability of this scalar quantity
and convergence of its expectation by the bounded envelope. The
mean-trace estimate for the bounded-q kinetic Gram proves exactly
the required covariance convergence. Its scale-truncated variant
is even smaller. The fixed-h mass/cap envelope also justifies
integration over a finite physical-time band.

The same argument removes an independent positive spatial base
blur at fixed ell before ell decreases to zero. It does not reverse
that ordered limiting claim and does not supply a uniform rate in h.

## B. Actual terminal Doob perturbations

The old multiplier differs from its physical value by
(1-exp(-lambda_A ell/2))W_s, a nonnegative O(ell) fraction of the
old physical multiplier because the latter is at least one. Along
this positive denominator segment the absolute entropy derivative
is r-log(1+r)<=r. This pays C ell N without a ratio lower bound.

Along attenuation of n, the numerator derivative is log(1+r),
bounded by log(1+1/h). Its total entropy change is at most
(1-exp(-ell/h))N log(1+1/h). The positive future remainder is
bounded by K_ell times the unweighted state law and hence by
K_ell times the old law. Its entropy increment is bounded by the
mass times K_ell log(1+1/h+C K_ell). These are the three bounds
stated in FCL3. They use the same observation and remain uniform
in all covariance choices. Each vanishes at fixed h as ell->0.

The future clock is independent of the physical current priors,
but the future Doob remainder need not be independent of that
clock. The latter is handled by the uniform pointwise remainder
bound, not by an incorrectly frozen prior. The resulting entropy
diagonal is therefore the unlabelled physical rational entropy.

## C. The full-past warning and its precise scope

In the XOR example, Y and B_n determine B_1 by finitely many XOR
operations. Hence B_1 belongs to every joined field sigma(Y) join
C_n. Independent fair bits have trivial tail C_n, whereas global
complementation preserves Y and exchanges the values of B_1;
indeed B_1 is conditionally fair given Y. This verifies the failure
of distributing the intersection through the join.

Consequently a shrinking full-past Poisson tail cannot be removed
merely by its marginal zero-one law. The same-old Palm Bregman
under discussion equals the generalized relative entropy of the
two augmented numerators. It does contract under common label
coarsening, as stated. That fact does not on its own establish a
complete coarsened time derivative or a current limit; FCL does
not claim either. An application must retain the actual coarse
tests or the independently justified coarsening steps in RCI/PRV.

## D. The subsequently appended full-clock/coarse-test interface

FCL5's conditional-value identification uses more than a marginal
Poisson tail law. Given the complete original physical/control and A
history through s, the conditional probabilities of past fresh B
labels are already functions of that history; their seeds are
independent of the original future and of the later seeds. This
conditional independence persists when the future B restriction is
also specified. The B clock after terminal t is independent of the
complete physical/A history through t. Thus neither omitted part
changes the conditional future reward once the full incoming history
and clock on (s,t] are supplied. This is the correct sufficient-
information argument, without a phase-only Markov assertion.

The same-old Palm Bregman equals relative entropy of the augmented
numerators. Common coarsening of its two arguments preserves the
upper bound by joint convexity. For state operators, forming the
entropy test from the coarse pair before using the full-clock
product formula is legitimate: its velocity derivative bounds remain
uniform, and it is known before the current physical mark in the
enlarged clock conditioning. Predictable compensation returns the
coarse pair, while the optional covariance is bounded by the same
full-clock energy. TSO8 reclassification keeps this statement exact
at scheduled B marks. No nonlinear current-of-mixtures identity is
needed or claimed.

RFS/GHC may likewise be applied to the actual future-only pair;
their bounded Doob response estimate is separate from the independent
physical-base prior. The two asserted successive limits concern
entropy values only. These additions are consistent with the audit
above and introduce no gap. Extended source receipt: Git blob
`6e5ce5f2aea6d625892d6f23511da79480359d9d`.
