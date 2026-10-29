# Independent audit: reciprocal normalization, conditional closure, and communication

Date: 2026-10-29. Auditor: `/root/coupling`.
Result: **NO_GAP_FOUND in RSH3--5 and their stated composition**.

Audited source: `root_reciprocal_sparse_local_holder.md` (RSH),
Git blob `0068a879fb27a210bcb8cea35635da2ae98b4b0f`.
The full candidate was read. This audit concentrates on the new
coordinate/entropy comparison and the two conditional occupation
limits. The independent original-classical realization and inherited
profile chain are assigned to `/root/binary_current`; this note does
not silently replace that separate check.

The complete REO source, blob
`e14dfb936ab8fd0987671d4e1adad8a5cf880479`, was reconstructed in
`coupling_audit_reciprocal_equivalence_occupation.md`,
`afe5f0c865eb6f02ff1dcd79b90b027929ca9b87`.
The complete BCS source and its root audit were read there:
`9787c61555d466c8384379df896b0bb8ee569412` and
`ccc89d14cc8716f0b19aa7a1868821e4ca79b5ec`.
For the present audit the complete SCH source and communication audit
were read again:
`58f34d7791c9500987326f5bbebd7ad78efa8765` and
`23c51bcc4a64854e03b41204d5d251620e8c8e66`.

## 1. Exact normalized coordinates and the target class

With original normalized coordinates as in RSH3, the reciprocal
coordinates satisfy exactly

    u'=v0 u+ell y,       y'=-y/v0,
    u=u'/v0+ell y',      y=-v0 y'.

The determinant is -1. Thus the two planar L2 norms of a transported
test agree without an ell-dependent Jacobian. Differentiating the
actual positive-velocity prefix gives du=R du', with
1/v_+<=R<=1/v_-. This factor is bounded uniformly on the fixed live
cone; it is not replaced by the central value 1/v0.

The reciprocal velocity is normalized about 1/v0 on the SAME scale
ell. More explicitly, substituting

    s=x0+ell^sigma u',
    Y=t0+ell^sigma u'/v0+ell^(1+sigma)y',
    R=1/v0+ell r',       z_old=ell z'

in the target phase n_j Y+m_j(s)R+theta_j gives spatial frequency
ell^(1+sigma)n_j, velocity frequency ell m_j(s), and an arbitrary
clock-dependent unit phase. Its profile scale is ell M_j. Stable
time/mark homogeneity cancels the factors ell^sigma and ell^(-sigma),
so a0 and epsilon are unchanged. The spatial lattice factor becomes
ell^(1+sigma)kappa, with the same B and digit cost one. These are
exactly the parameters over which BCS is uniform. No derivative or
size bound on m_j is used in this calculation.

The starting reciprocal clock is ell y0. Its possible random shift
is O(ell), whereas the observation strip has a fixed positive lower
elapsed-time buffer. Conditional on that initial clock and the other
birth data, BCS has the same constant. Mixing the resulting densities
preserves that constant by Jensen. There is no loss depending on the
probability of a past event or on an initial phase moment.

## 2. Small entropy pays the original conditional occupation

Before exit the reciprocal velocity stays in a fixed positive compact
interval. All REO entropy-rate constants are therefore uniform in the
state, kappa, shell index, and functions m_j. The physical position-
clock horizon needed for the normalized observation strip has length
O(ell^sigma), including its O(ell^(1+sigma)) starting-position shift.
The conditional path entropy is consequently at most C ell^sigma.

The transformed test has supremum at most its original supremum and
is integrated over a bounded NORMALIZED clock interval. Pinsker hence
gives C ell^(sigma/2) times that supremum. No ell^(-sigma) factor is
left over: the path functional is already the normalized-time integral.
The target L2 bound and the unit planar Jacobian give C_tau times the
original test's L2 norm.

Only the unchanged positive-velocity prefix is inverted. Its inverse-
velocity factor is bounded by 1/v_-. Removing its stopping indicator
from a nonnegative target test gives an upper bound. Neither positivity
of the appended target's velocity nor a global inverse physical clock
after that append is required.

The original starting velocity has a fixed distance from the live-cone
boundary for small ell. The original conditional stable maximal bound
therefore makes the omitted exit event O(ell^sigma) over the observed
physical interval. Adding its bounded test cost proves precisely
RSH3.4. Past tags, controls, and marking coins are allowed only as
retained past information; conditioning on them preserves the actual
future characteristics. No future weight changes the compensator here.

## 3. Inner limit: local L2 without a residual comparison error

For a fixed alpha, fixed restart, and fixed normalized scale r, the
physical scales are ell_j=r_j r with r_j tending to zero. The original
velocity centers stay in a fixed compact part of the live cone. Thus
all constants just checked are independent of j and the comparison
error tends to zero for every fixed bounded compact continuous test.

For continuous bounded past-cylinder weights, joint tagged path/control
convergence passes the normalized occupation against such a test.
Position paths are continuous; deterministic velocity evaluations have
no fixed-time jump atoms, and retained control-prefix restrictions have
nonatomic time marginals. Normalizing by the expectation of one fixed
positive weight causes no loss in the uniform estimate.

The limiting inequality against every nonnegative compact continuous
test is exactly L2 dual boundedness for the positive local occupation
measure. It gives an L2 density on the tested spatial cylinder. One may
equivalently use the lower-semicontinuous extended squared-L2 functional
from SCH3. No global L2 estimate or Fourier description of the limiting
control follows or is needed.

For arbitrary positive past events in the entry box, continuous cylinder
approximation is performed under the LIMIT past law. An entry cutoff in
a slightly larger box ensures the approximating events remain in a
region where the same buffer and confinement bounds apply. Normalized
future measures converge in total variation for that one event, so L2
lower semicontinuity supplies the same bound. Strict inner boxes handle
entry boundaries. This argument is separate for each fixed restart and
scale of the selected law; it needs no uncountable diagonal extraction.

## 4. Outer limit and the local density-cylinder contradiction

The exact same conditional closure applies to the outer alpha limit,
since its constant is independent of alpha. It requires only actual
stable compactness and the retained tagged past, not any reciprocal
structure of the relaxed control. The original-classical realization
must supply the sharp martingale/source premises separately, as RSH2/4
and the binary audit specify.

The local version is sufficient for SCH's communication. At an interior
restart, tagged full phase support gives a positive tag-one probability
in a small position/velocity entry box. Stable confinement supplies
positive occupation of its buffered spatial cylinder. Its local L2
density is carried by the tag-one set, so that set has positive planar
Lebesgue measure in an interior bounded region.

At an anisotropic density point, use a sufficiently small backward
cylinder. The doubling anisotropic differentiation basis and comparable
fixed-shape cylinders give an arbitrarily small normalized complement
volume. Tagged full support gives a positive tag-zero entry event there
with normalized velocity center zero. It may be arbitrarily rare: the
conditional L2 norm is independent of that rarity. Stable confinement
gives occupation at least 3tau/8 inside the buffered cylinder, whereas
Cauchy--Schwarz makes occupation of its small complement of the tag-one
set at most tau/8. The resulting positive tag-zero occupation in the
tag-one set contradicts the immutable tag.

Only the local spatial density, at positive ages and after entry-box
conditioning, enters this argument. It does not assume phase density,
single-time spatial density, generic hitting-time absolute continuity,
or an L2 rank-current chain rule.

## 5. Supported scope

Subject to the separately audited original-classical chain, the new
bridge supports the claimed local Holder theorem on J1 for the supplied
global smooth reciprocal sparse-shell class. Its positive live cone,
smooth mark profiles, uniformly bounded digit complexity, and exact
global extension remain real hypotheses. The countable reset sets use
the full ambient continuity formulation in the audited source.

This proves a proper-class estimate. The unrestricted classical target
is not resolved, and no claim is made for arbitrary rough mark kernels
from a merely lower-order formal generator comparison.
