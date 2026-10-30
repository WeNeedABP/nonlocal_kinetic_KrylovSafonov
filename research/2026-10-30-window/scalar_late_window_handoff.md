# Scalar/source branch: late-window continuation point

Prepared 2026-10-30, observed 13:46 UTC, by /root/scalar_defect.
This is a local branch handoff, not the project's final checkpoint.
The authorized window remains fixed at 06:04:40--14:04:40 UTC.
The authoritative unrestricted Holder target is unchanged and unresolved.
The parent owns shared summaries, commits and pushes.

## Strongest late actual-law addition

[NPE](scalar_noisy_position_relative_entropy.md),
0629e97dc8f3dc0944b6c9b93819b0eb84f92ed8, proves for EVERY actual
predictable even stable row, arbitrary retained initial data and no
initial moments,

    KL(Law(J,X_h+epsilon G) || scalar comparison from same initial law)
                         <=C h^(1+sigma)epsilon^-sigma.

It scalarizes only marks above r by a finite likelihood, replaces the
remaining martingale in a proxy, and uses one augmented Gaussian density.
The exact unoptimized cost is h r^-sigma+h^3r^(2-sigma)/epsilon^2.
No finite full action is assumed. Recent birth cohorts inherit the bound
with h replaced by their maximum age delta; epsilon=delta costs O(delta).
The Gaussian is independently added at observation and cannot be absorbed
into the Gaussian birth velocity. The comparison reference is the
scalar-born cohort, not the original unsmoothed base population.

Independent audit: current_audit_noisy_position_relative_entropy.md,
6c68859141db5dd040625bab0bb7924296436d4e, NO_GAP_FOUND.

## Exact recent-source obligation

[RSE](scalar_recent_source_entropy_concentration.md),
27cfa85826d82e1dcf1447a959f7dddaac580156.
Its actual recent cohorts satisfy delta C_delta<=beta and their moment
matrices converge weakly to the full-rank Gaussian birth matrix times
lambda0. If lambda0 charges a PSH affine-hyperplane component, the base
densities d projection(C_delta)/d tau must concentrate a fixed amount
on arbitrarily tau-small fixed Borel sets. Their normalized relative
entropy tends to infinity, with no proved numerical divergence rate.

Independent audit: current_audit_recent_source_entropy.md,
2b24ed4be907c47d5d548f5c83f850b2096a9011, NO_GAP_FOUND.

[RTE](scalar_recent_base_transport_entropy_identity.md),
f7feeb2443fc758a98eab3fa57169c9739912b00, records the next precise
identity. After the SAME base smoothing and an equal static positive
background, put r=n/m, E=n log r-n+m and
F=K log r+(1-r)J. Then

    partial_t E+div F
       =(K-rJ).grad log r
          +log r (lambda0-lambda_age_delta)/delta
          +(1-r)lambda.

All sources here are the identically smoothed ones. The file retains
both time traces and the spatial boundary flux. The aged-source term
has no automatic favorable sign. Even if unregularized J=bm and K=bn,
the displayed smoothed commutator need not vanish. PSH's singular
component cannot simply be cut out and differentiated.

An ADDITIONAL common positive LINEAR spatial evolution representing
both the population and every actual birth cohort would imply
n_delta<=A m whenever lambda0<=A m. That would contradict RSE. The
common kinetic row/CVR continuation kernels do not supply this spatial
evolution. This is the exact remaining comparison/renormalization gate.

Independent audit: cutoff_audit_recent_base_transport_entropy.md,
d2dfaf8fde22bcfb3dcef1e27a6cf82b06e9db1f, NO_GAP_FOUND.

[RCV](scalar_recent_transport_covariance_debit.md),
83a68b57570be1a51812a4c9326978c6620226a7, gives the exact next payment
in a global monokinetic finite-second-moment subsystem. At the SAME
Gaussian observation,

    C=m_obs Cov(b,r0),
    |C|^2/n_obs<=m_obs Var(b)(1/delta-r).

Young's inequality pays the transport gradient by relative Fisher
information, but retains this conditional-variance debit. The common
heat convolution satisfies the exact perspective-entropy/Fisher identity,
with cutoff terms recorded. Full stable tails need not have the required
second moment, and fixed-prior variance decay has no uniform rate in
delta. Independent audit: current_audit_recent_transport_covariance.md,
9d828b895180987812e2138a23f5a34d5d4839c4, NO_GAP_FOUND.

## What the final scale probes rigorously exclude

[RAI](scalar_recent_age_information_scale_criterion.md),
ba014eaca171d25c7c966f021132501c2f0f05a8, gives the SAME-population
noisy risk certificate

    C R_beta(epsilon)/delta
                     +C delta^((1+sigma)/2)epsilon^(-sigma/2).

Its best value has order
(R_beta(epsilon)^(1+sigma)/epsilon^sigma)^(1/(3+sigma)).
Vanishing requires R_beta(epsilon)=o(epsilon^(sigma/(1+sigma))).
A Dini risk budget alone supplies no such power. The uniform-age proof
and its exact normalizations were audited in
cutoff_audit_recent_age_information_scale.md,
bba51cc08e0b040cddb71a239d04c295d54b1aed.

[AWD](scalar_arbitrary_age_weight_information_debit.md),
f7fc9e7500446c1ccf446d52b7e5ed6f6d27a1a5, credits fixed_cutoff's
refinement to ANY deterministic normalized age density w. If e is the
available total error mass and g=int_0^e w* is its worst weighted error,

    int h^p w(h)dh >=e^p(1-g)^(p+1)/[(p+1)g^p], p=1+sigma.

The same optimized exponent follows, including unbounded w. This is
only a numerical certificate obstruction; actual error-age correlations
are additional possible dynamics. Independent audit:
current_audit_arbitrary_age_information_debit.md,
faeb317e25d303e1ed9662cb129868b0c48dca12, NO_GAP_FOUND.

[RUD](scalar_recent_entropy_blur_counterdiagnostic.md),
753940e593f56534bca55b411898567d1c499deb, is a MEASURE-ONLY diagnostic.
Periodic microstrips give p_delta<=1/delta, weak limit equal to one
fixed uniform reference, and fixed arbitrarily small sets carrying all
late mass, while raw entropy diverges arbitrarily slowly and Gaussian
entropy at width delta against the SAME reference is at most delta^2.
It does not include an actual stable law or the birth matrix identity.
It prevents reversing the blurred entropy bound even after fixing its
denominator. Independent audit:
current_audit_recent_entropy_blur_diagnostic.md,
b93de501ad935eebfb533ece5fdb9a15e3c0d0c2, NO_GAP_FOUND.

[AID](scalar_age_integrated_entropy_blur_diagnostic.md),
dbbcffeb8970d270a5b89b1fad307523b8689a1c, additionally retains an
EXACT positive age integral C_delta=delta^-1 int_0^delta mu_h dh,
monotonicity of delta C_delta, and domination of the whole accumulated
young population by Q. The same fixed-set concentration, slow raw
entropy divergence and O(delta^2) blurred entropy persist. No actual
phase continuation or Gaussian birth matrix is constructed. Independent
audit: cutoff_audit_age_integrated_blur_diagnostic.md,
b1a410025c99bcd8ea86a0fcd027ca71b233a973, NO_GAP_FOUND.

## Other late independent checks completed

- GQA finite quadratic-action scalar Gram response:
  scalar_audit_scalar_gram_action.md,
  423c82035d19a7f96f9c299de0a77b0507382bfd.
- SJO small-shell joint spatial occupation response:
  scalar_audit_small_shell_joint_occupation.md,
  11376e508e3f2565d65ca4094c6ae21b1ffe6afe.
- CWA remaining-horizon weighted action entropy and canonical-prefix
  L2 telescope: scalar_audit_weighted_cascade_action.md,
  e40fe9889e00e2e97a66be5bb4d6f141f694921f.
- SRA exact source/action criterion, classical sigma=4/3 threshold,
  and matched-reference cost:
  scalar_audit_selector_reference_action.md,
  1ac4e8ec9d6d871e7472375aac42815cae13bf49.
- BSR balanced radial obstruction after arbitrary angular references:
  scalar_audit_balanced_selector_radial_remainder.md,
  12e17fc323c908185a80824c89d4592a25fc41c7.
- ASD ancient soft-selector scaling debt, including the general positive
  threshold product and loss of the uniform 1+O(alpha) sharp constant:
  scalar_audit_ancient_selector_scaling.md,
  fd28493bb614b2497dcb35890dcc0422fa8dc8db.

Each audit found no gap in the final stated scope and preserves its
unpaid premises. None supplies the unrestricted small-mark communication
step. Earlier branch results, including the critical/Osgood graph
theorems, noisy-position hyperplane estimate and dimension floor, are
already covered by the parent result map and their own frozen sources.

## Next executable research action

Work on RTE's exact actual source/transport system. Either establish a
uniform-integrability estimate for recent BASE cohorts from full stable
production, or derive the common positive spatial comparison for the
same cohorts. A proof must retain aged sources, time traces and the
measurable-normal transport commutator. Further improvements to separate
Gaussian observations or deterministic age weights alone do not address
that gate. No complete target proof or actual target counterexample was
obtained on this branch.

The original same-law scalar forward defect SPO also remains unproved.
NPE is an observed-law comparison whose bound has no vanishing alpha
at a fixed horizon and observation width; it must not be substituted
for that distinct forward-generator obligation.
