# Whole-source audit of the singular Hessian / Monge--Ampere obstruction

Reviewer: `/root/fresh_projected_mechanism`, 2026-10-25.

Frozen complete source:
`singular_hessian_ma_obstruction_20261025.md`, blob
`e108ff7dd988525712194acd2aad19de056af350`.

Verdict: **NO_GAP_FOUND** in SHM1--SHM4. The explicit convex example has
an entirely singular Hessian and common positive mass between that Hessian
and its Alexandrov Monge--Ampere measure. The stated shear supplies finite
probability moment geometry with bounded velocity polar. It remains a
geometric example, with no admissible elliptic kinetic collision law.

## Review provenance

The author and I independently found the same dyadic-plane envelope during
the current discussion, before exchanging formulas. I then suggested the
bounded-velocity shear and the author reconstructed it. This is a complete
separate written reconstruction with overlapping derivation provenance,
not a fresh-context independent audit. I read the full frozen source,
verified its hash, and checked the following points explicitly.

## Reconstruction of the entire argument

1. The finite dyadic grids give
   F_n(t)=t^2-dist(t,delta_n Z cap[-2,2])^2 on [-2,2], with error at most
   delta_n^2/4. The plane slopes are uniformly bounded in both coordinates,
   so their supremum is a finite globally Lipschitz convex function.
   At every off-axis point in |t|<2, a level delta_n<4|x| gives a strictly
   positive gap above t^2+|x|. Uniform convergence of high-level errors on
   a compact neighborhood excludes all sufficiently fine levels there.
   Hence only finitely many planes are active locally.

2. Outside [-2,2], every level selects the same endpoint grid point, and
   the coarsest normal slope dominates. Near t=+/-2 at x nonzero, that
   level retains a strict advantage over all sufficiently fine levels.
   Thus local polyhedrality holds everywhere off the axis. A countable
   local cover shows that the Hessian is supported on countably many
   edges and the axis, so it is entirely singular.

3. At (t,0), |t|<2, the function equals t^2. Every plane with slope
   (2t,z), |z|<=1, supports it globally: the limiting supremum over
   a in[-2,2] dominates the t-supporting affine function at all base
   points, and |x|>=zx. The union of those subgradient segments over
   a Borel set A has area 4|A|. This proves the lower Monge--Ampere
   measure on the axis without needing equality of the full subgradient.

4. At a nondyadic t, no fixed level reaches t^2. Active levels therefore
   tend to infinity as x tends to zero, their normal slopes tend to +/-1,
   and their tangential grid slopes tend to2t by the displayed squared
   error bound. The one-sided BV traces have jump (0,2), giving the
   Hessian restriction 2 e_x tensor e_x dt. Convex Lipschitz Hessians
   have O(radius) mass in planar balls, so the countable exceptional
   points contribute no atoms. The two measures therefore share an
   explicit nonzero multiple of dt on the axis.

5. On a cross-level ridge, nearest-grid distances give
   2|a-b|<=delta_n+delta_m and delta_m<=delta_n/2, hence |dx/dt|<=3.
   Same-level ridges have t constant. Under tau=t+x/10, y=x, finite
   slopes become v/(1+v/10), bounded by30/7, and the former vertical
   ridges have new slope10. The axis has slope0. Every Hessian-carrying
   direction has a nonzero new time projection and |u|<=10.

6. Pullback of the positive Hessian under this linear shear preserves
   rank-one positivity. Setting m=W_yy/2, j=-W_tau,y/2 and q=W_tau,tau/2
   gives j=u m and q=u^2m on every ridge. Vertices have no Hessian mass.
   Commutation of derivatives yields both source-free moment equations.
   The shear and its transpose have determinant one, preserving the
   Monge--Ampere overlap; directly, the normal gradient jump stays two.

7. At fixed tau and large positive y, the active endpoint is a=-2 and
   W_y=19/10. At large negative y, a=2 and W_y=-19/10. Consequently
   m_tau has mass19/10. Its support is uniformly bounded on compact
   time intervals. Division by19/10 gives a probability law of spatial
   marginals, and |u|<=10 supplies all finite velocity moments claimed.
   Nonzero time projections of the ridges (or direct spatial-derivative
   disintegration) justify m=d tau m_tau.

## Scope of the obstruction

The example has jump ridges and spatial atoms on typical time slices.
It does not settle a refined claim about C1 convex functions with entirely
Cantor Hessians and nonatomic spatial marginals. It also does not satisfy
the full velocity-score equations with positive elliptic collision
production. No target counterexample or failure of CCR's explicitly
unproved current-rigidity interface follows from this audit.
