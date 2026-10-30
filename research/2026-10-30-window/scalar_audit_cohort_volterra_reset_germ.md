# Audit of the actual-cohort Volterra formula and reset germ

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Candidate: cutoff_cohort_volterra_and_reset_germ.md,
1f97f4d468bbab5e517fc7915cbe6a75963b1b65.
Verdict: NO_GAP_FOUND at the stated fixed-law scope.

The full candidate, OBS and its exact weighted construction, and the
complete authoritative PSM source were read. PSM was fetched at the
pinned repository ref and has blob
69e2e49837465a2469a5ad628948c07c44959cc3. Its hypothesis is a position-
only future path kernel conditional on the entire right-continuous
filtration at every stopping time; it is stronger than a premark reset
kernel or deterministic-time position Markovity.

## CVA1. Disintegration and the actual Volterra operator

The retained birth weight c_j f_n(tau_j,X_tau_j) is known at the
birth. Summing the stopped martingale identities with these positive
weights and disintegrating their finite measure by (tau_j,X_tau_j,
V_tau_j) preserves the actual stable characteristic bounds for almost
every source input. Any hidden old history may be carried as an initial
variable. This does not condition on future information.

Thinning by a function of the birth base changes only the birth marginal,
so the continuation kernel K may be kept fixed across that thinning.
The identity

    mu_t=H_t+int_s^t a(r,x)mu_r(dx,du) gamma(v)K_(r,x,v;t)dv dr

is the literal birth-cohort decomposition. The old velocity u is
integrated out only at a new birth. No Chapman--Kolmogorov relation is
used. Kernels are only needed on source-supported inputs for positive
iterations below mu; arbitrary measurable probability extensions and
a bounded extension of a permit the ordinary uniqueness formulation.

Since a<=n, the jth iterate has mass bounded by
M[n(t-s)]^j/j!. Thus the remainder T_a^(N+1)mu tends uniformly to zero,
and the series is exact. The same bound applies to a signed difference
in total variation. This is uniqueness for the specified Volterra
kernel, not uniqueness for the Borel phase-generator equation.

## CVA2. Branching and spine identities

A parent path continues while it gives birth at bounded predictable
rate a(t,X_t). The child's fresh velocity and continuation are drawn
from gamma(v)K_(t,x,v). Expected generation j is exactly T_a^j H,
and bounded-rate Yule domination prevents explosion. Sampling a full
path kernel is compatible with revealing only its past, so the future
sample is not added to the natural particle filtration in advance.

For the reset spine, the ordered-reset expansion has one survival
factor exp(-int a) across all of its successive path segments. The
Feynman--Kac factor exp(int a) cancels that factor pathwise. The
remaining ordered products are precisely the same Volterra series.
This proves CVR4.1 without a phase semigroup. Boundedness of the
potential yields the two-sided one-time and occupation domination in
CVR4.2. It is not equivalence of the entire original weighted path law
and the spine law.

Each positive generation is dominated in occupation by mu. Therefore
the source-a.e. color restriction and continuation tag survive all
births and resets. The within-segment stable characteristics remain
valid; the added finite Gaussian reset channel is kept explicitly.
The source correctly avoids identifying the unweighted spine row with
the conditional row of the Feynman--Kac weighted population.

## CVA3. The right germ and the exact remaining trace

For every actual path, right continuity of V implies

    lim_(m to infinity) m[X_(tau+1/m)-X_tau]=V_tau

at every tau<T. The map of the future position path on the left is
Borel. Before the reset mark is drawn it has the nondegenerate Gaussian
law; after the mark it is the realized velocity.

In a right-continuous filtration to which X is adapted, the same future
difference quotients imply V_t is F_t-measurable. The cadlag process is
then optional, so V_tau is F_tau-measurable at a reset stopping time.
Its postmark conditional germ cannot be a fresh Gaussian. The kernel
averaged over gamma before revealing the mark therefore does not meet
PSM's stopping-time hypothesis. This remains true even when an exact
occupation graph V=b(t,X) is available: predictable compensation
recovers the pre-jump b(tau,X_tau), not the post-jump trace.

The candidate retains the nonzero initial cohort beta_s for s>0 and
does not extend the bounded-rate formula across the original 1/t
entrance singularity. Spatial overlap, a phase semigroup and a
postbirth graph trace remain open. No unproved one of those properties
is needed for the Volterra, branching or spine identities audited here.
