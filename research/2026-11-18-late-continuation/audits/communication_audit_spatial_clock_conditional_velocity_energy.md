# Independent audit of the spatial-clock conditional velocity energy

Date: 2026-11-18 UTC. Reviewer: `/root/communication`.
Source: SCE31 v1,
`notes/alternative_spatial_clock_conditional_velocity_energy.md`,
Git blob `d79d6b62346a62c43cefd7a7630512b4d7a01ad0`.

**Verdict: NO_GAP_FOUND in the stated auxiliary results.**
The Borel graph is a function of the scalar position after physical
time is erased. The proof does not replace a general physical-time
dependent graph by such a graph.

## 1. Load-bearing sources and the original clock

I read the complete OST source
`c5797a8b33d7d6c8c57eddc1f406e256dc3e7277` and ICG source
`e9e7fd65d0bb522df7d6fc00ca3fd20c3872ddc0` at this use point.
BCP30's full predictable-law positive nondegenerate terminal barrier
was previously read completely and used in the independent SOP31 audit.
The present calculation uses its velocity observable, with deterministic
mark factor one, after enlarging the stable bounds by the fixed clock
factors. No claim about SPE/PCD novelty is needed for this audit.

The partition starts at a deterministic interval endpoint. Its large
marks are counted by their actual compensator. Its small-martingale
exits are paid by the sum of second moments across disjoint stopped
increments, which is bounded by the total bracket. Truncation after a
finite number of blocks and monotone passage prove the finite expected
count rather than presupposing it. A large endpoint mark is kept as the
initial velocity of the next block.

On a block that can meet the required positive band, its initial event
`A_k` is known at the block base. The whole live block then has velocity
between the deterministic positive bounds `c` and `C0`. Coarea gives
spatial density at most `1/c` on the exact image of the full block.
Restricting to the band only decreases this positive measure. Summing
the true expected block count gives SCE7 uniformly over the entrance
law. No first velocity moment or receiving density is used.

## 2. The time change and terminal target

Before the true block endpoint, the inverse spatial clock is a family
of physical stopping times with derivative `1/V`. Stopped compensator
substitution therefore gives exactly `K/V` on the original velocity
increment, with evenness intact and deterministic stable bounds.
There is no nonlinear change of the velocity coordinate here, so no
additional asymmetric truncation drift appears.

The random spatial length of a block is a stopping time for this
time-changed filtration. At its endpoint the actual velocity receiver
is retained. Appending independent stable increments from that receiver
creates no new gluing jump. The global extended law consequently obeys
the enlarged stable bounds on the deterministic spatial horizon.
Dropping the live indicator in a nonnegative probability bound is then
legitimate; it is not conditioning the original row on future survival.

At each deterministic spatial age `y`, the point `X_start+y` and hence
`b(X_start+y)` are known at the block base. The inherited terminal
estimate is uniform in this initially measurable center. Integrating
its bound from zero to `C0 h`, with an exponent strictly below `sigma`,
gives `C epsilon^kappa h^(1-kappa/sigma)`. The bound also covers
`h<epsilon^sigma`, where it dominates the horizon length. Multiplying
the base event and summing over the expected number of actually started
blocks proves SCE1, including its displayed short-interval dependence.

For a target `b(t,x)`, its value at the random inverse clock would not be
known at the base. The source explicitly retains this limitation.

## 3. Selector, conditional energy, and full phase energy

After disintegrating the positive measure over its bounded spatial
density, countably many rational centers with a doubled radius dominate
the exact interval concentration function. A first near-maximizing
rational center is a deterministic Borel selector. Applying SCE1 to
that selector proves SCE12 with only fixed radius and mass factors.
This is selection from an already determined marginal measure, not a
path selection or a conditional modification of the law.

Layer cake for the nonnegative Riesz kernel then gives SCE3: the
average conditional pair concentration is bounded by the same
concentration function, and the integral near zero converges for every
`gamma<kappa`. The far-distance term is paid by the finite occupation
mass.

For the full phase pair measure, integrating the receiving velocity
ball first bounds it by `Q_r(x')`. The other spatial density integrates
over an interval of length `2r`, giving the factor
`2r ||A||_infinity`. Thus the pair concentration is
`O(r^(1+kappa))`, exactly as in SCE13. The Riesz layer-cake integral
converges for `s<1+kappa`. This is an averaged pair estimate; it does
not assert a pointwise concentration bound for every phase ball.

One can choose the positive `kappa` smaller than one as well as smaller
than the inherited terminal exponent and `sigma`. This harmless choice
makes the ambient scalar phase dimension explicit. Countably many
nonzero speed bands cover all occupation except `V=0`, whose occupation
is zero by the original velocity barrier. Each resulting restriction
has finite energy of some order strictly above one, so it gives zero
mass to every Borel set of Hausdorff dimension at most one.

## 4. Vector projection and scope

Projecting the original full row onto one scalar velocity coordinate
preserves evenness and stable comparability; the same argument applies
to that scalar phase projection. Retaining the full velocity in a
clock based on a positive scalar component divides the full vector row
by that component. The vector nondegenerate terminal barrier then
gives the asserted graph-tube estimate with only one retained spatial
coordinate. Its energy proof is the same receiving-ball calculation.

Bounded additional measurable path weights inherit the positive tube
bound by domination. The argument makes no original-generator claim
after inserting such a weight. It supplies neither a conditional
physical-time density nor the covariance control needed for the native
two-color target. These qualifications match the source's conclusions.

## 5. Exact applicability to SCV31 version 3

I inspected the narrow changes from the preserved source version 1 to
version 3, blob `0ba8c16d1bab6d95ce97c156c8d8a0efb0d0d6bb`.
The verdict **NO_GAP_FOUND applies to these exact version 3 bytes**.
Version 2, `e7cd74b2517cfe11d2d874a0e88598fc2b37e7ec`, explicitly
chooses `kappa<1` and simplifies the vector-ball estimate: a vector ball
lies in any one scalar projection slab of the same radius, and that
projected time-changed velocity has the required scalar even stable
bounds. Thus the already checked scalar terminal barrier suffices;
no separate vector barrier is needed. The full-vector receiving-ball
energy calculation is unchanged. Version 3 changes only the identifier
to SCV31 to avoid a repository acronym collision; the displayed equation
labels remain as in the source. All physical-time restrictions remain.

The original version 1 audit, blob
`486c590ffbb1717e3a6b3c901f1a034854a332c9`, is preserved byte-for-byte
in `../versions/communication_audit_spatial_clock_conditional_velocity_energy_v1.md`.
