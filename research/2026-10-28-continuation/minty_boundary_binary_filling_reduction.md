# A finite binary tangential filling is a weaker sufficient premise

Date: 2026-10-28. Authors: /root/conditional_rank (proposal),
/root/minty_boundary (formal reduction and cone check).
Status: conditional reduction only; existence of the filling is UNPROVED.

## MBF1. Allow a binary current inside collapsed fibers

Use MAR's parameter regions R and E and Hamiltonian Htilde=P_1.
Instead of insisting on the canonical current, choose a measurable
binary function theta, with

    theta=1_{DP12>0} almost everywhere on R,
    theta in {0,1} arbitrary on E,

and put

    Chat=theta (partial_2 Htilde, -partial_1 Htilde).

On E one has DP=Id and DG=0. Thus the added current is vertical,
Chat=(0,-theta), and is invisible under the physical pushforward.
It follows exactly as in MAR3 that

    G_#(DG Chat ds)=C dz.

The current remains bounded and has nonnegative first component and
nonpositive second component. Its extra mass is at most the area of E
on compact parameter sets.

## MBF2. Finite signed boundary would suffice

Assume, additionally, that div Chat is locally finite Radon. The proof
of MFR applies verbatim: above differentiability points of U the
boundary is the ordinary AC lift q(G)det DG, while signed contributions
above nondifferentiability fibers can have zero pushforward.

The proof of MBL also applies to an arbitrary binary theta. Its level
argument uses only that the multiplicity on each inverse AC graph is
binary; the special formula theta=1_{DP12>0} is not needed to deduce
that a finite boundary has no AC density on the noncritical region.
Consequently the actual noncritical HHE source q must vanish, giving
the same conditional whole-graph contradiction.

Existence of such a finite-boundary binary tangential extension is
therefore a WEAKER sufficient premise than local finiteness of the
canonical zero extension. Filling an E interval across which the two
ordinary endpoint multiplicities agree can remove an artificial pair
of opposite boundary points. No existence or quantitative variation
estimate for a simultaneous measurable choice is proved here.

## MBF3. A nonnegative lifted boundary is still impossible in general

The cone MCB prevents strengthening the proposed conclusion to a
nonnegative boundary, even though its physical boundary is zero.
For U=a|z| and a fixed level h in (-a,a), Htilde=P_1 has an inverse
level graph with a vertical segment s1=h inside the collapsed disk.
For h<0, its lower exterior branch has theta=0 and its upper exterior
branch theta=1. Every binary tangential completion therefore has net
boundary -1 along that oriented level (the current is -theta gamma').
For h>0 the endpoint values are reversed and the net boundary is +1.

These signs follow either from T_eta=-DP12/DP11 or directly from
T(h,eta)=h|eta|/sqrt(a^2-h^2) on the exterior branches. Any finite
boundary completion has the same net endpoint difference; changing
theta inside the interval can add cancelling pairs but cannot change
that net sign. Hence it cannot have a globally nonnegative boundary.
The signed boundaries cancel only after collapse to the physical
origin. The non-Hamiltonian fiber flow in MRF can make the boundary
zero, but it does not qualify as the binary tangential filling here.

The exact remaining obligation is a finite SIGNED binary Hamiltonian
boundary extension, not a positivity-preserving lift. Whole-graph and
spatial-occupation-AC premises are still separate from LSP's label.
