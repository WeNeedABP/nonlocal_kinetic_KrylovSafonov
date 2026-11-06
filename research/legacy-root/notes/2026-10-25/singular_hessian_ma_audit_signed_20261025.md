# Whole review of the singular-Hessian / Monge--Ampere obstruction

Reviewer: `/root/signed_flux`. Date: 2026-10-25.
Frozen source: `singular_hessian_ma_obstruction_20261025.md`,
`e108ff7dd988525712194acd2aad19de056af350`.

Verdict: **NO_GAP_FOUND for SHM1--SHM4.** This is a written reconstruction,
not formal verification. The reviewer suggested the now-refuted geometric
premise, received the construction from its authors, and independently
checked its complete argument. The source does not supply an admissible
kinetic law. The additional atomlessness limitation is recorded below.

## SMA1 — Local finiteness and the entirely singular Hessian

The dyadic-grid formula is exact on |t|<2. For x nonzero, choosing
delta_n<4|x| makes delta_n|x|-delta_n^2/4 positive, so U exceeds the
limiting baseline t^2+|x|. On a compact neighborhood away from the axis,
the tails converge uniformly to that baseline. Only finitely many levels
can then be active. Their finitely many affine pieces make U locally
polyhedral. Outside the grid range the common endpoint a=+/-2 is active,
and the coarse level dominates; the same finite-level argument works
near t=+/-2 when x stays away from zero.

A countable cover by such neighborhoods shows that the Hessian is carried
by countably many edges off the axis, together with the axis itself.
The bounded slopes give local finite Hessian mass. Thus its entire measure,
not only its polar on one set, is singular to planar Lebesgue measure.

## SMA2 — Common axis mass

The supporting slopes (2t,z), |z|<=1, satisfy the global subgradient
inequality at (t,0). Their union over a Borel time set A has area 4|A|,
which proves the Monge--Ampere lower bound.

At nondyadic t, active levels must tend to infinity as x tends to zero:
any fixed finite family has a strictly positive gap below t^2 on the axis.
The active grid condition gives |a-t|^2<=delta_n|x|, so tangential slopes
approach 2t and normal slopes approach +/-1. The BV jump formula therefore
gives exactly 2 e_x tensor e_x dt on the axis. It has no extra countable
point mass: bounded convex gradients give Hessian mass O(r) in a planar
ball of radius r. This establishes a common nonzero measure dominated
by both the Hessian variation and Monge--Ampere measure.

## SMA3 — Cone, balances, and normalization

At a cross-level ridge, both grid points are nearest in their own grids;
therefore 2|a-b|<=delta_n+delta_m. Distinct dyadic levels satisfy
delta_m<=delta_n/2, yielding original finite slopes at most three in
absolute value. Same-level ridges have zero original time projection.
The shear tau=t+x/10 maps finite slopes to v/(1+v/10), bounded by30/7,
and the zero-time-projection ridges to velocity ten. The axis has velocity
zero. Vertices carry no Hessian mass.

On every transformed edge the rank-one Hessian has the kinetic form
2m[[u^2,-u],[-u,1]], with |u|<=10. Thus q<=100m and the source-free mass
and momentum equations follow from commutation of distributional
derivatives. The determinant-one shear preserves the common positive
axis mass; its normal jump remains two.

For large positive y the transformed slope is 1.5+0.4=1.9, and for large
negative y it is -1.9. Hence (1/2)W_yy has spatial mass1.9 at each time.
The tails are affine uniformly outside a compact interval on each compact
time window. The countable finite-slope ridge decomposition provides the
stated dt disintegration, bounded support, and bounded velocity moments.

## SMA4 — Essential limitation: this example has spatial atoms

The source correctly limits its conclusion to moment geometry. There is
also a useful explicit observation: each time slice of this construction
is supported on a countable set, one point from each finite-slope ridge
and the axis. Hence its spatial probability laws are purely atomic.
It does not refute a strengthened geometric premise that additionally
uses the spatial atomlessness already known for actual laws in MB.

This observation is only a limitation, not a proof of that strengthened
premise. A nonatomic mixture of translations can remove the atoms and
preserve singularity of the Hessian, but Monge--Ampere is nonlinear, so
the common positive Monge--Ampere component cannot simply be averaged.
No atomless counterexample or atomless rigidity theorem is established
by this audit.

General nonlinear score currents, their absolute continuity relative to
the moment measure, and the prescribed elliptic collision sources remain
outside SHM's construction. Neither the CCR score-rigidity interface nor
the original Holder target is refuted.
