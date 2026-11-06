# Audit of exact-time density of the native finite spatial projections

Date: 2026-11-05. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/receiving_geometry_dense_finite_spatial_projections.md`,
Git blob `0eb0d76b5954db04a7ea870a552d4f4ef92e8762` (NFD).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent written reconstruction.
The reviewer read the complete candidate and checked it against the
previously inspected exact GMT, CFE, GBR and NET statements. Root asked
for the uniform height-versus-resolution cost and the topological scope;
the author supplied the construction and parameter optimization. This is
not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: Exact-time finite-point density, its
uniform compact-region power cost, the local-defect improvement, the
common epigraph subsequence and the finite-point/lower-contact distinction.
The original native reduction is an inherited input. No spatial density
of an occupation, finite-level interior, exact-time lower-contact density,
or overlap of the two colors is established.

VERDICT: **NO_GAP_FOUND** in the stated auxiliary theorem.

## Most fragile step reconstructed: all steering parameters precede the limit

Fix `t in [tau,H]`, `y in B_Y`, and a small positive `delta` before the
native index. The total two-color minimum defect is bounded by `B_H`.
Chebyshev on an interval of length `delta/2` gives a positive-measure
set of common differentiability times with summed defect at most
`4B_H/delta`. The actual minimum phase points stay in a fixed compact.
Therefore the desired constant centers `(y-x_j)/(t-s_j)` have size
`O(delta^{-1})`. The original receiver estimate at the SAME actual
minimum fiber bounds the receiving excess integral on one common ball
by `K_delta=C B_H delta^{-(d+sigma+1)}`. No independently recovered
receiver points or source-row values at exceptional contacts are used.

CFE gives

    D0 <= C[K_delta+K_delta^{2/(d+2)} b^{d/(d+2)}].

The exact relative-minimum ledger yields

    D(s) <= [(D0+B_H)^{sigma/2}
                         +C b^{sigma/2}(s-s_j)]^{2/sigma}.

This comparison uses the integral of the NONNEGATIVE actual defect;
it remains valid when the defects have narrow spikes. At the mesh level,
the increments of the actual minima telescope before taking limits.
Consequently no omitted singular minimum loss is hidden in this formula.

For `b>=K_delta>=B_H+1`, the initial term after dividing by `b` is
bounded by `C(K_delta/b)^{sigma/(d+2)}`. Taking

    b=L K_delta delta^{-(d+2)/sigma}

with one fixed large `L` makes this term at most `delta`. Thus
`D/b<=C delta^{2/sigma}`, every active velocity is within
`C delta^{1/sigma}` of its prescribed center, and the endpoint error
is at most `C delta^{1+1/sigma}`. The relaxed selected mean obeys the
same bound. It is not assigned to every convexified active flow.

The endpoint height is at most

    M_H+C K_delta delta^{-d/sigma}.

Choose `delta` a sufficiently small fixed multiple of
`r^{sigma/(1+sigma)}`. The identity

    d+sigma+1+d/sigma=(d+sigma)(1+sigma)/sigma

gives precisely `M_H+C r^{-(d+sigma)}`. Both the initial fibers and
all subsequent active velocities and spatial paths lie in compacts
determined by these fixed choices. The source/receiver boxes and the
native index can therefore be selected in the correct order.

For each fixed native field the Euler mesh is refined first. Its
continuous envelope value retains the height estimate at the exact
endpoint time. An active endpoint velocity exists and is uniformly
bounded. Compact extraction at time `t`, followed by the LOWER epigraph
inequality, yields a finite limiting phase with spatial error less than
`r`. Further subsequences preserve the existing two epigraph limits;
there is no new profile selected for each target point.

## Other checks and limitations

The local version uses the full positive defect measures. At almost
every interior time, their local mass on a slightly enlarged interval
is `O(delta)`. Atom-free interval endpoints and local weak convergence
give the corresponding prelimit bound at each fixed scale. Repeating
the same calculation improves the exponent by `sigma/(1+sigma)`.
This does not claim a uniform local density at every time and does not
discard atoms or singular continuous defect mass.

Uniform coercivity makes each finite-level spatial projection compact.
Their countable union is dense, but density of two `F_sigma` sets alone
does not force intersection. The height depends on the resolution and
diverges as the resolution tends to zero. Taking a closure while that
height diverges cannot create a finite point at the desired limit.

Finally, a finite interior phase point can be approximated by genuine
smooth lower contacts using a large quadratic penalization in a small
phase-time ball. This may change time. It establishes density of the
spacetime projection of lower contacts, not density of those contacts
on the prescribed time slice. The candidate keeps this distinction.

SOURCE_AND_HYPOTHESIS_CHECKS: GMT `a06780d2e1010f836d7fdf24fc3ac23a3c4d737e`;
CFE `9a9e9563a5fdbd0bd2442dad76a7b28dd33ce0ee`;
GBR `3232220eba729bd41ffaa164cce58ae9296ce864`;
NET `a2df8ab8a4492258f59e4dff574ade80b5dc83b0`.
The actual receiver and selected-path scopes, the finite-radius
essential-source passage, and the buffered finite horizon are retained.

ISSUES: No material gap found. Exact-target status remains unresolved.
