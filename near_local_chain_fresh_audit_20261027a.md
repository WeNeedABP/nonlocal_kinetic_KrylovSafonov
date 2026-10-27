# Fresh audit of the saved near-local exact-target chain

Date: 2026-10-27. Reviewer: `/root/near_local_audit`, a separately
spawned worker in the newly authorized research window.

CANDIDATE_VERSION: the main-branch NLB, VP and NTC sources recovered
from commit 6612122f04d0fb6c9613e2093ce3c4e904ce10ac.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: source reconstruction by a separate
LLM worker, with direct inspection of the cited primary source. This is
neither formal verification nor an independent reproof of that source.

SCOPE_CHECKED_AND_NOT_CHECKED: the weighted blowup, exterior tails,
local viscosity bridge, one-sided time geometry, and return to the exact
original domain. No claim about arbitrary lower orders was checked as a
theorem, since no such proof is present.

VERDICT: NO_GAP_FOUND in the stated proper near-local theorem.

## Reconstruction

The weighted pair selection gives both compactness and polynomial
growth after division by a possibly small amplitude. The tail bound
outside the expanding classical region is not dropped: the amplitude
inequality makes its contribution at most
`C(2-sigma_n)M_n^(-1)R_n^(alpha-sigma_n)`. For the fixed test-radius
tail, alpha<sigma_* and the factor 2-sigma_n give uniform disappearance.
Consequently the limiting contact inequality is local. The angular
matrix family is contained in the full Pucci class with ellipticity
constants `|S^(d-1)|lambda/(2d)` and
`|S^(d-1)|Lambda/(2d)`; equality with that full family is unnecessary.

The left-translation inf convolution in VP2 commutes with T and D_v.
Its Euclidean semiconcavity yields an a.e. Alexandrov Hessian and a
negative singular Hessian measure. After ordinary mollification, the
positive Pucci residual tends to zero a.e. and is uniformly bounded
for each fixed inf-convolution parameter. This is enough for finite-p
residual convergence and the uniform Krylov estimate. No convergence
of the full Hessian in Lp is needed or asserted.

The feedback matrix A_tau is smooth and stays in the allowed ellipticity
range. The selected diffusion varies between approximants, but only a
uniform hitting lower bound and uniform residual-payment bound are
passed to the limit. A selected limiting diffusion is not required.
Applying weak Harnack to both u-m and M-u then gives Pucci oscillation
decay without a fixed common linear coefficient.

## Most fragile step: the earliest-time geometry

Primary source inspected directly: Hao--Zhang, *Harnack estimates for
nondivergence kinetic equations*, arXiv:2609.15534v1,
https://arxiv.org/html/2609.15534v1 . Theorem 2.8 supplies uniform finite-p
occupation control; Lemmas 2.13--2.14 give the required link hitting
bounds. The use here concerns smooth selected diffusions with zero
velocity drift, within those hypotheses.

The four-step proof of its Lemma 4.4 uses the source sets K_0, the m-step
backward stacks, the dyadic K_j, and the final fixed earlier cylinder.
Their earliest times after the displayed transformations are,
respectively, at least -2, at least -(m+2), greater than -9, and the
earliest time of the final cylinder. Moving that final cylinder to
`[-S-1,-S] x B_1 x B_1`, S>=m+10, preserves its uniform link to the last
dyadic target: the time gap stays positive, the target interior radius
stays bounded below, and all diameters stay bounded by constants
depending only on fixed S.

Each actual diffusion begins at its source time and then increases
time deterministically. Thus truncating the auxiliary outer domains
below -S-1-eta changes no relevant path or exit event, while the
occupation estimate depends on the future time span, not on eta.
The semiconcave approximation may use a shrinking earlier margin, but
its parameters are sent to zero before the uniform estimate is used.
After translating the earliest source time to zero, the contracted
set contains the whole forward unit cylinder. This is sufficient for
the fixed-cap ancient Liouville statement after time/space reversal.

## Exact-domain check and limitations

NTC's time factor `(2-sigma)rho^sigma` and spatial factor equal to this
time factor times rho preserve the transport coefficient and produce
exactly the normalized collision factor 2-sigma. The displayed margins
fit every target-core center in the original domain when sigma is in
the chosen near-local band above one. The whole-velocity strip is
preserved. Essential norms are handled by the stated clipping/Fubini
and continuous-inner-integral argument, rather than by selecting values
of h at a contact point. Caps strictly below the final time remove any
need for a structural derivative bound there.

No new material issue was found. The near-local threshold remains
existential and contrast-dependent. A uniform estimate for a fixed
lower order, and the continuous nonlocal viscosity Liouville premise
needed by order continuation, remain unproved. The source paper's
strong-solution theorem is not itself being called a viscosity theorem.

## Follow-up produced in this audit

`all_order_positive_diffusion_crossover_20261027a.md` gives an auxiliary
all-order estimate when a positive local velocity diffusion is present,
including explicit crossover scaling. Its constants can deteriorate
as that diffusion vanishes, so it supplies no missing zero-diffusion
premise.
