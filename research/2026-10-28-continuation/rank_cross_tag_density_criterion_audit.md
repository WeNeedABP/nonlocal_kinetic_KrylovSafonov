# Scoped reconstruction of the cross-tag CDF criterion

CANDIDATE_VERSION: `rank_cross_tag_density_criterion.md`, Git blob
`90033a4b303c54c1bbe57402d87ad03a014d4812`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate written reconstruction by
`/root/source_geometry`, who did not author the candidate. The reviewer read
the complete candidate from the shared workspace and recomputed the displayed
hash before reviewing it. This is mathematical scrutiny by another agent,
not a formal-verification certificate.

SCOPE_CHECKED_AND_NOT_CHECKED: RCD1--RCD4, including nonadapted fixed path
localization, both dual-integrability endpoints, opposite-tag rank constancy,
quantile measurability, and the final martingale/source contradiction.
The unrestricted target, LSP's prior failure reduction, and its inherited
full-support construction were not re-audited here. No ordinary-coordinate
density theorem is supplied by this audit.

VERDICT: NO_GAP_FOUND within the candidate's explicit hypotheses.

## 1. The nonadapted localization is legitimate

For fixed compact J and B, W_B is one bounded random variable on path space.
For every deterministic smooth test zeta(t,x), the pathwise chain rule is

    W_B[zeta(t2,X_t2)-zeta(t1,X_t1)]
       =W_B integral_(t1)^(t2)
                    (zeta_t+V_t zeta_x)(t,X_t)dt.

On W_B!=0 the velocity has absolute value at most B throughout J. Taking
expectations gives the reference continuity equation and
|j_B|<=B r_B without any martingale assertion under W_B-weighting. This is
the decisive improvement over estimating the full momentum density: future
dependence of W_B introduces no derivative because W_B itself is fixed as
physical time varies. This logic would not justify an Itô/martingale claim
under that weighting, but none is used.

The independent-copy representation of H_(B,r)(t,X_t) permits direct
ordinary differentiation under the expectation. After multiplying by the
actual path event A_(C,k), the integrand is bounded by
(B+C)||phi_r||_infinity, so Fubini and total-variation integration are
valid. This avoids choosing an exceptional time set depending on x in the
two-variable Lipschitz chain rule.

## 2. The fragile cross-product estimate reconstructs exactly

Initial-tag visibility and the existence of both ordinary-coordinate mass
densities imply rho_0 rho_1=0 almost everywhere. Since r_B<=rho_1 and
|j_B|<=B r_B, both rho_0 r_B and rho_0 j_B vanish. Therefore, on the
actual tag-0 paths localized by A_(C,k),

    E[1_A integral_J |-(j_B*phi_r)(t,X_t)
                         +V_t(r_B*phi_r)(t,X_t)|dt]
      <= integral_(J times [-k,k]) rho_0
                 (|j_B*phi_r-j_B|+C|r_B*phi_r-r_B|).

The right side tends to zero by local duality. The spatial convolution
uses only a slightly enlarged compact x-buffer. For finite p, strong
L^p convergence in spacetime follows from strong continuity of spatial
translations; no time mollification or time regularity is required.
At p=infinity, both convolved reference densities are locally uniformly
bounded, and they converge at almost every spatial Lebesgue point for
almost every time. Dominated convergence against the integrable rho_0
therefore applies. At p=1, bounded rho_0 and strong L1 convergence suffice.
Thus the endpoint cases in RCD1 are valid.

## 3. Rank constancy requires no whole-current estimate

For almost every t, the reference spatial measure is nonatomic, since
its time occupation has an ordinary density. Hence its mollified CDF
converges at every x to the actual CDF H_B(t,x). Bounded convergence yields
L1 convergence after evaluation on the tag-0 actual paths, including on
the nonadapted event A_(C,k).

The double-time inequality in RCD3 then forces H_B(t,X_t) to be constant
for almost every t on almost every localized tag-0 path. Exhausting C,k
is legitimate: continuous X and cadlag V have bounded suprema on compact
J. Choosing constants as time averages makes them measurably increasing
with B. Monotone convergence W_B upward to 1_(I=1) gives the full opposite-
tag CDF constant without estimating the full tag-1 momentum density.

## 4. The opposite-tag quantile and martingale finish correctly

At a good deterministic time, non-atomicity and full support make
H_1(t,.) continuous and strictly increasing, taking values strictly inside
(0,P(I=1)) at each finite x. Its ordinary inverse is a deterministic
Borel function. Fixing one good t0 makes the constant rank measurable
with respect to F_t0 on I=0. A countable dense set of later good times
then determines the continuous future X path from this rank. The right
derivative of integral V, with V cadlag, recovers V_s at each interior s;
thus V_s is F_t0-measurable under P(.|I=0).

Conditioning on the initial event I=0 preserves the martingale property.
Consequently the measurable future velocity equals V_t0. Taking good t0
down to the left endpoint and then a countable interval exhaustion proves
the stated constancy. The stable lower bracket rate remains strictly
positive under this initial conditioning, so martingale isometry rules
out constancy on a positive interval.

## 5. Consequence and exact open premise

The whole-density assumption rho in L2_loc genuinely suffices for this
argument because each rho_i<=rho. No local L2 current estimate is used.
The dual cross-tag version is also established by the same calculation.

The important remaining premise is still an unproved ordinary-coordinate
mass-density estimate for the actual stable law produced by LSP. Endpoint
atomlessness, weak Fourier decay, or a time-erased density cannot be
substituted for that spacetime premise. The candidate preserves this
limitation explicitly. No correction to the frozen proof was required.
