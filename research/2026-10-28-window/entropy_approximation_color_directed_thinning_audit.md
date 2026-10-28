# Independent reconstruction of color-directed finite thinning

CANDIDATE_VERSION: `entropy_approximation_color_directed_thinning.md`,
Git blob `1855fca922e0e039b467614b964f72d0ebdac20d`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/reset_trace`, a separately running
agent, read the full candidate and the complete inherited
`near_binary_uniform_microscopic_copy_budget_20261027a.md` (NBM). The author
provided the file and requested an audit; the calculations below were
reconstructed directly. This is written mathematical scrutiny, not formal
verification or external peer review.

SCOPE_CHECKED_AND_NOT_CHECKED: CDT1--4, the finite equivalent-law construction,
pointwise-source convention, preserved lower bound/evenness, defect/source/
energy estimates, and the stated interface to NBM. No macroscopic mixed-
current estimate or unrestricted target closure is asserted or checked.

VERDICT: NO_GAP_FOUND within this scope.

## Fragile steps reconstructed

Let $U=I+(1-2I)F\in[0,1]$. The finite annular removal channel has
$K-J\ge\lambda_0\nu$, hence
$1-J/K\ge\lambda_0/\Lambda>0$. The candidate likelihood is therefore
strictly positive, and its deterministic upper bound $e^{q_*T}$ turns its
local-martingale identity into a true martingale, also conditionally on
$\mathcal F_0$. The initial tagged law is unchanged. Since $J$ is even,
removing it creates no symmetric-truncation drift. The changed actual
field drift is $g-L_JF$.

For the exact sign rule,
$a_t=\varepsilon-(1-2I)g+(1-2I)L_JF\ge0$. Thus
$dU=dN+\varepsilon dt-dA$, $dA=a_tdt$, and

$$ E_QU_t+E_QA_t=\delta_0+\varepsilon t. $$

The bound on the total drift follows from
$|g-L_JF|=|\varepsilon-a_t|\le\varepsilon+a_t$.
Because $F$ and the finite-channel drift are bounded, the changed martingale
is square-integrable; this does not require a uniform bound in the channel
rate. Ito's formula gives

$$
E_Q[N]_T
=E_QU_T^2-E_QU_0^2-2\varepsilon E_Q\int_0^T U_tdt
                         +2E_Q\int_0^T U_tdA_t
\le E_QU_T+2E_QA_T\le2(\delta_0+\varepsilon T).
$$

The compensator of this jump bracket is exactly the full, untruncated
$\Gamma_{K-J}F$ integral. All three final analytic bounds are independent
of $q_*$. Only existence of the finite equivalent change uses its possibly
large likelihood supremum.

For the tolerant rule, even pairing gives
$(1-2I)L_JF\ge-a\kappa_\omega$. Replacing the scalar compensation
$\varepsilon$ by $b=\varepsilon+a\kappa_\omega$ makes the same increasing
$A$ decomposition work. At a retained increment the signed second
difference is less than $-a\omega(w)$, whereas it is always at least
$-2U(v)$, since both receiving defects are nonnegative. Consequently
$U(v)>a\omega(w)/2$, exactly as stated.

## Source and interface checks

The source assumption is a pointwise $dt\otimes P$ bound, so finite
equivalence preserves it under $Q$. An old occupation-only source bound
would not justify that transfer; the candidate explicitly excludes this
substitution.

In CDT3, the actual changed law has the uniform defect estimate, integrated
source bound, full jump-energy bound, and unchanged sharp modulus required
by NBM. The NBM residual-copy statement uses a fixed additive amplitude no
larger than half the **retained** lower bound; choose it at most
$\lambda_0/2$. No common Markov semigroup or Markov uniqueness is needed for
these actual-law identities.

“Full energy” here means all jump sizes of the actual kernel $K-J$.
If a later argument requires the original-kernel energy as well, stable
comparability explicitly supplies

$$ \Gamma_KF\le(\Lambda/\lambda_0)\Gamma_{K-J}F. $$

This costs a structural factor but no finite-channel-rate factor.
The result does not bound the inward-sign channel's macroscopic reveal
current; that remains a separate mathematical obligation.
