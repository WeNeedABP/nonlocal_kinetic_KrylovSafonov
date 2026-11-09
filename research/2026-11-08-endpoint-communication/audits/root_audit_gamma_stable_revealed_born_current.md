# Reconstruction audit of the gamma-stable revealed born current

Date: 2026-11-09 UTC. Auditor: `/root`.

Verdict: **NO_GAP_FOUND in GSB's stated auxiliary scope**. The verified
current bound is for a revealed-bin instantaneous birth population.
It does not propagate birth scores through physical time and does not
bound the hidden-mixture or matrix-weighted posterior current.

The complete frozen candidate
`../notes/gamma_stable_receiver_dyadic_reveal_born_current.md` has Git
blob `cfb435dc4e0f691e35cec53661e0001c5776df42`.
Root originally suggested a gamma-stable dominating kernel; this audit
discloses that prior input. The formulas, dyadic reveal, risk-ordering
argument and countable-population construction were independently
recomputed here. It is not an independent rediscovery of that kernel.

## 1. Inputs and exact source representation

CBR and its matching audit were read completely at blobs
`5dd3b3572b229db29b7b87e036d95964a0d24507` and
`dfe0000fe98885c0797abdfbc2c80e3301c647e2`.
SSR, SLC, CAP and LHP were read at the versions listed in GSB.
The primary Hou--Zhang paper, arXiv:2410.18614v2, was independently
opened on 2026-11-09. Equation (1.2) is the ordinary stable density
comparison. Theorem 1.1, equations (1.13)--(1.14), bounds derivatives
of the additive kinetic density by the same positive profile that
lower-bounds the density. This supplies the relative scores for the
fixed copy. Integrating velocity derivatives over position supplies
the corresponding marginal stable bounds. No state-dependent heat
kernel theorem is imported.

For `0<a<min(1,2-sigma)`, splitting the gamma integral at
`|z/R|^sigma` and at one gives the small-radius singularity
`R^(-a)|z|^(a-d)`. The exponential gamma tail and its first moment
give the full stable outer tail. Thus `Gamma_R<=C R^sigma nu`, and
the actual lower stable floor contains a constant-rate additive
channel of rate `c_* R^(-sigma)` without changing the physical law.

Recomputing SSR's radial integral gives three different small-radius
regimes: a power for `sigma>1`, a logarithm for `sigma=1`, and a
bounded radial integral for `sigma<1`. Multiplication by `r^(1-d)`
then gives precisely GSB6 under the strict choice of `a`. In
particular the stronger `r^(1-d)` singularity below order one is
not mistakenly replaced by the fractional-potential exponent.
The bounded positive matrix mark in GSB8 multiplied by the true
normalized receiver density cancels `Gamma_R` and produces exactly
`R^(sigma-2) J_R`. The mark remains latent and can depend on the
actual predictable row. Pointwise ellipticity of the mark is not
claimed or needed.

## 2. The revealed-bin birth estimate

The gamma probabilities satisfy a geometric bound at negative
indices and a faster bound at positive indices. Both `sum q_j=1`
and `sum sqrt(q_j)<infinity` follow. Conditional marking of an
already accepted additive jump gives the compensator
`kappa_R q_j Gamma_(R,j) dz dt`, retaining the original physical
future and tag filtration.

Within one dyadic bin, stable densities and their first two relative
vertical scores are comparable at the same scale. Convolution with
an arbitrary tagged phase prior preserves these bounds. Derivatives
can also fall on the independent joint kinetic copy, so the improved
scale is the maximum of the two scales. CBR's logistic Hessian
calculation therefore applies without its product-prior restriction:
that restriction was only used to provide the vertical convolution
factor. The original latent even coefficient remains attached.

Small marks in the completed-square majorant give
`C b^2(1-b)^2 |w|^2/rho_j^2`; large marks give
`C b^2(1-b)^2`. Full stable integration proves GSB14.

The normalized averaging step is valid and is essential. The risk
`r(u)` of an additional stable velocity convolution is nondecreasing
in `u` by conditional-variance monotonicity. Componentwise stable
density comparison transfers to risk because `xy/(x+y)` is positive,
homogeneous and increasing in each input. For the probability weights
`q_j`, expanding the double covariance sum shows that a nondecreasing
sequence and a nonincreasing sequence have nonpositive covariance.
At each `tau>0` the latter sequence is bounded by `1/tau`, so the
countable limit is justified. This proves GSB16 with the comparison
constants retained. Tonelli and the gamma law's finite absolute
logarithmic moment prove GSB17, including its behavior at zero copy.
This argument concerns the observer who sees the discrete bin.

## 3. Paying the reveal in an actual cohort population

For each bin the CAP count has deterministic rate `kappa_R q_j`.
The compensated-count weight has lower bound `vartheta`, conditional
mean one, and the stated quadratic variance. Summing its L1 errors
with the actual weights `q_j` gives exactly the finite
`kappa_R^(-1/2) sum sqrt(q_j)` allowance. The label is independent
only in the ordinary comparison population; no independence from
the actual descendant phase is asserted.

The unlabelled sum of weights is the original single-channel CAP
weight. Thus its physical moments and raw-profile budget are those
of that actual aggregate. The gamma kernel has uniform sub-sigma
moments for `R<=1` and is dominated by `C R^sigma nu`, so the stated
fixed-horizon and explicitly controlled long-history interfaces
retain uniform constants in `R`.

The source in each bin preserves `X,I,J`. The spatial reaction is
therefore exactly zero. The full-phase source square is incoming
error minus true POSTbirth error; the ordinary floor pays its
positive part by `f r/vartheta`. This uses no copied-channel
commutation assumption. Perspective information is one-Lipschitz
in colored total variation. Applying the bound to both the revealed
and hidden observations gives the `2 delta_R` reveal allowance.

At fixed positive copy floor, the full-phase currents have a uniform
relative-score bound depending only on that floor and their total
mass. The spatial flux cutoffs use the aggregate actual local-moment
bound, since the label sums recover the aggregate positive weight.
Thus finite-bin approximations followed by summation justify the
countable revealed current. Only then are output cutoffs and the
physical lower face removed in the inherited CAP/LHP order. Every
physical and copy face, including the nonzero late initial face,
is retained. The comparison transfers the complete signed spatial
current, not its positive part.

## 4. Remaining mathematical requirement

A positive-age descendant need not retain any birth convolution
factor. LSR supplies an explicit warning against such propagation.
Nor does the bounded tensor mark preserve the unweighted birth
scores. GSB pays the discrete reveal for its constructed actual
population and proves a useful birth-only estimate. A signed
temporal identity linking this estimate to the native covariance
current remains to be proved. The unrestricted target is open.
