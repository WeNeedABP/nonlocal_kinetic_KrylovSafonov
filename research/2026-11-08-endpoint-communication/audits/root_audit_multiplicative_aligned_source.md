# Reconstruction audit of the multiplicative self-consistent source

Date: 2026-11-09 UTC. Auditor: `/root`.
Candidate MAS,
`../notes/multiplicative_aligned_segment_source_and_selfconsistent_row.md`,
Git blob `52b04ca379551a62d9a52c362027edb4f80258ac`.
Verdict: **NO_GAP_FOUND in the actual-law construction, source/tensor
alignment and stated native budgets**. The signed current upper bound
is still unproved.

Root proposed using a multiplicative aligned source. This prior
contribution is disclosed: the audit is a separate reconstruction of
the complete submitted formulas and the new positive resolvent, not
an independent rediscovery of that initial idea. The complete source
and its SSR, SLC, CAP, AHB, RTC, LCV and DRS inputs were read at the
recorded versions.

## 1. Likelihood and directed derivative

For each fixed terminal coordinate L, the finite predictable source
gives the stated positive stochastic exponential. Its lower bound
is `exp(-int f)`, since the positive jump product is at least one
and the source rate is bounded by `abar_R`. The conditional mean
given the initial tag is one. Applying the jump product to W squared
and Gronwall gives `E W^2<=exp(||f||_2^2/abar_R)`, hence MAS3--5.
Finite bounded predictable intensity and bounded g at fixed parameters
justify the true martingale and its stated moments.

The coordinate change `(t,tau)->(t,L=t+tau)` gives
`partial_t-partial_tau=partial_t|_L`. This cancels derivatives of
both the count product and its exponential compensator. The product
with a phase test keeps the simultaneous physical/source jump and
therefore gives the W-PREweighted TRUE POSTreceiver in MAS7. Its
incoming partner is W-PREweighted as well. The spatial marginal
of their difference is zero.

The physical jump compensator under the terminal likelihood is
`K+g c_R`. The added channel is finite and even; for the segment
source it also has bounded marks, so its first-moment and truncation
conventions cause no drift term. This proves the two equivalent
generator descriptions. They cannot be added to each other.

## 2. Resolvent, constants and actual marked realization

The positive segment map obeys
`||P_R||<=gamma/2<=1/4`. Its Neumann series converges uniformly for
`0<=g<=1`, preserves measurability, predictability and evenness,
and gives `k<=q<=2 Lambda_*`. Consequently

    c_R[q]/nu=P_R q<=gamma Lambda_*=lambda_*/2.

This is below half the original lower floor. Integrating the segment
kernel with the bound `q<=2 Lambda_*` gives exactly
`abar_R=lambda_* |S^(d-1)|R^(-sigma)/[2(2-sigma)]`.
The constant dominating channel in the note has this rate and is
also genuinely contained in the original row. The fresh uniforms
therefore realize every horizon-dependent channel without changing
the underlying physical future.

The identity `q=k+g P_R q` is the actual tilted-compensator equation,
so the complete diagonal row is q. The stronger upper bound
`q<=Lambda_*+lambda_*/2` follows immediately. Applying the already
checked segment Jacobian to the W-weighted prior gives exactly
`A_R[W]=gamma R^(-2) tr J_R[q;W]`. Its direction marking supplies
the full matrix statement, and its incoming partner is the true
truncated-covariance trace in MAS18. It is not an ordinary mass
normalization.

## 3. Horizon selection and the source flag under the new law

The L-dependent thinning need not be pathwise differentiable in L.
The proof correctly avoids that requirement: first write the true
stochastic-exponential equation at fixed L, integrate in `(t,L)`,
then change coordinates. A surface of constant L has zero derivative
in the D direction, so no unrecorded D-selection measure appears.

For exterior faces at fixed R, the common dominating channel has
finitely many proposals. The continuous resolvent thresholds converge
along a deterministic sequence of horizons, and a fresh continuous
uniform almost surely misses the limiting threshold. The compensator
integral also converges by bounded convergence. A fixed exponential
of the dominating finite count supplies uniform integrability, giving
the asserted TV continuity. No uniform-in-R continuity modulus is
claimed from this argument.

Under the likelihood, the original accepted flag has rate
`(1+g)c_R`, not `c_R`. The note retains this distinction and provides
the further thinning by `1/(1+g)` if a source of rate `c_R` is needed
under the tilted law itself. This checks the actual-law interpretation
of both the explicit pair and the complete current.

## 4. Native curvature margin is rebuilt on the complete law

The raw TSC margin is `c_0=lambda_*/2` times the full original absolute
curvature. Since `c_R[q]<=lambda_* nu/2`, even pairing gives

    |g L_c Y|<=g lambda_* C_U/4<=c_0 C_U/2.

The original increasing compensator dominates `c_0 C_U dt`; thus
the modified compensator satisfies `A/2<=A^L<=3A/2` as measures.
The field's martingale compensator shift is precisely the finite
jump source term, with no continuous cross bracket with W. This
proves MAS20 under the true likelihood law.

Its stable upper and lower constants are uniform. The pathwise
native range bound and AHB's stable-moment calculation can therefore
be repeated under this law. The supermartingale and clipping steps
give the displayed first and second curvature-clock moments, own
deficit, finite variation and full bracket estimates, with their
explicit horizon dependence. These are rebuilt estimates, not an
unjustified transfer of an old expectation through an unbounded
likelihood. Conditional mean one preserves the initial law.

For the original-row-plus-source convention, the extra clipped drift
is `g L_c F`. Its absolute value is bounded by full clipped curvature,
which the same Tanaka calculation pays. The original jump energy is
bounded by the complete-row energy since `q>=k`. Thus the explicit
LCV terms are still accounted for in that convention.

## 5. Phase pressure, faces and scope

The incoming source is now dominated by the SAME weighted population.
The exact tagged-error identity therefore gives `S<=f r_rho` without
an ordinary-floor factor. The true birth error uses the complete-row
tensor just established. The live-field version follows by the full
second-moment difference and keeps both true physical field values.

The fundamental identity is

    D E=T_k+S=T_q.

The sign of the two logarithmic diagonal formulas in MAS25 follows
from `r=pi_1-E` and the reversed diagonal direction. In particular
the source cannot be added again to `T_q`. The source-square upper
bound is useful only in its stated decomposition of that current.

The spatial source is zero, so the four-face identity is exactly the
CAP identity. Perspective Lipschitz continuity gives the total
`4 delta_R/a` allowance. True local moments and output cutoffs can
be taken on each actual diagonal law before integrating L; its
uniform stable interval supplies the required bounds. The later
initial face is retained. Positive-copy face limits use fixed
parameters first, and any subsequent radius or clock changes keep
their finite information jumps. Coarse/fine native endpoints follow
from the floor, tightness and common-field predictor with the actual
two physical strips, as stated.

The result aligns a previously different tensor and population. It
does not control the complete row's conditional coefficient covariance
or the complementary large-jump action. Those remain the exact
unrestricted research obligations.
