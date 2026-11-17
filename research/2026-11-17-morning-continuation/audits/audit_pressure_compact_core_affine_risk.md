# Independent audit of compact-core affine-risk domination

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.

```text
CANDIDATE_VERSION: CCA27 v1, blob f88bee9d488a9030eff7947e557bec39240f2a27
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written reconstruction.
SCOPE_CHECKED_AND_NOT_CHECKED: Actual original eta-product colors; compact
 spatial birth; full natural law; actual normalized-color path p moment
 for p>2; buffered age; Student observation of any fixed coordinate
 projection of X; regression on FULL V. CCA1 and the stated OGC-dependent
 full-observation current corollary checked. No projected generator,
 shrinking-noise propagation, or target theorem is checked.
VERDICT: NO_GAP_FOUND
```

The complete frozen source was read and its hash was checked locally.
The author sent the proposed compact-core mechanism before the written
proof; this is therefore not a blind review. The reviewer authored OGC27,
whose full-observation current estimate is used only in CCA2/CCA10.
NML, MAL, and ZAF were read completely in this window. This is a scoped
written review, not formal verification.

## 1. Original-color covariance before truncation

For each original color with positive birth mass, normalization preserves
the eta receiver and its independence from the initial spatial/color
state. It also preserves the common actual row, because this is a
birth-measurable label and no future event is conditioned on.

NML's normalized full-path p moment is therefore uniform in the color
mass. With p>2, the fixed-width MAL conditional covariance can be
integrated by the total-covariance identity, giving a uniform strictly
positive unconditional covariance of FULL V. This step needs only one
fixed positive full-D observation width; it makes no inference from a
vanishing-noise floor and no inference about a projected Markov law.

## 2. Reconstructing covariance retention on the common core

Let K_R be the source's common phase core. Its complement implies
`sup_(s<=H)|V_s|>R` because X'=V and the initial X support is fixed.
For j=0,1,2,

    E_i[|V_t|^j 1_(K_R^c)]<=C R^(j-p)

with j=0 interpreted as probability. These are joint-path estimates;
independence at the current time is unnecessary.

For large R, a_i=P_i(K_R)>=1/2. Dividing the truncated first and second
moments by a_i changes them by at most their tail error plus a bounded
moment times `1-a_i`. Thus the normalized core mean differs from the
full mean by O(R^(1-p)), and its second moment differs by O(R^(2-p)).
The difference of the mean tensor squares is controlled by the first
error and uniformly bounded means. Hence

    ||Cov_i(V_t|K_R)-Cov_i(V_t)||<=C R^(2-p).

Since p>2, R can be chosen ONCE to retain half the fixed covariance
floor for both normalized colors and every time in the buffered strip.
The normalized core means stay uniformly bounded. The argument is
uniform even as either original color mass tends to zero.

This reconstructs the most fragile compactness step. A moment of order
exactly two, without uniform integrability, would not justify it; the
source correctly retains a strict p>2 premise.

## 3. Binary affine loss on the submeasure

The restricted mixture has mass M in [1/2,1], normalized color weights
q_i=pi_i a_i/M, within-color covariance W bounded below by a fixed
multiple of the identity, and a bounded mean difference Delta.
Completing the quadratic square or using the rank-one inverse gives

    inf_(a,b) int (I-a-b.V)^2 dnu_K
       = M q_0 q_1/[1+q_0 q_1 Delta^T W^(-1)Delta].

The denominator is uniformly bounded above, because q_0q_1<=1/4.
Also `M q_0q_1=pi_0pi_1 a_0a_1/M>=pi_0pi_1/4`.
Therefore the compact submeasure's affine risk is bounded below by
a structural constant times pi_0pi_1. This is before any output y
or any output-dependent optimizer is introduced.

## 4. Nonnegative loss domination precedes optimization

On the common core, the projected coordinate z=P_m x has a structural
bound R_X. For epsilon<=1,

    epsilon^2+|y-z|^2
       <=(2+2R_X^2)(1+|y|^2).

The exact Student normalization is the SAME in k_epsilon and k_1, so

    k_epsilon(y-z)
       >=(2+2R_X^2)^(-beta/2)
                           epsilon^(beta-m) k_1(y).

This is pointwise at every y. Its constant is uniformly positive for
beta in (m,B] with fixed finite B. The possible vanishing of the Student
normalization as beta decreases to m cancels in the ratio; integrating
k_1 later still gives exactly one for every beta>m. No uniform-limit
exchange is used.

For each fixed y and every affine coefficient pair (a,b), its complete
loss is at least the compact-core loss times this positive scalar.
Taking the infimum AFTER that inequality gives precisely CCA9. The
infimum is independently allowed at each output; it is never exchanged
with a weak limit or forced to use a common optimizer across y.
Integrating the lower bound gives

    R_epsilon>=c pi_0pi_1 epsilon^(beta-m).

The projection only reduces the bound on |P_m X|. Regression remains
on the full V throughout, so the proof does not need a partial-position
kinetic ledger or partial-row identification.

## 5. Current corollary and limitations

OGC3 applies under its declared FULL-observation assumptions and gives
an absolute current bound by
`C pi_0pi_1 epsilon^(-1-beta) Phi_sigma(epsilon)^(-1)`.
Dividing the new full-observation lower bound with m=d gives exactly

    C epsilon^(-1-2beta+d) Phi_sigma(epsilon)^(-1) R.

The negative feature damping remains in ZAF's collision inequality,
since neither compact-core domination nor OGC3 spends it. The zero-color
case is trivial and does not require division.

The source explicitly avoids transferring this current corollary to
partial observations without their own exact ledger. It also correctly
keeps the profile dependence in PFF: although the coarse lower-bound
constant is uniform as beta decreases to m, the independent noise
moment used by PFF then tends to its nonintegrable endpoint. A fixed-
profile fine theorem cannot be applied uniformly for that changing
profile without another proof.

No gap was found in the compact covariance retention, full-velocity
binary coercivity, nonnegative-kernel domination, beta-uniform constant,
or exact full-observation exponent. The result improves a fixed-noise
auxiliary bound and leaves the native observation/source gate open.

## Frozen dependencies

- NML v2: `4e3c82f3e99140dcb5623cce6f500514d923e758`.
- MAL26 v2: `339fb2fb8f461747a991a78c011f0af2b1660066`.
- ZAF26 v2: `d2c5c15fb8a85feff665ae64adb598835bb55ad9`.
- OGC27 v1: `afcce394657fe527c86dc3b62dce0d50c6df2ed9`.

The new compact-core proof is independent of OGC; that dependency enters
only the stated current corollary. Its source has not been edited by
this review.
