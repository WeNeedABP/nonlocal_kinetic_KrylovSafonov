# Audit of common-Hunt information and source-clock dissipation

Date: 2026-11-09 UTC. Reviewer: /root/scalar_endpoint.

Candidate:
../notes/common_hunt_physical_information_and_source_clock_dissipation.md,
frozen blob 4b634b0f797637932076ec6346b7230dd28641f6.

Related sources read in full:
FPR, pointwise_folded_pucci_row_native_realization.md,
7c1ff7b4ed5a69584c75f81e158f04698308def3;
FSA, pointwise_folded_row_genuine_source_preservation.md,
673f720a5ed36f6f03816bd46e9f9504ac385afc.

Verdict: **NO_GAP_FOUND in the stated deterministic-time physical
information and clock-revealed source-loss scope.** No ordinary
receiving trace or spatial overlap is inferred.

I did not participate in the reverse-martingale or interlacing
derivations before the candidate was frozen.

## 1. Physical reverse posterior

The selected continuation is common to both initial tags. At a
deterministic t, conditional on the phase history through t and
the tag, its future law is the same birth kernel from (t,Z_t).
Therefore the future sigma-field carries no additional information
about I once Z_t is known. Cylinder functions and a monotone
class give HPI2.

The future sigma-fields decrease. Hence B_t=b_t(Z_t) form a
reverse martingale at deterministic times. For s<t,

    E[B_s B_t]=E[B_t^2].

Since the binary risk is E I^2-E B_t^2, this proves HPI3.
The reverse martingale differences for a finite deterministic
partition are orthogonal, so their squared norms sum to the
total risk increase, as in HPI4. The conditional-variance form
HPI5 follows from E[B_s|Z_t]=B_t.

The native common field is an admissible predictor at each
deterministic phase. Its genuine fidelity estimate therefore
bounds the physical risk and the entire finite-partition loss
by the stated O(D_tilde). No phase density or ordinary generator
chain rule is needed.

The note correctly refrains from treating an arbitrary version
of b_t as a process evaluated at forward source stopping times.

## 2. The product expansion identifies the particular perturbed law

On a strict prefix the deterministic source rate has finite
integral. Its old-law intensity ratio p=h/(q_epsilon nu) is
nonnegative, bounded, and has integrable sum over old jumps.
Thus the nonnegative product in FSA8 has the ordered-subset
expansion HPI9. Infinite old small-jump activity is handled by
increasing finite truncations and monotone convergence.

For a bounded nonnegative path cylinder, the selected old jump
can be compensated after conditioning its future on the TRUE
post-jump phase using the old strong Markov property. This is
the point at which the future-dependent cylinder is converted
to a predictable mark test. The old q_epsilon nu compensator
then cancels its ratio p exactly.

Iterating this operation yields ordinary selected-old-family
segments between the selected times and the source kernel G_t
at each selected jump. The factor exp(-F_T) and the products
f(s_j)ds_j are precisely the inhomogeneous Poisson ordered-time
weights. The source marks remain unobserved in the clock.
Truncation before iteration and monotone passage give the same
result when the old path has infinitely many small jumps.

This proves equality with the SPECIFIC FSA multiplicative
perturbation, rather than inferring equality from equality of
generators. No uniqueness of the original martingale problem
is required. The selected old Hunt kernels are the kernels
appearing in every interlaced segment.

The exogenous clock is independent of the initial tagged phase.
Conditioning on its future times does not bias the phase before
those times in the interlaced construction. This justifies the
past-clock interpretation used later.

## 3. Common-channel losses without densities

For a finite tagged measure pair, the incoming posterior and
receiving posterior are defined on their own marginals.
Conditional orthogonality under the joint incoming/kernel
measure gives exactly

    r(mu G)-r(mu)
          =int mu(dz)G(z,dz')[b(z)-beta(z')]^2.

The identity is homogeneous in total mass and covers a zero
tag component. It does not require Lebesgue densities or
evaluation of one marginal's posterior on another marginal.

Given the complete finite prefix clock, both the old P segments
and the true source G transitions are common kernels. Their
risk increments are nonnegative. Telescoping therefore bounds
the sum of source increments by the total clock-conditioned
risk increase.

The initial risk is unchanged because the clock is independent
of the initial joint law. At the terminal phase the common F
predictor remains admissible even after the clock is revealed.
Averaging the telescoping inequality thus proves HPI15 with
the actual FSA native error and no source-count multiplier.

## 4. Compensator and infinite-clock passage

At a possible birth time t the conditional incoming phase
measure uses only the past source times, with marks hidden.
The interlacing representation shows that future clock times
do not alter this measure. A predictable random-measure version,
or equivalently the ordered-time integral representation, makes
the compensation formula HPI16 legitimate.

For increasing strict prefixes, the loss attached to a birth
already in the earlier prefix is the same loss: it does not
change when later clock times are appended. The sums are
nonnegative and increase. Their uniform native bound therefore
passes by monotone convergence to an infinite source clock
near L. This establishes HPI17 without a terminal likelihood
density or uniform integrability of that likelihood.

The actual phase endpoint remains the FSA endpoint. The proof
does not replace that endpoint by a free-flight or frozen
source receiver.

## 5. Scope that remains essential

HPI4 concerns the ordinary physical posterior at deterministic
times. HPI15--17 concern posteriors conditioned on the genuine
source clock, with each posterior defined on its own incoming
or receiving conditional law.

Removing that clock, or replacing its receiving posterior by
an ordinary dt-times-phase version b_t at the post-jump point,
would require another argument. In particular the note does
not assert HPI18. A compensated POST measure and an ordinary
phase occupation measure need not share null sets merely
because both arise from one Hunt process.

Likewise deterministic reverse-martingale partitions do not
automatically authorize optional sampling at forward source
times. These limitations are retained in the frozen candidate.
The result provides an actual sum of common-source information
losses, not a quantitative same-time spatial communication
theorem.

