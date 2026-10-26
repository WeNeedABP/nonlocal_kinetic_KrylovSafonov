# Independent audit of solution-specific first-tag transfer

Date: 2026-10-26. Reviewer: `/root/flatness_all_dimensions`.

CANDIDATE_VERSION: `solution_crossing_tag_transfer_20261026.md`, frozen
Git blob `dbcf1cf2d2c66c96b5ee5a4b9eb797e272f1f053`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate actual LLM worker with inherited
parent context. The complete candidate was read, and its crossing,
conditional-composition, energy, and exponent calculations were reconstructed
independently. This is not formal verification or a fresh-context expert
review. The initial versions were reviewed during revision; the verdict
below concerns only the final frozen version.

SCOPE_CHECKED_AND_NOT_CHECKED: SCT1--4 for actual finite-rate additions to
an original stopped law and a bounded nonnegative PHYSICAL-STATE
supermartingale; SCT5 as a conditional application of the existing OCG/FWP
ratio, count, and geometry inputs. The SCI actual-law and classical-test
interface was read in full, and the precise SLR quantitative inputs were
checked. OCG/FWP geometric success proofs are not re-audited here. No
same-record spatial upper comparison or target Holder estimate is certified.

VERDICT: NO_GAP_FOUND at the frozen source.

## First crossing and the original channel

Fix an initial stage history. Prior to the first added tag, the Q path is
an original path stopped at an independent exponential clock run at
predictable accumulated hazard integral J. The original process remains
a supermartingale in the filtration enlarged by the independent clock.
This is the explicit interlacing representation; it is not a comparison
of two arbitrary martingale problems with the same formal generator.

For a level a, the event of an original crossing before the added tag is
contained in the original maximal-crossing event. Its probability is at
most Z_0/a. If the added tag is instead the first crossing, its probability
is the integral of the predictable no-prior-crossing indicator times
the receiving indicator and j. Replacing j by M K gives M times the
expected number of ORIGINAL first-crossing jumps before Cox stopping.
That count is at most one, and its expectation is again at most Z_0/a.
These are disjoint alternatives after the first-crossing designation;
their bounds give the factor 1+M in SCT1.1.

The K compensator is the retained original channel, not K+j. Infinite
original jump activity causes no counting difficulty: the specific count
of first level-crossing jumps is bounded by one, and its nonnegative
compensator can be localized. Continuous crossings belong to the first
alternative. The independent finite-rate clock almost surely does not
coincide with an original jump. Strict-level approximation resolves the
possible nonattainment of a supremum. The bound also applies when the
stage ends without an added tag.

This proof requires that Z has the same physical-state value when an
artificial flag alone changes. A test encoding the likelihood or the tag
flag need not have the original crossing interpretation. The candidate
expressly imposes this restriction; it is substantive.

## Mean recursion and the two valid stage conventions

Layer-cake integration of min(1,(1+M)Z_0/a) over [0,B] gives exactly
B Psi((1+M)Z_0/B). Psi is increasing and concave, including its constant
extension above one. Conditional application followed by Jensen is
therefore valid for a random initial history.

For a PDE gap with |b|<=eta, Z_r=g_r+eta(T-r) lies in [0,1+eta T] and
has original drift b-eta in [-2eta,0]. Its jump increments equal those
of g. The single time-dependent correction includes the source allowance
once; no tag-dependent source correction is silently introduced.

SCT3 now distinguishes two hypotheses correctly:

* A deterministic TOTAL tag cap, with an aggregate ratio bound M_k
  whenever exactly k-1 tags have occurred. Arbitrarily overlapping
  streams are allowed if their summed density satisfies this bound.
* A deterministic number of nonoverlapping SCHEDULED one-tag stages,
  with their individual ratios, including active stages that abort
  without a tag. Original-only stage remainders contract the mean.

The recursion is once per actual count level in the first formulation
and once per scheduled stage in the second. An aborted active stage is
not an identity stage. A stage never started after the common stop may
be padded by the identity. At most N active estimates are needed in
either formulation; after the Nth possible tag the remaining path is
original. Applying the same argument to a deterministic truncation of
the protocol gives the stated intermediate-time estimate.

Because a_k is nondecreasing until saturation and a_k>=a_0, one has
Psi(c a_k)<=c a_k(1+log(1/a_0)) for c>=1, including c a_k>=1.
Iteration proves the displayed product estimate. No independence
between successive reset stages is used.

## Actual energy

On an original pre-tag segment, the exact stopped square identity gives

    E integral Gamma_K(g)
      = E Z_end^2 - E Z_start^2
          -2 E integral Z(b-eta)
      <= B E Z_start +4 eta B E(duration).

Here the endpoint at a Cox tag is the pre-tag physical value; at an
original exit or scheduled endpoint the actual stopped value is retained.
The original supermartingale property bounds its first moment by the
starting moment. Thus no original exit jump is dropped from the square
identity. Conditional use of this identity is justified in the same
independent-clock enlargement used for SCT1.

At an added tag, nonnegativity and boundedness give

    (Delta g)^2 <= Z_post^2+Z_pre^2
                    <=B(Z_post+Z_pre).

The j compensator identifies the sum of these quantities with the
actual added-channel energy. The pre-tag conditional mean is bounded
by the stage-start mean, and the post-tag mean by its SCT recursion.
All these means are at most B a_N. There are at most N+1 original
segments in the count formulation; the scheduled formulation has at
most 2N+1 after including original-only remainders. The total durations
sum to at most T. This proves SCT4.1 with an absolute constant and the
stated source allowance. It is a direct actual-law estimate, without
transferring an unbounded energy functional by likelihood.

## Application interfaces and rates checked

The full source `steering_classical_interface_20261026.md`, frozen
`764547c3adad09528467d3acd4cd30ac93844a29`, supplies explicit interlaced
laws retaining a full stable baseline, essential-source admissibility,
exact exterior stopped corrections, and compact classical-test
consistency. Its full stable lower bound avoids any missing-ball
receiving error. The width is selected before the individual microscopic
replacement parameter, which only pays the chosen consistency allowance.

The full quantitative source `steering_likelihood_rates_20261026.md`,
frozen `d263c16848ce7fe5350c42a29ea1678e6433c9bc`, identifies the inputs:

* OCG, frozen `0d7cdbfeb77664d6d9e3ed111b870007e93ef84b`, has a
  scheduled-stage product A_l<=C l^(-p) and N=O(log log(1/l)). At
  l=delta^a, its logarithmic iteration loss is O((log L)^2), where
  L=log(1/delta), so the controlled gap and energy have exponent
  -(1-pa)L+O((log L)^2). The corrected restriction
  a<min(1,1/p) also makes the unchanged-coordinate receiving error
  delta/l vanish.
* FWP, frozen `93b273ec4bf598c9ff8e1c2d9c026871eccfac9e`, has a total
  tag cap N_l<=C/l and a uniform polynomial AGGREGATE ratio, including
  simultaneous maintenance/observation additions. At l=L^(-a), a<1,
  both log A_l and N_l log(1+L) are O(L^a log L)=o(L). Thus the
  controlled physical gap and actual energy are exp[-L+o(L)].
  Multiplication by N_l or any fixed power of 1/l is harmless.

The same estimates pass to a bounded nonnegative occupation weight by
the intermediate-time bound and Tonelli. They do not pass to arbitrary
signed or unbounded path functionals by this argument. The unchanged
coordinate's energy and common-U receiving comparison remain those of
the original OCG/FWP proofs; SCT does not alter that coordinate or the
successful record.

## Repairs incorporated before this verdict

The initial candidate used a count-indexed formulation when invoking
OCG's scheduled-stage product. A scheduled stage can end without a tag
and be followed by a larger ratio at the same realized tag count. The
final source gives the separate scheduled-stage argument and includes
its additional original-only energy segments. The final source also
restores a<min(1,1/p) in the OCG application. No material issue remains
in the stated finite-protocol result after these repairs.

The estimate sharpens the actual FWP low-gap/energy exponent from the
generic second-moment rate 1/2 to 1. It still supplies no upper bound
for the signed spatial increment between the same close-position
observation records and no negative-contact-transport bound in WFC.
