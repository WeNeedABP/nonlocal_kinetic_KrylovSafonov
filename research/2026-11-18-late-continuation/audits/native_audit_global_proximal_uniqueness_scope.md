# Independent audit of GPU31: global proximal uniqueness and actual receiving gaps

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Source: `../notes/alternative_global_proximal_uniqueness_scope.md`,
GPU31 version 2, exact blob
`080c1f0d5ec3fffe1b4c71dc7f9476ac6eaed0ac`.

Verdict: **NO_GAP_FOUND at the stated geometric and conditional scope.**
Neither the uniqueness theorem nor the explicit contact-gap example
supplies a counterexample to the original kinetic regularity target.

## 1. The every-center uniqueness lemma

The hypothesis h finite, continuous and nonnegative makes
`F(z)-p.z=h(z)+(1/2)z^T Gz-p.z` coercive for every p. On compact
p sets, comparison with z=0 puts the minimizers in a common compact.
The subsequence argument then proves continuity of the unique actual
minimizer z(p). The displayed two maximizing inequalities have the
correct directions and give `grad F*(p)=z(p)`.

The superlinearity argument is valid without assuming convexity of F:
testing `R p/|p|` gives `F*(p)>=R|p|-M_R`, with M_R finite for each
fixed R. Letting R range over arbitrary finite radii proves coercivity
of `F*(p)-p.z_bar`. Its attained minimum and differentiability imply
that every z_bar equals an actual z(p_bar). The resulting affine
support touches F at every point, so F is convex. A nontrivial affine
segment would give multiple minimizing points for one supporting
tilt. Thus the claimed strict convexity also follows.

The every-center quantifier is genuinely used in both differentiability
and surjectivity. No almost-everywhere uniqueness substitution is made.

## 2. Complementary native deficits

Applying `D2 h+G>=0` to the two displayed complementary deficits yields
exactly `-alpha G-D2 B_0<=D2 W<=alpha G+D2 B_1`.
The assumed O(alpha) barrier Hessians on each fixed compact therefore
give the stated two-sided O(alpha) Hessian bound.

The anchor conclusion retains all necessary local hypotheses. Taylor
expansion at the two points `z_0+-rho e`, together with the lower bound
on W and the near-minimum upper bound at z_0, bounds each component
of the gradient at z_0 by O(alpha). The second Taylor expansion along
the anchor segment then excludes a unit gap at a fixed distance. The
separate bounded-global-field O(sqrt(alpha)) Lipschitz observation also
follows from optimizing the one-dimensional Taylor bound.

These implications apply only when both full-phase proximal maps
satisfy the strong uniqueness hypothesis with fixed penalties. They
do not establish that hypothesis for the actual native fields.

## 3. Exact nonunique receiving defect

At a spatial Maxwell contact, the minimizing definition gives
`D(y)>=U(x_*)-(x_*-y)^2/(2delta)` for every y, with equality at the
two actual contacts. The completed interval's missing receiving
height is exactly the nonnegative difference Delta_* in GPU11.
The envelope's constant completed height therefore does not bound
the true source or receiving height in the inserted interval.

For the explicit quartic example, writing u=y squared gives
`max_{u>=0}[u/(2delta)-A(u-1)^2]
=1/(2delta)+1/(16 A delta^2)`.
The prescribed lower bound on A makes D_A nonnegative. At x_*=0 the
penalized objective is exactly `U_*+A(y^2-1)^2`; its only global
minimizers are +-1, while the true missing height at y=0 is A.
Hence the defect can grow without changing either contact or the
envelope height.

The source carefully does not assign this quartic a uniform native
kinetic work budget. The resulting conclusion is the precise one:
a passage from smooth actual winners to a completed image must prove
source control on the added spatial contact gaps. An area formula
for that completed image alone does not provide it.
