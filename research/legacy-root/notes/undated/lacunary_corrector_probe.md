# A pointwise obstruction to repairing a spatial wave by small correctors

**Status: CHECKED author proof; independent review requested.** This addresses the new sign-selected lacunary amplification from `small_contrast_probe.md`. It does not rule out order-one nonseparable profiles and does not establish the target estimate.

## LC1 — Arbitrarily oscillatory small correctors cannot cancel a large spatial transport term

Fix the target parameters `d,s,lambda,Lambda`, put `sigma=2s`, and let `F` be a bounded `C^1` real function with
\[
F'(\theta)\ge c_F>0\quad\hbox{on }I=[\theta_0-r,\theta_0+r].
\]
There are constants `epsilon_0>0`, `c>0`, `C<infinity` and `n_0`, depending only on this fixed interval/derivative data, the target parameters and fixed interior cutoff choices, with the following property. Suppose `n>=n_0` and a bounded target solution, in the explicit local `C^1(t,x)/C^2(v)` domain with compact-continuous derivatives, has the form
\[
f(t,x,v)=F(nx_1)+g(t,x,v),\qquad
\|g\|_{L^\infty(D)}\le\varepsilon\le\varepsilon_0.
\tag{LC1.1}
\]
Then its source satisfies
\[
\|h\|_{L^\infty(Q)}\ge c n-C\varepsilon.
\tag{LC1.2}
\]
The kernel may have the full permitted measurable dependence on `(t,x,v,w)`. No derivative, frequency, separation, or sign restrictions are imposed on `g`. Both displayed norms can be essential norms. A negative interval for `F'` is treated by choosing a negative first velocity coordinate instead.

### Compact contact construction

Choose a fixed closed time interval `J` strictly inside `(1/2,1)`, a spatial transverse ball `B_rho` strictly inside `B_(1/2)`, and a velocity ball `B_eta(v_*)` with
\[
v_*=(1/4,0,\ldots,0),\qquad \eta<1/8.
\]
For sufficiently large `n`, the closed spatial cell `(I/n) times closure(B_rho)` lies in `B_(1/2)`. In dimension one omit the transverse coordinates. Choose smooth nonnegative penalties `P_t,P_theta,P_perp,P_v`, each zero at its center and at least one on the corresponding time, phase, transverse, or velocity-cell boundary. Arrange `P_v=1` outside `B_eta(v_*)`, and keep it smooth and bounded on all velocity space. All cutoffs except the argument `nx_1` are fixed, independently of `n`.

For `epsilon>0`, maximize
\[
f(t,x,v)-F(nx_1)
-4\varepsilon\bigl[P_t(t)+P_\theta(nx_1)+P_\perp(x_\perp)+P_v(v)\bigr]
\tag{LC1.3}
\]
over the closed time/spatial cell and `v in closure(B_(3/4))`. Since `g` is continuous on this compact subset of the classical domain, its essential bound is pointwise there. At the center (LC1.3) is at least `-epsilon`, while every indicated boundary has value at most `-3epsilon`. Therefore a maximizing point lies in the interior of every cell, and in particular has `v_1>=1/8`. Let
\[
\phi=F(nx_1)+4\varepsilon(P_t+P_\theta+P_\perp+P_v)
\]
be its touching function. Equality of the transport derivatives gives
\[
Tf=T\phi
\ge \frac n8\bigl(c_F-4\varepsilon\|P'_\theta\|_\infty\bigr)
-C_0\varepsilon
\ge \frac{c_F}{16}n-C_0\varepsilon,
\tag{LC1.4}
\]
provided `epsilon_0<=c_F/(8||P'_theta||_infinity)`. The transverse and time derivatives contribute only `C_0 epsilon`, since the base velocity remains in the fixed interior ball.

### The nonlocal term at the contact, including essential-source bounds

Fix a small radius `r_0>0` such that all velocities within distance `r_0` of this fixed velocity ball stay strictly inside `B_(3/4)`. At the maximizing point, comparison with (LC1.3) at the same time/position and any receiving velocity in `B_(3/4)` gives
\[
\delta_w^2f\le4\varepsilon\delta_w^2P_v,
\qquad |w|<r_0.
\]
Consequently the small-increment extremal integral is at most `C_1 epsilon`, by the fixed Hessian bound for `P_v` and `sigma<2`.

For almost every time/position fiber, the essential bound in (LC1.1) gives `|delta_w^2 f|<=4 epsilon` for almost every receiving increment, because the velocity-independent term `F(nx_1)` cancels. Thus, almost everywhere near the compact contact region,
\[
Tf\le \mathcal M^+_{|w|<r_0}f
+2\Lambda\varepsilon\int_{|w|\ge r_0}|w|^{-d-\sigma}dw
+\|h\|_\infty.
\tag{LC1.5}
\]
The small-increment expression is continuous on that region: compact-continuous local velocity Hessians dominate the singularity, and the remaining bounded annulus is handled by continuity. The transport derivative is also continuous. Therefore (LC1.5), with its constant tail bound, extends from almost every point to the maximizing point. This avoids imposing continuity on exterior velocity data or a pointwise representative bound on `h`.

Combining (LC1.4) and (LC1.5) proves (LC1.2). If `epsilon=0`, the same conclusion follows directly from the velocity-independent profile, or by applying the result with arbitrarily small positive upper bounds for `g`.

## LC2 — Consequence for the sign-selected lacunary mechanism

The smooth sums
\[
u_N(v)=\sum_{j=1}^Nq^{-j\sigma}\cos(q^jv)
\]
have uniformly bounded amplitude while their absolute second-difference operator can grow like `N`. The new small-contrast calculation exploits that fact to refute a linear graph-norm absorption estimate. A proposed target counterexample might try `F(nx_1)+delta u_N(v)`, choose `N` much larger than `n/delta`, and select the kernel to cancel the large spatial transport on most velocities.

LC1 shows that **no uniformly small-amplitude repair of this type works pointwise**, even if the correction is allowed arbitrary dependence on all of `(t,x,v)` and many more scales. Somewhere in the compact contact region the source defect is at least `c n-C epsilon`. Rare phase-alignment regions therefore cannot simply be patched by additional uniformly small-amplitude correctors. The argument uses the equation only at a contact selected after the entire correction is assembled, so locating or moving individual bad phases does not evade it.

This does not say that the lacunary amplification is irrelevant to the full problem. A construction with order-one velocity dependence, a main profile that changes substantially with velocity, or no uniformly dominant spatial component is outside LC1. No admissible family violating every positive Holder exponent has been produced.
