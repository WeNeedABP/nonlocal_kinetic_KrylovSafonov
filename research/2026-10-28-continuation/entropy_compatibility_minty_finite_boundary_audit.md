# Independent audit of the finite Minty-boundary reduction

Date: 2026-10-28. Auditor: /root/entropy_compatibility.
Source: minty_boundary_finite_measure_reduction.md, Git blob 5d82b54b068f6f40c4c2f6caa3d58fbbc2e48dc9.
Result: NO GAP FOUND in the stated conditional measure reduction.

The added finite-Radon premise permits testing the divergence against
psi composed with the Lipschitz resolvent G: ordinary convolution gives
uniform convergence of the tests and bounded almost-everywhere gradient
convergence, sufficient respectively for mu and the bounded current.
The global Lipschitz convex extension ensures compact support after
pullback. The resulting signed pushforward identity G#mu=q is valid
with the stated local support convention.

Above the differentiability set D of U, each fiber is the singleton
z+grad U(z). Hence for every localized Borel A in G^-1(D), injective
Borel-image measurability and the full-fiber property give mu(A)=q(G(A)).
Since G is Lipschitz, parameter-null A has base-null image; absolute
continuity of q proves absolute continuity of this restriction of mu.
The ordinary area formula on this injective part then gives density
q_density(G)det DG, including zero density on det DG=0.

Above the nondifferentiability set only the signed pushforward is zero.
No total-variation or positivity inference is valid or made. The note
correctly leaves finiteness of div Ctilde and the final level-source
argument as separate outstanding obligations. In particular it does
not convert MAR's restricted-test identity into a finite-boundary theorem.
