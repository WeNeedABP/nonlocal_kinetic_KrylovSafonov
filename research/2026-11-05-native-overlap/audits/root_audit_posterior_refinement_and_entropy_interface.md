# Independent audit of the shorter-history refinement and entropy costs

Date: 2026-11-06. Auditor: `/root`.
Candidates:

- `../notes/krylov_actual_short_history_posterior_refinement.md` (NVR),
  frozen `562040d0c65f09d34b1183e525e33b332960231e`.
- `../notes/krylov_actual_projected_gain_entropy_interface.md` (NFI),
  frozen `929e24ea5cae006c57b09ac67152d2c556bfd95d`.

Verdict: **NO_GAP_FOUND in the stated refinement and interface ledger.**
Both candidates were read completely. NVP and NPI have adjacent independent
root reconstructions. KCR's exact sum and FHB's information/comparison
identities were read at their cited frozen versions. This is not an audit
of a new native overlap theorem or a uniform entropy assertion.

## NVR: the shorter conditioning age is legitimate

The Gaussian likelihood envelope over the unit latent ball has bounded
integral. Conditional PTC at age a therefore costs
`C epsilon^beta (h/a)^(beta/sigma)`, while only the probability of
leaving that unit ball remains. For the position observation the
maximal increment estimate gives exactly
`C a^(1+sigma)/(h h^(1/sigma))^sigma=C(a/h)^(1+sigma)`.
Balancing these two terms gives NVR7. The chosen a<=h also makes
the requested velocity slab no larger than the shorter-age scale,
so the prior estimate is used in its stated range.

For the focal observation the deterministic coefficient of the
terminal velocity increment remains h, not a. Its normalized size
is bounded by twice the velocity maximum divided by rho, giving
the tail C a/h. The normalized full KCR observation has the same
tail and the unchanged uniformly positive Gaussian covariance from
NVP13. Balancing gives `beta sigma/(beta+sigma)` in both cases.
The inequalities comparing these exponents with the previous
dimension-dependent ones follow from beta<1<=d.

Conditional on the older history, the unnormalized observed measure
is the conditional mixture of the measures conditioned on the newer
history. The observed slab-concentration functional is convex in
that measure. Thus forgetting the extra history preserves the
uniform bound without changing the observation or its posterior.
Terminal path weights at most one retain the submeasure domination
and need only be independent of the added noise, as stated.

Pair energies and covariance tails reuse the exact NVP layer-cake
and Markov arguments with the improved exponent. Their physical
scale is still rho, so neither the determinant scale nor NPI's
power of rho improves.

## NFI: transfer and the two interface checks

The fine Gaussian's spatial marginal has covariance a fixed multiple
of ell squared. Its conditional velocity covariance is a fixed
positive multiple of rho squared, by the block Schur complement.
Thus its conditional velocity density is at most C rho^(-d).
Integrating the latent measure gives `q<=C rho^(-d)n` pointwise.
Raising to p-1 and integrating q proves NFI3, including its extra
factor rho^(-d(p-1)). NPI then gives the fine phase exponent 3d,
not the projected exponent 2d. The positive-entropy estimate follows
from the same pointwise bound without negative-entropy assumptions.

KCR4 contains `rho^(1-1/p)` times the fine-phase Lp power. An input
with exponent a(p-1) therefore gives band exponent
`(p-1)(1/p-a)`. With a=3d it is negative for every p>1.
This verifies only the insufficiency of this upper estimate; it
does not claim that the actual sum diverges. The fixed positive
physical-time buffer is correctly kept separate from the auxiliary
age in applying the bound.

FHB12 and FHB15 give `I_h=E(K_h)-E(p_h)` and
`-partial_h I_h=Q/h-D_h(p_h)`. FHB10 and FHB14 retain the
full-source adverse term. An upper ceiling for observed entropy
does not upper-bound that adverse information loss, and it cannot
replace Q/h in the identity. The two notes also correctly keep
the different observation kernels and stopping/weight scopes
separate. A logarithmic Shannon ceiling does not imply the fixed
superlinear relative bound required by the other interface.

The strengthened posterior statement is an actual-law result. Its
use for the exact target still needs a paid multiscale or signed
source estimate that is absent from these candidates.
