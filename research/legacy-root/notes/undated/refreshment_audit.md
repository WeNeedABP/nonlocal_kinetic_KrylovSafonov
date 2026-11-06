# Independent check of the finite-rate refreshment comparison

CANDIDATE_VERSION: `refreshment_probe.md`, frozen Git blob
`074b553aea94c05a40d7b0c717e9da5d8efc808d`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written reconstruction
by `/root/proof_route/refreshment_probe`, 2026-10-24. The reviewer did not
author FR1–FR4, but discussed the refreshment mechanism with the author
before receiving this frozen proof. This is not blinded expert review
or formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: FR1–FR4 with an already specified
nonexplosive strong Markov pure-jump kinetic law and the explicit bounded
added intensity and likelihood-ratio assumptions. No uniform overlap,
projected occupation, or full-target conclusion is checked or asserted.

VERDICT: **NO_GAP_FOUND within this stated scope.**

ISSUES: No material repair needed. The initial mixture stays the equal
mixture because the likelihood is a martingale starting from one, so its
conditional expectation given the initial sigma-field is one. The
state-independent no-refreshment statement in FR4 concerns an independent
rate-q clock; the cutoff mechanism in FR3 instead has state-dependent
accepted refreshment intensity. FR4 explicitly qualifies that distinction.

MOST_FRAGILE_STEP_RECONSTRUCTED:

Write a=g/K. The compensator gives E sum a <=qT, which makes the product
finite almost surely. For its stochastic exponential, the compensated
jump-square formula has drift L_-^2 integral a^2 K, bounded by Aq L_-^2.
Stopping and Gronwall therefore give a uniform second moment bounded by
exp(AqT). Uniform integrability removes localization, proves mean one,
and retains the same second-moment bound. The bound also holds
conditionally on the initial state.

The change of measure adds g to the jump compensator and adds
integral_(|w|<=1) w g dw to the compensated velocity drift. Hence its
generator change is the full finite-rate difference integral in FR1.4;
there is no missing centering term.

For E=|b_0(Z_0)-b_T(Z_T)|^2 in [0,1], Cauchy–Schwarz gives
E_P[L_T E] <= exp(AqT/2) sqrt(E_P E), as E^2<=E. For two equal
initial labels, the minimum terminal prediction error under the modified
law is integral b^g(1-b^g)dP^g. Its overlap is
2 integral min(b^g,1-b^g)dP^g, so the prediction error is at least one
quarter of that overlap. Combining these two inequalities gives exactly
FR2.2, including the factor 1/16 and exp(-AqT).

On the support of FR3's g, |w|<=M+R; the stable lower bound then yields
FR3.1 with the displayed powers. Without the base-velocity cutoff this
particular compact landing density has no uniform ratio bound.

SOURCE_AND_HYPOTHESIS_CHECKS: The stochastic-exponential identities were
reconstructed above. The fixed-terminal concentration input in FR4 is
N10.1–N10.5 in `source_checks.md` (current blob
`0431ed1fe2049231618fa32c3eb9c891c7ec61e6`), whose exact scope and
construction were read together with `focusing_audit.md` (blob
`5e600e09bb9f9823c9ee6df03a00364c24b4d193`). The no-refreshment event
preserves at least e^(-qT)/2 mass on its shrinking receiving sets. This
refutes terminal uniform integrability after fixed-rate refreshment, but
neither refutes nor establishes a positive common component.

## Addendum — FR5 entropy comparison

CANDIDATE_VERSION: The FR5 section of `refreshment_probe.md`, frozen
whole-file blob `dc60df42efb539eecd2aeed74588e5c490dec612`. The preceding
FR1–FR4 audit retains its original frozen version and provenance.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: The same separate worker inspected
the saved FR5 text on 2026-10-24. Before that text was written, this
worker had checked and communicated the entropy calculation to its
author. This is a recorded verification of the written formulation,
not a fresh-context or blinded audit.

SCOPE_CHECKED_AND_NOT_CHECKED: FR5.1–FR5.2 under FR1's hypotheses and,
for the overlap conclusion, FR2's equal-label setting. The existence of
a positive uniform modified overlap remains outside the result.

VERDICT: **NO_GAP_FOUND in FR5 within this stated scope.**

ISSUES: No material repair needed. The quotient at A=0 and the binary
relative-entropy endpoint cases are explicitly handled in the source.

MOST_FRAGILE_STEP_RECONSTRUCTED: Under the modified compensator,
the expectation of log L is the integral of
K[(1+a)log(1+a)-a]. Its positive jump integral is finite since
(K+g)log(1+a)<=(1+A)g, while its negative compensator term is bounded
by qT. The derivative of F(a)/a is
[a-log(1+a)]/a^2>=0, and F(A)/A<=log(1+A), giving FR5.1 exactly.

Adjoining the same conditional Bernoulli experiment under both path
laws preserves their relative entropy before taking the binary
marginal. Convexity of r log r on the two Bernoulli events gives binary
relative-entropy contraction. Expanding that entropy gives
m log(1/D)+(1-m)log(1/(1-D))-h(m). Its second term is nonnegative,
h(m)<=log 2, and m>=c, so the source's lower bound follows. Taking
c=O_T^g/4 from FR2 then yields FR5.2 with precisely its displayed
factor 4. For the fixed-radius reset, A is proportional to q; hence
the comparison cost is at most of order qT log(1+q), as asserted.

SOURCE_AND_HYPOTHESIS_CHECKS: No new external theorem interface is
needed. The compensator and finite likelihood properties were checked
in the original FR1 audit, and the binary contraction is the elementary
convexity calculation just reconstructed. This improves a conditional
comparison bound and does not establish the remaining overlap premise.

## Addendum — FR6 local confinement interface

CANDIDATE_VERSION: The FR6 section of `refreshment_probe.md`, frozen
whole-file blob `283f37324fe8ff153fc76205b10e3a82882d86cb`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written check by
`/root/proof_route/refreshment_probe`, 2026-10-24. This reviewer authored
the RR independent-clock coupling dependency, but did not author FR6.
The reviewer requested the explicit spatial starting-margin hypothesis
and then checked the repaired version above. Previous frozen sections
and their provenance remain unchanged.

SCOPE_CHECKED_AND_NOT_CHECKED: FR6.1–FR6.2 and the bounded-reset
confinement comparison under the explicit independent interlacing
construction, original even stable upper bound, bounded initial/reset
velocities, and stated spatial and velocity margins. No overlap,
arbitrary-set control, or overshoot bound is asserted.

VERDICT: **NO_GAP_FOUND in the repaired FR6 within this scope.**

ISSUES: The preliminary whole-file version
`bab0022a0a9adddc441807766c75b008077cef65` omitted the spatial starting
margin in the sentence following FR6.2. The repaired source explicitly
assumes distance at least ell from the boundary, chooses M below the
velocity radius, and imposes T<ell/M. No displayed probability bound
needed correction.

MOST_FRAGILE_STEP_RECONSTRUCTED: Conditional on the independent reset
clock and marks, each reset interval has a prescribed length. Original
proposal noise still has its actual predictable state-dependent
compensator. Put delta=M-R. On an interval of length h, jumps larger
than delta/2 have expected count at most C Lambda h delta^(-sigma).
Removing them leaves a centered square-integrable martingale with
second moment at most C Lambda h delta^(2-sigma). Evenness cancels the
finite-annulus drift created by changing truncations. The maximal
second-moment inequality bounds the probability of a noise displacement
of size delta by C Lambda h delta^(-sigma). A reset itself cannot exit
B_M because its mark lies in B_R. Sum over the finitely many intervals,
including the initial and final ones; their lengths sum to T exactly.
Removing conditioning proves FR6.1, uniformly in q and the small-jump
cutoff.

With common proposals the unrestricted and bounded-base reset laws
coincide until the first velocity exit: before then every reset is
accepted in both. The kinetic path identity gives displacement at
most Mt before exit. Thus T<ell/M prevents a spatial exit on the
velocity-survival event, and FR6.1 gives the claimed probability
1-epsilon with the repaired margins. This also compares bounded tests
by coupling on the survival event, but supplies no regularity of
discontinuous terminal labels.

SOURCE_AND_HYPOTHESIS_CHECKS: The required independent proposal/clock
construction and pure-jump convention are stated in RR1 and invoked
explicitly by FR6. Only the original upper bound and evenness enter
the maximal estimate. The stable lower bound is needed separately in
FR3's likelihood comparison, not silently used in FR6.
