# Independent audit of the finite-boundary reductions

Date: 2026-10-28. Author: /root/ihl_audit.
Verdict: NO GAP FOUND in MFR and MBL under their explicit finite-Radon
premise. That premise is not proved by either reduction.

Sources read in full: `minty_boundary_finite_measure_reduction.md`
at `5d82b54b068f6f40c4c2f6caa3d58fbbc2e48dc9`, and
`minty_boundary_binary_level_reduction.md` at
`2d5fbca44b6b2e5fa8473c6357f63e5323da030a`.

## A. MFR's measure identification

The bounded global subgradient gives properness of the resolvent over
compact base sets. If the canonical current has a locally finite
divergence measure, compact Lipschitz pullbacks are admissible by
uniform function approximation and bounded-gradient convergence.
Thus the exact current pushforward yields the signed measure identity
G_#mu=q, with all supports localized inside a slightly larger region.

Over a differentiability point z of the convex potential, the fiber
is the singleton z+grad U(z). Consequently G^{-1}(G(A))=A for every
Borel A in that part of the parameter domain. The injective Borel
image theorem and the signed pushforward identity give mu(A)=q(G(A)).
Lipschitz null-set preservation makes this restriction of mu absolutely
continuous; the injective area formula identifies its density as
q(G)det DG. Above nondifferentiability points, only a zero SIGNED
pushforward follows. MCB's cancellation is fully consistent with this.

## B. MBL pays level disintegration once the boundary is finite

For a Lipschitz H and bounded canonical current C, products phi(H)psi
are admissible against the assumed Radon boundary. Orthogonality to
grad H removes the product term. Since |C|<=|grad H|, ordinary coarea
makes the resulting level pushforward absolutely continuous in h.
Testing a countable determining family of compact spatial functions
shows that |mu|(H^{-1}(N))=0 for every null level set N. Thus finite
signed level disintegration is legitimate, not a formal inference.

The direct inverse formula gives an absolutely continuous eta
derivative because b=0 where a=0. For almost every level its active
inverse graph is therefore AC. The active eta set is open since the
endpoint traces of Lipschitz H are continuous. Vertical area change
gives the oriented level current -theta gamma', with theta binary.
The product-test identity, first on a countable C1-dense test family,
identifies its boundary with mu_h in every interior rectangle.

On an interval compactly contained in the active graph, a cutoff
equal to one on the graph's s-range tests theta against f'. The finite
boundary estimate makes theta a BV function. Its binary values imply
a purely jump derivative. Testing arbitrary smooth functions and
using the AC chain rule along gamma identifies the boundary with
the pushforward of that derivative; hence it has no arc-length
density on the noncritical graph. Potential other level pieces do
not interfere locally: the level current is supported on this closed
continuous graph over the interval, so its boundary is as well.

Finally, the ambient singular part of mu is carried by an ambient
null set Z. Lipschitz coarea makes its intersections with almost
every level have zero arc length. The ordinary density on a>0
disintegrates with density g/|grad H| along those levels. It cannot
cancel the singular ambient component or the purely jump boundary.
Thus g vanishes on a>0, exactly the stated noncritical conclusion.
No statement about ordinary density on the critical set is proved.

## C. The conditional whole-graph consequence

For the Minty Hamiltonian P_1, positive semidefiniteness gives a>=0
and b=0 where a=0. On the regular inverse image of physical points,
the source lift identified by MFR lies where a>0 whenever the physical
HHE source lies off its critical set. Nondifferentiability points do
not carry the absolutely continuous physical source. MBL therefore
annihilates the lifted source, and MFR pushes this conclusion back to
q=0. The positive original annular HHE source then contradicts the
whole-graph hypotheses, IF the finite canonical boundary premise holds.

The audit establishes that ordinary-source identification and the
noncritical level argument need not be listed as independent further
premises once finite boundary is supplied. It does not establish finite
boundary, the whole-graph hypothesis from a binary label, or spatial
occupation absolute continuity in the unrestricted problem.
