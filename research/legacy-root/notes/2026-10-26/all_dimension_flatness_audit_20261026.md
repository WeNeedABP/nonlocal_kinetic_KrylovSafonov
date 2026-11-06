# Separate parent review of the all-dimensional flatness estimate

CANDIDATE_VERSION: `all_dimension_flatness_20261026.md`, frozen Git blob
`3dc09002abf74b039b3e45dfc588bf160afd1d2b`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root` read the complete source and
reconstructed the displayed argument after the separate worker wrote it.
The parent had suggested the broad doubling-variable approach and received
progress messages. This is separate-agent mathematical scrutiny with shared
context, not a fresh-context audit, formal proof, or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: ADF1–7, including the explicit derivative
loss, essential-norm contact interface, compactness under the extra
`epsilon log(2+D_b)->0` premise, and the radial-solution corollary.
No estimate obtaining velocity flatness from the target is supplied.
No claim of the unrestricted Holder theorem is reviewed.

VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## Most fragile step reconstructed

Set `e=(x-y)/rho`, `W=v-w`, and
`P=kappa(|v-ae|^2+|w+ae|^2)`. Since
`D_x e=(I-e tensor e)/rho` and `D_y e=-D_x e`, direct differentiation gives

    (v.D_x+w.D_y)P = -2 kappa a |W_perp|^2/rho.

Each independent velocity contact compares with its own center, giving
`kappa|v-ae|^2<=epsilon` and `kappa|w+ae|^2<=epsilon`.
Thus `W.e>=3/4` and `kappa|W_perp|^2<=4epsilon`.
The negative angular term cannot be discarded in general dimensions.

The source's added logarithmic penalty has derivative
`16epsilon/(rho+epsilon/D_b)`. A doubled maximum with excess greater
than `4epsilon` satisfies `D_b rho+2epsilon>4epsilon`, so
`rho>2epsilon/D_b`. Therefore its positive transport contribution is at
least `8epsilon/rho`, while the angular loss is at most
`4epsilon/rho` (a=1/2). This is a genuine signed absorption.

For the boundary weight `L=KN A0`, the derivative bound is
`|D L|<=C A0 L`. At a positive maximum `rho L<=2M`, whence
`rho A0<=2M/(KN)`. It follows that all derivatives of the boundary
weight cost at most `(CM/(KN))L`, made smaller than `(3/8)L` by
choosing the structural K large. The remaining positive transport
then contradicts the contact bound `T f(x,v)-T f(y,w)<=CN`.

## Other checks and limitations

- Velocity contacts lie in `B_(5/8)`, leaving a fixed neighborhood for
  the local nonlocal operator. The exterior tail is bounded by the
  essential strip norm. Continuity of the truncated extremal bounds
  extends the almost-everywhere source inequality to contact points.
- The potentially simultaneous approach to a boundary and the spatial
  diagonal is covered: positivity forces `rho->0`, and the finite
  individual `D_b` plus velocity flatness makes the limiting excess at
  most `2epsilon`. No structural derivative bound is claimed here.
- At the upper endpoint t=b a left time derivative of the doubled
  maximum has the required nonnegative sign. Interior maxima have zero
  time derivative. The spatial argument is consequently parabolic in
  the correct direction.
- Radial cone comparison in ADF5 is dimension independent and only
  gives endpoint comparisons, which suffice for the time estimate.
  No intersection of two higher-dimensional curves is asserted.
- In d=1 the angular term vanishes. For a velocity-radial solution,
  choosing aligned optimizers at each fixed velocity radius also makes
  it vanish; the additional hypothesis is on the solution, not inferred
  from the kernel.
- ADF1.2 is essential to the stated compactness deduction. Local
  classical regularity makes each D_b finite but gives no uniform
  bound for a sequence. The target remains unresolved.

ISSUES: None requiring repair in the checked scope. The logarithmic
dependence and the extra fiber-flatness premise must remain visible in
every summary.
