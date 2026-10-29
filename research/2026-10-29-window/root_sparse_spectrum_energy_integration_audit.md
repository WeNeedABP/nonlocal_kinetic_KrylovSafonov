# Root reconstruction of sparse-spectrum occupation and its all-decoder energy consequence

Date: 2026-10-29. Reviewer: `/root`.

**CANDIDATE_VERSIONS**

- SSL, `trace_sparse_spatial_spectrum_l2_occupation.md`,
  `2ce2af72ccc25d52b785d25f0bb48de3905348af`.
- GCE, `trace_geometric_phase_copy_energy_obstruction.md`,
  `1cbada6b7e7958b73e7112cc46fb11e2c9274d77`.
- Independent SSL audit, `binary_sparse_spectrum_occupation_audit.md`,
  `bd0b9d5a24a25acfbef5687da80498fedf39fb6c`.

**VERDICT: NO_GAP_FOUND**, within the sources' imported PTC/GFD and
actual rank/support scope. Root read all three complete files and
independently reconstructed the frequency argument and the application.
This is not an unrestricted density or Holder theorem.

## 1. The frequency proof retains the whole actual law

The reserved damping is an exact positive word-density factorization:
reduce only the total hazard by 1-vartheta, keep every accepted intensity,
and choose vartheta=(1-epsilon/a0)/2. The new accepted probability is
at most qbar=2q/(1+q)<1. No event-independence assumption is required
for its geometric accepted-count bound.

For every free segment, minimizing the integral of the sigma power of
an affine velocity frequency gives its zero at the segment midpoint,
also for sigma<1. The sum over r+1 segments is bounded below by the
full elapsed-time power divided by (r+1)^sigma. Every spatial prefix
of an r-word has balanced digit cost at most r. Thus its distance
from zero is at least d_r(xi), including when very large shifts later
cancel. This proves the reserved attenuation before summing words.

Balanced carrying cannot increase the l1 coefficient cost for odd B.
Hence its digit length is exactly the minimum number of signed power
shifts, not merely an upper bound. Splitting qbar^r into two square-root
factors pays that length and the residual real frequency separately.
The remaining geometric/stretched-exponential sum is bounded by
C exp(-c|xi-m|^(sigma/(1+sigma))). The initial characteristic enters
only through modulus at most one, so arbitrary anchors are covered.

## 2. The integrated Fourier norm is the needed one

The complete GFD source was reread at
`efcc403996c11ec64ed7254e4ba93ea088fe686f`. Its GFD4 applies the
actual-law concentration argument to two independent copies and gives
a bound on the NONNEGATIVE integral of the squared characteristic.
That result, not a cancellation estimate in time, is used.

Interpolating it by the geometric mean with the sparse convolution
envelope reduces integrability to a weighted balanced-digit sum.
At highest digit level j, |k|>B^j/2 and the exact weight sum is
(S_B(r0)-1)S_B(r0)^j. Since S_B(r0)<=(1+r0)/(1-r0), a sufficiently
large fixed odd B pays the geometric level series. Euclidean Fourier
inversion then gives real spatial L2 occupation.

The envelope is uniform in finite heads and initial probabilities.
Pointwise characteristic convergence from CFU, compact-frequency
bounded convergence and uniform frequency tails give strong spatial
L2 convergence. Actual tightness pays L1 tails. This does not imply
density at every deterministic endpoint; dense singular times remain
consistent with it.

## 3. Full support and rank rigidity imply overlap

The complete TFS and RLD sources were reread at their frozen versions:

- `../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md`,
  `4485189182ba4780faeb435e6d169f94bf32ab90`;
- `../2026-10-28-continuation/rank_local_density_exclusion.md`,
  `b73a9df44e28a7ab6fe24439c0e070482d0aeb7b`.

TFS applies to existing predictable stable laws and initial events.
Each raw tag-conditioned branch retains the stable bounds, so its
positive-time spatial law has full support. The fair mixture is an
actual predictable stable law even before using PTD's common-state
gluing; RLD does not need that extra property.

If the two nonnegative L2 spatial occupation densities had zero overlap
on a buffered interval, their disjoint Borel carriers would make the
initial bit readable from (t,X_t) almost everywhere there. The mixture
would meet every RLD hypothesis on interior rectangles. RLD's local
cross-CDF calculation then reconstructs a past-known future velocity
path on a positive-probability staying event, contradicting the original
stable jump compensator. Thus overlap is strictly positive.

The proof is qualitative. It does not give a numerical lower overlap
constant for an arbitrary varying family.

## 4. The receiver-energy bound passes to varying decoders

After choosing one fixed R to retain overlap under bounded source
velocities, the same original symmetric annulus used in ACE gives

    E_jump(f)>=gamma_R[3m_R/32-E_pre(f)]

for every Borel [0,1] field. This only uses original channel domination
and the positive overlap of its independent receiving densities.
It is valid even though the source phase occupations are singular.

For finite heads, strong real spatial L1 convergence makes their
overlaps converge to the positive limiting overlap. The velocity tail
bound is uniform, so the same R and gamma_R work for all sufficiently
large heads. The displayed constant 3m_J/128 in GCE4 follows from
m_(R,N)>=m_J/4. Each finite branch uses its own actual raw kernel;
there is no false common-kernel claim before the infinite gluing.

No varying f_N is passed through a weak jump trace. The uniform
receiver inequality is applied separately at each N. This is exactly
why the conclusion excludes every accurate decoder, including an
arbitrarily correlated or increasingly complicated one.

The fixed sufficiently large sparse-frequency cascade is therefore
excluded as a sharp small-energy construction. Dense spatial spectra,
unbounded algebraic frequency complexity, or a different mechanism
remain outside this particular result.
