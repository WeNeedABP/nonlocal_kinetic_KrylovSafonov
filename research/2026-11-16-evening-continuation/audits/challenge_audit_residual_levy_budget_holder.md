# Independent written audit of the residual Lévy-budget Hölder theorem

CANDIDATE_VERSION: RLC26 v2,
`notes/fourier_residual_levy_budget_holder.md`, Git blob
`b948320a7ef93ad5694196090b8147dc32f5fbaf`.
The original v1 blob `046178856105a560ddaee398738d0add6b52f92d`
is preserved at `versions/fourier_residual_levy_budget_holder_v1.md`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-worker written mathematical
reconstruction by `/root/challenge_geometry`, 16 November 2026. I did
not author the candidate. Root requested the audit and disclosed a
preliminary favorable assessment, which was not used as evidence. I
read the complete candidate, exact target and procedure, the full SH
and TR proofs, and their relevant full written reviews. I independently
reconstructed all changed interfaces and the imported localization.
During review I identified the example qualification corrected in v2,
then checked the exact v1-to-v2 diff and hashes. This is neither blinded
expert review nor formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the full RLC26 proper-class theorem under
the additional small residual budget RLC1; its small-mark-only version,
positive-symbol equivalence, and the stated moving-band example. The
classical scope is the repository's explicit local C1 in (t,x), C2 in
v, with continuous interior derivatives and bounded measurable exterior
velocity values. Full tails and essential norms are retained. No
unrestricted-contrast theorem, limiting rough-law existence/uniqueness,
signed-symbol substitute, or uniform density estimate is established.

VERDICT: **NO_GAP_FOUND** in the frozen v2 statement at that scope.

ISSUES: v1's §8 said that full-amplitude activity in infinitely many
negative log-radius cells forces an infinite square-Dini remainder.
That is insufficient when widths or angular fractions are summable.
The corrected example uses the same positive width omega and full
angular sphere in every negative cell, making the logarithmic integral
diverge. The abstract theorem and its proof were unaffected. The exact
revision also explicitly retains the limitation of this example claim.
No remaining material gap was found in this written review.

MOST_FRAGILE_STEP_RECONSTRUCTED: the actual/reference discrepancy is a
signed common-proposal process whose predictable **absolute discrepancy**
Lévy budget is the assumed small quantity. It is symmetric at each
pre-jump base even when its sign changes with state and mark. The full
actual cutoff law then has qualitative occupation absolute continuity
by conditioning on its last **proposed** jump and using the truncated
additive small-mark noise afterwards. These two facts permit the
original a.e. classical equation and the SH own-exit telescope, without
an extremal selector or a rough limiting martingale problem.

SOURCE_AND_HYPOTHESIS_CHECKS: exact source versions read and hashed:

- SH main proof, `research/legacy-root/notes/undated/small_contrast_holder.md`,
  `7aef75dccbcd68275be69ba320bcf6bf25f04c4b` (status-bearing version of
  the unchanged SH1--SH6 proof).
- SH independent review,
  `research/legacy-root/notes/undated/small_contrast_independent_audit.md`,
  `4176efe66d8c2d2ed047a287c9c049930e76fc2f`.
- TR main proof,
  `research/legacy-root/notes/undated/time_dependent_reference_holder.md`,
  `637abb483ddb16c1a524b6b7055de737e41ed35e`.
- TR review, `research/legacy-root/notes/undated/time_reference_audit.md`,
  `6f247f8b957a43fa22f8c14b8829443b492f9c09`.
- EDH1.2 and EAD1.2 were read directly in their exact repository files
  to check the example distinction. Their square-Dini weight is
  `|w|^(-d)dw` near zero, not the residual Lévy weight in RLC1.

The only probabilistic inputs needed beyond the written derivations
are compensated Poisson construction, the square-integrable martingale
maximal inequality, conditional distributions on standard Borel spaces,
and the classical stopped jump formula. Their uses are checked below.

## 1. Representatives and normalization

The transformation `(t,x,v)->(lambda t,lambda x,v)` divides the kinetic
equation and every row by lambda. It changes fixed interior margins
only by allowed structural parameters. The normalized budget is

    sup_R R^sigma int min(1,|w|^2/R^2)|q-a|nu <=delta.

Both repaired rows are Borel, even, and in `[1,A]`, `A=Lambda/lambda`.
For each base the budget integrals are continuous in positive R, by
domination on compact R intervals with a multiple of
`min(1,|w|^2)nu`; rational R therefore detects the full budget.
Replacing q by a on its base-null bad set gives the necessary pointwise
process bounds and preserves every fixed classical operator almost
everywhere by Fubini. No later argument assumes pointwise equation
preservation on that bad set.

## 2. The signed common-proposal discrepancy

At fixed eta, proposals on `|w|>eta` have finite deterministic rate
and independent uniform marks. Interlacing them with the independent
additive small-mark path is a literal measurable construction. It
uses q at the actual pre-jump state and a at the same time and physical
mark for the two acceptance thresholds.

At a pre-jump base the difference increment is either zero or
`sign(q-a)w`, with nonzero intensity `|q-a|nu(dw)`. Because q-a is
even, both its magnitude and its sign agree at w and -w. The image
increment measure is symmetric, and all bounded-annulus compensators
of the velocity difference vanish. This remains true for arbitrary
predictable state dependence; it does not require that the actual
process and the reference be independent, or that the discrepancy be
a nonnegative residual coefficient.

RLC3 follows by retaining the large-mark and small-mark portions of
the nonnegative budget integrand separately. Split the discrepancy at
R/2. Its large-jump count is bounded by `C delta tau R^(-sigma)`;
the small compensated part has bracket at most
`C delta tau R^(2-sigma)`. The vector L2 maximal bound proves RLC4.
No large-tail moment is used. Integrating the tail at the crossover
`R=(C delta tau)^(1/sigma)` gives RLC5 for all `0<p<sigma`.

Since the position discrepancy is the time integral of the velocity
discrepancy, its contribution to the fractional kinetic cost uses
`p=gamma/(1+sigma)`. The velocity contribution uses `p=gamma`.
Both powers are less than sigma. The two time powers are exactly
`tau^(gamma/sigma)`, and for `delta<=1` both are bounded by the smaller
delta exponent `b=gamma/[sigma(1+sigma)]`. This checks RLC6.

## 3. Reference coupling and constants

The deterministic additive reference splits as the coefficient-one
stable driver and an independent driver of multiplier a-1. Under a
common realization of the latter endpoint, all translation-invariant
cost differences cancel it. Thus RLC7 does not pay the remainder's
size and introduces no A into its contraction constant.

The SH stable-core weighted derivative proof was reconstructed: after
removing marks larger than one, the characteristic exponent has the
same coercive high-frequency lower bound up to an additive constant.
Every frequency derivative of its characteristic function decreases
rapidly, because the first derivative uses sine cancellation and all
higher bounded-mark moments are finite. Its density derivatives are
Schwartz. The large endpoint jumps form a compound Poisson variable
with finite fractional kinetic moment since gamma<sigma. Convolution
gives the weighted derivative bound used in maximal translation coupling.

With `tau=L r^sigma`, the normalized displacement of the two stable
endpoints is `O(L^(-1/sigma))`; scaling the gamma-cost back gives
`C L^((gamma-1)/sigma)r^gamma`. Gluing the two actual/reference
couplings adds `C delta^b L^(gamma/sigma)r^gamma`. First choosing L,
then delta, makes the sum at most one half. This order proves the
threshold independent of A. Actual path maximal bounds and local
constants still depend on A, as explicitly permitted.

The full marginal path lift uses conditional distributions over the
coupled reference endpoints. Explicit Borel construction gives Borel
path kernels; measurable disintegration on standard Borel path spaces
then permits iteration at block starts. No within-block joint
martingale or coadaptedness assertion is necessary.

## 4. Last-proposed density for the changed small-mark baseline

Fix eta and a deterministic positive elapsed time. Condition on the
complete independent finite proposal configuration, including uniforms.
Its last proposed time u is strictly before the terminal time almost
surely. The post-u state is determined by the small-driver history up
to u and conditioned proposal data. No acceptance decision observes
small-driver increments after u.

After u the remaining noise is exactly the truncated additive driver.
For every positive length l, its kinetic characteristic exponent is

    Psi_small(xi,eta_freq)
      =Psi_full(xi,eta_freq)-Psi_removed(xi,eta_freq),

where `0<=Psi_removed<=C A l eta^(-sigma)`. The stable lower reserve
bounds Psi_full below by a positive l-dependent multiple of the
Euclidean frequency norm to power sigma; equivalently rescale to a
unit kinetic interval and use positivity of the affine-frequency
integral. Hence `exp(-Psi_small)` is integrable, despite the possibly
very large multiplicative constant at small l or eta. Fourier
inversion gives an absolutely continuous endpoint law. Qualitative
absolute continuity survives mixtures over the post-u state and the
proposal configuration, including the no-proposal case u=0.

This correctly conditions on the last proposed time, not the last
accepted time. Full spacetime occupation is therefore absolutely
continuous by Fubini/Tonelli, and own-stopped occupation is dominated
by it. No uniform density norm or convergence of these densities is
needed in the proof.

## 5. Original classical equation, own exits, and the infinite iteration

Exterior clipping changes f only on an essential-null set and leaves
all interior values unchanged by continuity. Fubini preserves collision
integrals at almost every base. A smooth velocity cutoff supported
strictly inside B1 yields the compact-velocity classical test G; its
separated tail error is at most a structural multiple of Lambda M.
The repaired equation may fail on a base-null set, but the actual
cutoff process has zero occupation there by the previous section.

At a fixed comparison compact, even second differences and the original
stable upper bound give `e_eta<=C_G A eta^(2-sigma)`. The classical
own-stopped Dynkin formula therefore gives both one-sided inequalities
in RLC11 for the **same** actual q_eta row. It uses no Pucci selector
which might violate the residual budget. Spatial/time cutoffs outside
the stopping region justify the global formula without changing any
relevant collision value.

I rechecked SH3's use of the noncoadapted path coupling. Only the
joint past at each block start is conditioned on. Each marginal stops
at its own ambient exit; summing its two Lyapunov inequalities first,
and splitting into failure/survival branches afterwards, telescopes
the nonnegative surviving potential. Together with geometric
contraction of expected `r_n^gamma`, this bounds distance failure,
time failure, ambient failure, and total planned duration by
`C r_0^gamma`. The constant may depend on A.

On an infinite nonfailed chain, summability of `r_n^gamma` and the
full-law velocity maximal moments imply summability of fractional
block suprema. Since gamma<1, velocity endpoints converge. Positions
converge because ambient velocities and total time are bounded. The
two limiting phase points coincide, and the closed ambient/time
allowance stays in the interior. Uniform continuity of the fixed G
removes the remaining endpoint difference. There is no need to define
a rough process at the accumulation time.

Taking the finite-block limit first and eta down to zero afterwards
removes the individual Hessian constant only through e_eta. The
uniform spatial/velocity modulus follows. SH6's single-process time
comparison uses the same own-exit identity, bounded initial velocity,
and the stable maximal moments; its weakest exponent is
`gamma/(1+sigma)`. Thus the asserted Euclidean exponent and constants
have the stated dependencies.

## 6. Additional variants and precise limits

For the small-mark-only variant, replacing q by a on marks larger
than one makes the full RLC budget hold: for R>1 its factor is
`R^(sigma-2)<=1` times the small-mark quadratic budget at R=1.
The complete removed receiving tail is an explicitly bounded source,
not discarded. The proof then applies to the same classical f.

For the symbol formulation, the forward implication is the elementary
cosine upper bound. In the converse, averaging `1-cos(theta.y)` over
the unit theta-ball is bounded below by `c min(|y|^2,1)`: use its
nondegenerate quadratic expansion at zero, positivity on compact
annuli, and decay of the Fourier transform of an integrable indicator
at infinity. Nonnegative Fubini proves the budget estimate. This is
the symbol of **absolute** discrepancy; sign cancellation would not
justify RLC3 or the coupling.

The moving radial-band estimate is a weighted geometric series in
log radius, and its upper bound is uniform in each base's band
locations. The corrected fixed-width/full-angle example has infinite
square-Dini cost relative to the displayed reference, while its
residual Lévy budget is arbitrarily small when omega is small. It
also defeats pointwise additive closeness when band positions sweep
the cells across base points. The note correctly does not rule out
every possible alternative Hilbert decomposition of an individual
example.

The earliest unresolved extension remains the smallness absorption
in RLC9. Stable comparability alone gives a contrast-sized budget,
not the required small budget. The theorem is therefore a supported
additional proper class, with no resolution of the unrestricted target.
