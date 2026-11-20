# Independent audit of canonical posterior regularisation on the actual source

Date: 20 November 2026. Reviewer: `/root`.

Reviewed source: `../notes/mollification_canonical_stein_posterior_source_regularisation.md`,
exact Git blob **02947652f34eff564b9bf1f3a42023f5bc3865c5** (PSR34 v2).
Read the complete UMR source `1f43e4e251e40b96d9b2bfac37e827fccf7dbe1f`
and its complete earlier review `ad452fbc42a39d79c3d62b8f8ba1083f8c3f5483`.
The previous PSR version `21780e87505514327c889c2502f7007e20e4ba83` is
preserved. This review covers the corrected version only.

Verdict: **NO_GAP in the canonical-bridge, per-row Gaussian-posterior,
exact-tested-source scope.** The tunable replacement P14--16 is supported.
It does not bound the remaining reduced history across incoming rows.

## A1. The recovered Markov theorem is stronger than an assumption

UMR identifies every stationary SDR joint weak limit with the canonical
semigroup by closed-form resolvent convergence and stationary finite-
dimensional distributions. Its all-parameter Borel statement and endpoint
attachment therefore apply to the EXISTING physical law used here. The
arithmetic height is its actual progressive conditional expectation, not
a substituted projection onto current state.

The broader earlier KW construction remains correct and still applies
without invoking UMR. UMR additionally identifies the specific bounded
endpoint payoff as a state semigroup function. Its entrance spectral-gap
estimate gives a deterministic conditional initial mean, so no hidden
germ curvature is removed without justification in this particular case.

## A2. A source-identification issue was corrected before this verdict

Continuity of the state path alone does not imply continuity of an
arbitrary Doob payoff process. The first PSR draft needed this point
before identifying nonlinear curvature with a quadratic-variation density.

The revised P2 supplies the missing justification. On compact state balls,
the speed density p and conductivity p tau are bounded above and below by
positive constants. Their symmetric strongly local form therefore has
local volume doubling and Poincare bounds. The local Harnack theorem and
its continuity consequence apply to the bounded semigroup solution away
from its terminal time. I checked the primary source directly:
Lierl--Saloff-Coste, [arXiv:1210.4586v2](https://arxiv.org/pdf/1210.4586),
Section 5.1, especially the paragraph before Theorem 5.2 and part (ii).
This is ordinary local elliptic/parabolic regularity on a compact ball,
not the unresolved kinetic theorem.

Thus the semigroup payoff has a locally continuous space-time version;
composition with the actual continuous path gives the continuous Doob
version on the open bridge. Its actual nonlinear birth is consequently
`F''(Y)d<Y>/2`, with no unpriced jump Bregman term. Classical continuous
endpoint heights and the entrance limit handle the two endpoints.

## A3. Weak form calculation of the actual energy and current

For `v_t=P_(-t)h` and bounded martingale `Y_t=v_t(Z_t)`, Markov conditioning
gives the exact increment-square identity displayed in P4. Moving the
semigroup onto the smooth test and differentiating in L2 yields

    int [v_t^2 L psi-2psi v_t L v_t]p
                  =int psi grad v_t.tau.grad v_t p.

Spectral calculus gives continuity of the form energies on compact
time intervals. The partition limit for the continuous bounded
martingale, first with smooth time/state tests and then by equality of
positive measures, identifies the projected bracket density. Testing
that measure by `F''(v_t)` is legitimate. No arbitrary rough stochastic
gradient representation is assumed.

The product calculation with a compact smooth state function likewise
gives cross-current `grad v_t.tau.grad phi`. The product belongs to the
operator domain: its weak generator consists of compactly supported
L2 terms `phi Lv_t`, `v_t Lphi` and `grad v_t.tau.grad phi`.
Dilation changes the bracket to `theta tau ds` and the spatial gradient
to the w gradient, giving exactly P2--3, including the factor one half
in B and the minus divergence sign in the current. This is source per
fraction ds, not per physical time.

## A4. Conditional Gaussian inequalities retain the incoming row

For a fixed incoming row j, multiplying its dilation marginal by the
independent Gaussian likelihood produces a bounded tilt of a Gaussian
with covariance

    R_j=[(theta_j s)^(-1)I+D^T Sigma^(-1)D]^(-1).

Completing the square confirms this without a phase or output core.
The tilt ratio is exactly bounded by `b0/a0`. Comparing the nonnegative
variational integrands for variance and entropy to the reference Gaussian
and back proves P8 with constants `C_tilt` and `2C_tilt` respectively.
No derivative of the rough tilt is taken.

The source conversion has the right normalization:

    |grad sqrt(F(U))|^2
                       =p/[4(p+1)] F''(U)|grad U|^2,
    B^O >=lambda_* Q/2 observation[p_s F''(U)|grad U|^2].

Since `kappa R_j=theta_j s kappa/(1+theta_j s kappa)<=1`, Poincare
gives exactly P9. The two-factor entropy inequality gives P12. The
transported theta_j and exogenous Q have not been identified; their
structural comparison is retained in lambda_*.

These Gaussian inequalities concern the RAW posterior for one incoming
row. They do not apply to an arbitrary mixture over rows or to a
height-weighted posterior. The source proof correctly multiplies by the
full actual output test only after obtaining the rowwise estimate.

## A5. Power means give a tunable fraction of the same tested source

For a probability rho and `m=E_rho f>0`, normalize f by m. Jensen under
the probability with density f/m gives

    log E_rho(f/m)^beta >=-(1-beta)Ent_rho(f)/m.

Exponentiation and `1-exp(-x)<=x` prove P11, with coefficient
`(1-beta)/beta`; no bounded likelihood-ratio assumption is needed.
The reduced per-row density is nonnegative and at most its original
density. After mixing rows, the exact inequality

    e-e_reduced <=2 sum_i T_i(full)(n_i-n_i_reduced)

retains the ORIGINAL first variations. Combining it with P12 gives

    Q kappa(E-E_beta)
       <= [2C_tilt p/((p+1)lambda_*)]
                               [(1-beta)/beta] S.

This confirms P14 and its explicit constant. With
`eta_p=1/[2(p+1)]`, the sufficient choice
`(1-beta)/beta<=lambda_*/(8c_mat C_tilt p)` spends at most half that
retained source. Any extra singular source remains positive.

Tonelli permits the original nonnegative mark/age/time integration.
At finite common height cap the actual tests are bounded; the stated
positive-limit procedure and fixed-lag dominator permit the declared
cap passage. No source is factored through a posterior expectation or
replaced by an unconditional capacity.

## A6. Exact remaining restriction

The reduced densities are nonlinear functions of the rowwise posterior;
they are not automatically a new physical law or a common linear
observation of a fixed prior. The action has only been bounded by them.
Their cross-row geometry and their own any proposed source testing must
be proved separately. P16 pays one part of the actual matrix history
at a tunably small cost; it leaves the reduced history and the distinct
incoming heat cost unresolved.
