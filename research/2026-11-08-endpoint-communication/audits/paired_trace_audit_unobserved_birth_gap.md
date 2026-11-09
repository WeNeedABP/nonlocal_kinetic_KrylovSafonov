# Independent audit: ordinary incoming source birth information

Date: 2026-11-09 UTC. Auditor: /root/paired_trace.

Candidate: `../notes/unobserved_source_birth_information_gap.md`
(UBG), frozen blob `e9554427202a5e77a289860b99f52c0c53e6714d`.

Disposition: **NO_GAP_FOUND in the stated source birth-gap theorem.**
The theorem pays the ordinary-prior common-channel Bayes gap. It does
not pay the additional same-predictor receiving refit or establish
spatial communication.

I read the complete UBG, HPI, and USC sources and verified their
frozen hashes. The dependency hashes are:

- HPI, `common_hunt_physical_information_and_source_clock_dissipation.md`,
  `4b634b0f797637932076ec6346b7230dd28641f6`;
- USC, `unchanged_common_row_source_clock_corollary.md`,
  `b8de7278c1b68c9e941566a057b08c3393d7d9bd`.

I previously audited FPR and FSA; those audits are respectively
`7b5937872c29589b921b3048a48f503e08561798` and
`a0595710d520049751a0d724fc8f3547ad2d7da9`. The root and UBG author
communicated the proposed single-birth argument before this audit;
the estimates below were reconstructed independently from the frozen
sources.

## 1. The common physical law and its exact interlacing are real inputs

For USC, the unchanged phase law is the selected FPR common Hunt family
Q, rather than an arbitrary history-dependent TSC law. On a strict
prefix the deterministic channel h has finite total rate and
p=h/(q nu)<=1/2. The negative phase likelihood

    exp(int f) product(1-p)

is a true mean-one multiplicative functional from every birth: its
quadratic likelihood clock is bounded by (1/2)int f. Its strictly
positive factors define the specific residual common family R.
The add-back likelihood relative to R is its pathwise reciprocal.
Their product is exactly one, so the recovered phase law is this same
Q, with no appeal to uniqueness of a martingale problem.

HPI's nonnegative product expansion and iterated compensation identify
that particular positive perturbation with residual R continuations
and an exogenous source Poisson clock. The post-jump continuation is
from the true receiving phase. This is sufficient for the common
kernel decomposition in UBG7 and for restarting it from any ordinary
tagged law mu_s. The same construction works directly for FSA's added
source, with its selected old common family as residual.

Only strict-prefix R continuations are needed. When the source clock
diverges at L, USC retains the unchanged Q terminal path; it does not
assert a terminal likelihood or invent a separate residual endpoint.
The physical native error budget is always taken under Q (or under
FSA's actually constructed law), not transferred to R.

## 2. Concavity and total variation require no phase densities

The variational representation of risk is the infimum of linear
functionals whose losses lie between zero and one. It proves both
concavity in the tagged measure pair and

    |r(xi)-r(zeta)| <= ||xi-zeta||_var.

A common probability kernel contracts the sum of the two tag total
variation norms. Hence the true birth gap satisfies

    |D_G(xi)-D_G(zeta)| <=2||xi-zeta||_var.

For a probability tagged pair, both risks lie in [0,1/4] and common
channel data processing gives 0<=D_G<=1/4. These statements do not
compare scores across distinct incoming and receiving null sets.

The zero-source branch has mass exp(-F_(s,u)). Its exact common-kernel
mixture with the branch having at least one source event yields

    ||mu_s R_(s,u)-mu_s Q_(s,u)||_var <=2F_(s,u).

No continuity of mu_t in total variation is assumed or needed.

## 3. Single-birth histories give the correct signed estimate

Fix s<t and start from the ordinary incoming tagged pair mu_s. For
each deterministic source-clock history, every residual and source
step is a common channel. Therefore its terminal risk is at least
r(mu_s). If there is exactly one source event at u, its additional
risk is at least

    D_(G_u)(mu_s R_(s,u)).

Hiding the clock increases the risk by concavity. Keeping the full
baseline from every history and the additional loss on the one-event
histories gives exactly UBG9, including the factor exp(-F_(s,t)).
This is a lower bound on the physical information loss; there is no
subtraction of the multiple-event histories as signed errors.

For clarity, let

    I_0=int_s^t f(u)D_(G_u)(mu_s R_(s,u))du,
    I=int_s^t f(u)D_(G_u)(mu_u)du,
    F=F_(s,t),   Delta r=r(mu_t)-r(mu_s).

The preceding estimates give

    Delta r>=exp(-F) I_0,
    |I-I_0|<=4 int_s^t f(u)F_(s,u)du=2F^2,
    0<=I_0<=F/4.

Consequently

    I<=Delta r+(1-exp(-F))I_0+2F^2
      <=Delta r+(2+1/4)F^2.

The candidate's uniform constant 3 in UBG11 is therefore valid for
every F>=0, without an exponential small-interval restriction.

For finite total prefix clock, deterministic partitions with maximum
clock mass tending to zero exist because its cumulative integral is
continuous. Summing the risk increments telescopes, while
sum F_j^2<=max F_j sum F_j tends to zero. This proves the exact
ordinary-prior bound UBG3. It is a substantive removal of the source
clock from the incoming prior, not a replacement justified by small
pointwise clock-hiding error.

## 4. Terminal passage and the native small budget

The source birth gaps are nonnegative. Their integrals on increasing
strict prefixes therefore converge monotonically. The common physical
Markov continuation, including its actual terminal law, gives

    r(mu_T)<=r(mu_L).

Thus every prefix bound is at most r(mu_L)-r(mu_0), which proves
the terminal statement without requiring continuity of physical risk
at L or uniform integrability of a terminal likelihood.

The near-bit native mixture has the actual predictor F=clip U, so

    r(mu_L)<=E_Q[(I-F(L,Z_L))^2]
             <=C[D_alpha(T_*)+e(T_*)].

This supplies the displayed small budget. For arbitrary initial tagged
laws the information inequality still holds, but the O(alpha) native
conclusion is only claimed for the prescribed near-bit mixture.

The density-free conditional-variance identity gives

    D_G(mu)=int mu(dz)G(z,dz')
                     [b_mu(z)-beta_(mu G)(z')]^2.

Both scores are evaluated under their own actual marginal. This is the
precise square controlled at ordinary incoming law.

## 5. Clock-hiding change and multiple channels

The conditional-clock measures average to mu_t. Therefore concavity
gives nonnegative H_in and H_birth, and direct subtraction yields

    H_birth-H_in=D_G(mu_t)-E D_G(mu_t^C).

UBG3 pays the first nonnegative term. HPI's conditional-clock telescope
pays the second by at most E r_C(T)-r(mu_0), which is at most the
ordinary risk increment by concavity. The triangle inequality thus
proves the factor 2 in UBG15. This controls the absolute integral of
the CHANGE in hiding deficit. Neither deficit separately has been
declared integrable against an infinite clock.

For multiple deterministic channels, condition additionally on the
type of the single source event. The one-event contribution is the
sum of f_j D_(G_j), and the total-variation error still uses only the
total clock. Countably many types with finite total prefix rate are
handled by the marked Poisson construction and nonnegative sums.
The source states correctly that a state-dependent clock or an
unobserved-history channel is not covered just by a bounded compensator.

## 6. Exact remaining scope

UBG pays the new receiving posterior beta_(mu_t G_t). It does not give
the old ordinary score b_t a value on a mu_t-null receiving set, and
it does not pay

    int mu_t G_t (beta_(mu_t G_t)-b_t)^2.

The unchanged-law construction removes a likelihood/population issue;
the partition argument removes the source-clock observation for the
birth gap. The same-predictor receiving refit, copied full-row
coefficient covariance, and quantitative same-time spatial
communication remain separate mathematical obligations. No resolution
of the unrestricted target follows from the audited theorem alone.
