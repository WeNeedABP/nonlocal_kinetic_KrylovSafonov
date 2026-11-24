# Audit of the shrinking-patch variational limit and continuous reference current

Date: 24 November 2026 UTC. Auditor: `/root`.
Candidates: SPF38, `challenge_shrinking_patch_variational_fisher_limit.md`,
exact `a7f88169e5beffc6e78288d821a009fc48f0e754`; and CRI38,
`challenge_continuous_reference_history_full_current_limit.md`, exact
`50856a815a48fc329c774a6e8980eb6772d58f9d`.
Outcome: **NO_GAP_FOUND in the stated joint-limit and constant-reference-history scopes**.
This is a written mathematical reconstruction, not formal verification.
The exact complete candidates were read before the local executor outage;
this audit was saved directly through the repository connector afterward.

## SPF: keep the continuous prior before taking the limit

The Gaussian minimum/maximum over the shrinking colored support gives a
source-independent sandwich for the nonlinear numerator. The source norm
is its actual normalized L^(2/p) norm. The lower coefficient estimate uses
only the exact bound P<=M K(0); the upper estimate on a bounded output cell
uses Holder. Vague convergence identifies the cell masses. For outputs
escaping to infinity, Holder against the colored Gaussian and completion
of its quadratic give a uniform Gaussian tail after the p-th power. Thus
escaping uncolored mass does not require a moment assumption.

The L^2 reverse triangle inequality gives the scalar fidelity lower bound,
and power means give S>=r. The admissible trial s=t v supplies the matching
upper bound. Uniform strict convexity then fixes the actual optimizer's
L^2 norm and forces its L^(2/p) norm to the same scalar limit. Equality of
the limiting fidelity cost also fixes the source mean, giving the claimed
normalized L^2 convergence to a constant. No constant finite-p source
optimizer is assumed.

For the output-power limit, the pointwise lower Gaussian bound on each
bounded output set, followed by convergence of the total nonlinear mass,
controls both signs of the difference. Its decaying limiting Gaussian
handles the unbounded complement. For the Fisher matrix, the colored
posterior mean stays in the source ball. The uncolored posterior error
from the observed point is the conditional expectation of Gaussian noise,
whose integrated square is at most p tr(Sigma) M even if the source has
no first moment. The colored weighted second-moment tail is controlled
by the same Gaussian/Holder argument, with its high polynomial moment
inside the Gaussian integral. These facts justify the full matrix limit
and its contractions. The envelope derivative has the exact factor
c p^2(1-p)/2 when differentiating Gamma=p Sigma.

Uniform conclusions require the uniform convergences and compact positive
covariance band declared in SPF. The result is not a fixed-p atomic
approximation with an unproved uniform derivative passage.

## CRI: the full balanced prior and far spectator are retained

The reference displacement and patch-hit estimates give the actual rare
mass km_r->1/2 and rare RMS feature tending to one. They also give vague
convergence of the full prior on bounded sets. The spectator really is
retained and escapes only in these normalized coordinates.

On bounded output sets, SPF's lower coefficient applies to the rare part
of the actual coupled color0 optimizer. On a disjoint far output region,
the exact power-mean inequality P R^p>=K(s^2 mu), followed by scalar
quadratic minimization, pays the far native baseline. The coefficient
1-o(1) is kept during minimization, so no unjustified k o(1) error appears.
The split trial is one admissible source for the coupled slot; concavity
of the power and the far Gaussian tail prove the matching upper value.
The common slot is bounded using its genuine zero spectator core and
Holder on the complement. This proves the full value limit without
removing a source from the original base prior.

On the bounded rare-output region, the far colored Gaussian is negligible
even relative to the exponentially small rare optimized numerator. Its
first source moment is negligible as well, since the spectator scales are
polynomial and its Gaussian separation is much larger. The actual local
Fisher limit therefore follows from SPF's posterior-mean argument.

The remainder of the amplitude derivative is nonnegative. Integrating it
in amplitude on the SAME reference law gives its vanishing integral from
the already proved endpoint values and local derivative limit. The
positive-semidefinite covariance comparison on the fixed age band then
chooses an amplitude with vanishing remaining temporal copy. This step
is an exact derivative integral, not pointwise derivative convergence
inferred from value convergence. It includes all common and far-output
contributions.

Finally the full QSE current identity contains the one covariance copy,
all receiving responses and tails, and the nonnegative material term.
Its integrated material price is at most Ck times the true native
fidelity budget. The endpoint value change cancels the retained copy.
The full physical-current integral and k-energy therefore vanish. The
rare Fisher matrix is strictly positive on each nonzero physical
direction because the three common displacements span the plane. The
stated enhanced demand stays positive, while the mass error tends to zero.

## Exact limitation

CRI uses one constant reference row and a microscopic cohort birth. Its
amplitude rectangle cannot be applied to independently selected laws at
each amplitude. It does not import BPH's stronger source margin, LPH's
pair-height repair, or the original macroscopic cap construction. Those
are separate arguments. Neither candidate proves a counterexample to
the authoritative Hölder target. This audit does not transfer to a later
selected-law or pointwise-copy assembly without checking that assembly.
