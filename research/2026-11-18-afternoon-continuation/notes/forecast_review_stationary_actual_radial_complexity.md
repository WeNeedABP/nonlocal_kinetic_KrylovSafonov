# FE-SAR30-A1 — Independent audit of stationary actual radial complexity

**18 November 2026. Verdict: NO_GAP_FOUND in the declared auxiliary scope.**

Reviewed complete source SAR30, 8cc1992a150418414842b15addabd6b91b76966a,
notes/scalar_stationary_actual_radial_complexity.md. The previous
identifier SAC30 conflicted with the saved saturating-clock note; the
renamed version changes no proof. Inputs HSX30 and FTM30 were read
previously in full and the new actual-law argument was reconstructed.

## Scope

This is an actual evolved-law obstruction to a uniformly bounded
angular-plus-Hilbert-plus-remainder budget, including arbitrary
predictable history features and deterministic time-dependent mark
profiles. The original source is small and nonzero. The height has
one near-constant color, no separated normalized anchors, and no
complementary two-color law. The source expressly does not claim
failure of the unrestricted Holder target or of occupation regularity.

## Checks

The stationary interval comparison is valid without a density.
A smooth cutoff in the smaller interval has generator bounded below
by minus C r^{-sigma} inside it. Outside its support every mark has
nonnegative contribution. On the larger interval, the retained
receiving middle half gives c r R^{-1-sigma}. Invariance therefore
gives the claimed relative interval-mass bound. Periodic lifts and
all omitted positive tails are handled with the correct signs.

The HSX sign columns survive every recursively increased frequency
ratio. Their global Lipschitz bound is uniform in the final number
of modes: lower modes use second differences of derivatives and
higher modes use the sup norm of the derivative, producing the two
geometric series stated in the source. This uniformity is essential
because the earlier columns depend on the later modes.

The Gram induction is quantitatively correct. Previous residual
squares at least eta give determinant at least eta^{j-1}; trace at
most j makes the product of the other j-1 eigenvalues at most e.
Thus the least eigenvalue is at least eta^{j-1}/e. The projection
coefficient bound and the resulting Lipschitz estimate follow.
The new frequency makes that projection nearly constant over each
new period. The two sign subintervals have a fixed fraction of the
actual invariant mass of that period; the reverse L2 triangle
inequality then gives the next structural innovation.

The trace-norm argument retains actual histories. The orthonormal
innovation vectors yield a diagonal trace pairing at least cN.
Removing the shared column direction costs at most C sqrt(N).
For a Hilbert representation, its two Hilbert--Schmidt factors have
norms at most B sqrt(N) and R, so its trace norm is at most BR sqrt(N).
The averaged remainder has Hilbert--Schmidt norm at most
sqrt(E_t/log 2), hence trace norm at most sqrt(N E_t/log 2).
The two orthogonal projections remove the deterministic baseline
and arbitrary angular feature in the stated order. If the angular
feature initially lacks an L2 assumption, one finite band identity
supplies its L2 representative whenever the error is square
integrable. Infinite errors are already covered.

The inequality is applied separately at almost every physical time.
Stationarity gives the same velocity inner product at that time,
while the representation itself may depend arbitrarily on time and
history. It is not obtained by averaging a nonstationary law and
then incorrectly using a single deterministic feature operator.

The invariant-modulo-period law is supplied by the FTM finite-
interlacing and Euclidean compactness construction. The entire-strip
field and negative source identities have the correct backward sign.
Their nonnegative selected clock retains the full source and every
physical mark; all source/work bounds are uniform in the number of
columns.

Finally, on the selected small-mark bands, GMR's capped logarithmic
weight dominates M |w|^sigma for every 0<=kappa<1. GMI and GHR dominate
the same actual logarithmic-square error. Thus the intrinsic lower
bound applies to each stated norm, including after deterministic
centering and after an arbitrary angular reference change.

No new premise needed for a target resolution is silently supplied.
