# Independent audit of CBO36

21 November 2026. Reviewer: `/root`.

**NO_GAP_FOUND in the stated conditional common-receiver theorem.**
Source: `../notes/direct_common_receiver_log_scale_brier_overlap.md`,
Git blob `cff69f993c07d0d5ea11845a2d0d7746cfda86fd`.
This is a written mathematical audit, not formal verification or a
resolution of the target Hölder problem.

## Exact carrier and coupling

The inputs are finite actual receiver measures beta_i with identical
receiving-velocity density rho, finite actual auxiliary-height first
moments, and the stated native same-time separation on one legal compact.
The latter is an essential hypothesis. The theorem does not derive it
from arbitrary finite-height semimartingales.

The common-output measure has mass min(m_0,m_1) at each observed y.
Its two independent spatial posterior factors are legitimate whenever
both observed masses are positive; the product has zero mass otherwise.
Drawing one shared u from rho and subsequently each actual conditional
height retains the possibly arbitrary velocity/height correlation. It
does not couple physical event times or future trajectories.

Integrating the opposite posterior and its height kernel gives the
displayed marginal beta_i times the integral of K_e(y-x_i)g_e/m_i.
Since 0<=g_e/m_i<=1, this factor is at most one. The same computation
before the height draw gives the exact noise-tail domination. These two
submeasure statements justify both height and observer tail bounds; no
pointwise lower bound on m_i and no singular-density division estimate
is being imported. Standard disintegration on the displayed Euclidean
and nonnegative-height spaces suffices. Exceptional sets where a native
height trace fails have zero mass under this coupling by marginal
domination and the shared-rho Fubini construction.

## Quantitative log-scale estimate

At e=(r_*/4)exp(-tau), retaining |x_i-y|<=(r_*/4)exp(-tau/2)
implies |x_0-x_1|<=(r_*/2)exp(-tau/2). The assumed spatial
logarithmic separation therefore yields, for tau>=4C,
h_0+h_1>=tau/(4C), hence at least one h_i>=tau/(8C).
The discarded observer events cost the full noise tail at exp(tau/2),
not a truncated or renormalized observation law. All numerical factors
in CBO14--CBO15 have the correct direction.

Integrating the actual height tails gives 8C(Q_0+Q_1) exactly by
layer cake; integrating the observer tails gives 2(M_0+M_1)E log_+|Z|.
The initial log-scale interval has length 4C and overlap bounded by
min(M_0,M_1). This proves CBO7. Integrating only above L>=4C gives
the positive-part tails in CBO8 with the stated thresholds. In
particular its vanishing for each fixed source follows from integrable
heights. The text correctly refuses to infer a family-uniform vanishing
tail merely from uniform first-moment bounds.

The pointwise comparison B<=min(m_0,m_1)<=2B is elementary and valid
also at zero masses. Thus both Brier and maximal overlap have the paid
logarithmic integral. The result is genuinely stronger than an estimate
of independent near-pair mass: posterior marginal domination avoids an
extraneous inverse-volume factor from a kernel supremum.

## What the estimate does not establish

The proof pays an unnormalized log-scale overlap integral. It supplies
neither a lower overlap at arbitrarily small scales nor a normalized
current bound. A finite total error need not be smaller than a coarse
positive quantity. Actual descendant/source multiplicities and all
physical-time faces of a proposed current identity remain to be paid.

Restricted source measures may be compared with the same original
carrier on fixed bounded sending-height and velocity sets, where the
predictable rate has a positive lower bound. This is a measure
comparison with explicit restriction and constant, not a change of the
future law and not an unrestricted occupation-density result.

The native geometric premise, true exterior terms and HSP trace scope
remain indispensable. No exceptional crossing trace, exact-position
velocity covariance, Shannon-entropy integral or full target conclusion
is implied by this audit.
