# Independent audit of DPR31 and RSD31

Date: 2026-11-18 UTC. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the stated full-mark covariance and fixed-stop
raw-decoder reductions.** This is not a proof of the remaining signed
current, or of the unrestricted target.

Reviewed complete versions:

- DPR31 v1, `alternative_full_mark_spatial_decoder_current.md`,
  `8fffd84eac1e9846ef013debff117f4dd7e8b3d8`.
- RSD31 v1, `alternative_raw_spatial_decoder_curvature_payment.md`,
  `fc8131805ff7dabcd6d338bf02a560eee7029f52` (preserved).
- RSD31 v2, same current path,
  `7b16e55cb77dec90364c72eb79e4cc06d76b359c`.

The source chain is the actual CPB/NFC law, NVD31's full receiving
estimate, EMB31's complete mass-padded current, and either TKH or FSO31
v3. Those exact source versions and hypotheses are specified in the
reviewed notes. I have separately reconstructed EMB and FSO and read
the complete NPS31 v2 surplus identity, hash
`87b9882d9ab2856a3018073cb36517b88e208382`, used in RSD's refined ledger.

## 1. Full marks and the output-dependent convention

For a bounded mark-independent field F_y, evenness of q pairs the
directed increment of the posterior into its second increment while
leaving F_y at the same output. The observer relative second derivative
bound gives

    |delta_w^2 u| <= C min(1, |w|^2 r^(-2/sigma)).

Its full stable integral is C/r. The covariance estimate
`|Cov(F-J,q)|<=2q_1 E|F-J|` therefore proves DPR5 on the complete mark
set. This does not translate or differentiate the receiving field.
In particular the special output-dependent field `f(t,X,y_v)` has
precisely DPR4's paired directed convention. I checked that the note
does not assign it the ordinary translated-product representation.

The full velocity receiving square is at most `C r a_f(t)`. Cauchy
under the actual observation and then in physical time gives
`C[alpha L_f+sqrt(alpha L_f)]`, with the classical limit first at fixed
parameters. This removes the older NVD mark cutoff without an omitted
small-mark remainder. The bounded fixed flattened decoder is also
valid: compact comparison costs `(1+M)^(d+sigma)`, the original tail
costs `M^(-beta)`, and time Cauchy costs `r_f^(-1/2)`. The exact condition
`epsilon(d+sigma)+sigma K<1` makes all displayed errors vanish.
This flattened decoder has no coefficient-one sharp modulus claim.

## 2. Raw pair curvature and sharp constants

For a compact live sender, write the exact pair as
`W(c)+W(2v-c)-2W(v)`. The compact lower range bound for color zero,
and upper range bound for color one, separately give RSD6. Both the
absolute value and the reflected receiver are necessary. Integrating
against chi is legitimate because its bounded compact density is
dominated by `C_M |c-v|^(-d-sigma)`. This proves the LINEAR curvature
bound RSD7, rather than merely a square-root Dirichlet estimate.

Clipping after the average is nonexpansive, fixes the two bits up to
the stated alpha-squared regularization, and preserves the sharp
same-time modulus with coefficient one. I checked v2's additional
spacetime statement: the common receiving velocity gives the exact
shear `x-y-(t-s)c`; averaging the inherited STE bound and then applying
the same clipping is valid. On a fixed compact receiving support the
extra fixed metric factor is raised to alpha, so the Euclidean
spacetime constant is `1+O(alpha)`, not a fixed slope loss. The finite
stage residual is retained until the classical limit. The logarithmic
near-bit separation follows from `-log(1-e)<=2e` for `e<=1/2`.

## 3. Genuine stop, source absorption, and faces

The additional event is the FIRST actual velocity exit from a fixed
ball. Splitting large marks and the compensated inner martingale
proves its `C M^(-sigma)` probability bound, uniformly in the native
stage. There is no conditioning of the law. All weighted priors and
posteriors are recomputed on its live subpopulation, and q stays at
the actual sender. Compactness before this stop also justifies every
reflected receiving value used in the raw estimate.

Substitution into DPR5 yields RSD10. Its direct integral is bounded
by `C_M alpha/r_f+C_M alpha L_f`. More precisely EMB's
`S_N >= c(theta/alpha) A integral h A_W dmu^M` absorbs the first
term pointwise with a fraction `C_M alpha/(theta r_f)`. This tends to
zero at every fixed floor with `0<sigma K<1`. The other terms integrate
to zero. No part of the retained half physical square, half exponential
source, or NPS output surplus is spent in this replacement.

The new exit secant is at most `(A+1)` times the TRUE receiving h
mass, and h<=1 globally. It is consequently paid ONCE by
`C(A+1) M^(-sigma)`, with no observation-age logarithm. The entrance
prior is unchanged; the fine Brier bound is preserved under removal
of sources. Choosing M large first, then fixing M and the floor,
taking the classical limit, and finally alpha to zero is noncircular.

The faces remain those of the immutable-bit functional. Neither an
arbitrary-time raw decoder face nor a bound on absolute material
variation is inferred from ordinary-time curvature. These restrictions
are explicit in RSD Section 6 and are essential to this verdict.

## 4. Exact unresolved item

The surviving quantity is the signed full-mark covariance of the
single raw spatial decoder with the original coefficient, together
with EMB's retained physical square, native curvature, exponential
source, and NPS surplus, on the SAME truly stopped law. Its integrated
lower bound is unproved. The reviewed notes supply a sharper
conditional reduction, not a solution or a counterexample.
