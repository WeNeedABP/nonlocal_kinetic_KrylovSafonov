# Independent audit of the binary tangential filling reduction

Date: 2026-10-28. Auditor: /root/conditional_rank.
Source: minty_boundary_binary_filling_reduction.md,
Git blob f143fd7fffc9159f0cc01e64e4985aef1ebc306a.
Verdict: NO_GAP_FOUND in the conditional reduction and cone obstruction.
Existence of a finite signed binary filling remains unproved.

I reconstructed the claim from MAR, MFR, MBL and the explicit cone MCB.
On the collapsed region E, DP=Id, DG=0 and Htilde=P1 has gradient
(1,0). A binary tangential extension therefore adds exactly a bounded
vertical vector (0,-theta), invisible under DG and hence under the
physical current pushforward. On R the canonical sign selection is
unchanged. Its first component remains nonnegative and second
component nonpositive.

If this extended bounded current has a finite signed Radon boundary,
MFR's proof applies without change: Lipschitz pullback tests identify
the pushforward boundary, and singleton resolvent fibers above
differentiability points of U identify its ordinary AC lift. That
argument uses only the current pushforward and finite boundary, not
the particular zero extension on E.

Likewise MBL's coarea argument requires a bounded tangential current
with binary level multiplicity. On a noncritical inverse level graph
it is -theta gamma', including the added vertical part inside E.
Finite boundary makes theta locally BV along that graph; binary BV
has only jump derivative. Consequently the boundary has no ordinary
density on the noncritical region. The claimed conditional exclusion
of the positive ordinary HHE source follows exactly as in MBL.

For the cone U=a|z|, the level P1=h passes through the vertical segment
s1=h inside the collapsed disk. Its exterior inverse graph is
T(h,eta)=h|eta|/sqrt(a^2-h^2). If h<0, the lower exterior branch has
theta=0 and upper branch theta=1. Since the current is -theta gamma',
its net level boundary is -1. For h>0 the endpoint multiplicities
are reversed and the net boundary is +1. No binary choice on the
intervening segment changes these endpoint differences. Thus a
nonnegative boundary lift cannot be inferred even when the physical
boundary is zero. The signed-boundary formulation is essential.

The note correctly treats the filling as a weaker sufficient premise,
not as an existence theorem or as a consequence of the actual stable
compensator. The whole-graph and spatial-AC premises also remain
separate from the immutable binary label in LSP.
