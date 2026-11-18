# Spatial patches on one side of a level and classical oscillation (SPR29)

Write \(\sigma=2s\). This is an all-order, all-contrast direct
classical argument for solutions having a spatial one-sided patch at
a positive measure of ordinary time/receiving-velocity pairs. It
also gives a necessary spatial oscillation property for a sharp
sequence without this hypothesis. The kernel can have its full
original measurable dependence.

Use a backward kinetic box with top \((t_c,x_c,v_c)\), in coordinates
\[
  t=t_c+r^\sigma s,\quad
  x=x_c+r^\sigma s\,v_c+r^{1+\sigma}y,\quad
  v=v_c+r z,\qquad
  C_1=(-1,0]\times B_1\times B_1.                                  \tag{1}
\]
Write \(C_b=(-b^\sigma,0]\times B_{b^{1+\sigma}}\times B_b\) and
\(a=-s\). Fix \(P=B_{1/128}(3e_1/32)\), strictly inside the annulus
\(1/16<|y|<1/8\), and \(Z=B_{1/32}\) in receiving velocity.

## 1. A true marked sample in a spatial patch

Let \(0<\omega<1/256\) be fixed and let \(B_\omega(b)\subset P\).
There are constants \(\ell,\rho,p_\omega>0\), uniform in \(b\), with
\(J=(5/8-\ell,5/8+\ell)\) such that for any Borel
\(E\subset J\times Z\) the following actual marked experiment
succeeds with probability at least
\[
                  p_\omega\,|E|/(|J||Z|).                           \tag{2}
\]
Start anywhere in \(C_\rho\) and evolve backward with a sending-state
even row between \(\lambda,\Lambda\), equal to \(\lambda\) on
\(|w|\le\zeta\) for a sufficiently small test-dependent cutoff
\(\zeta\). Success means that before leaving
\((-1,0]\times B_{1/2}\times B_{1/2}\), an actual jump at age \(a\)
has its *true* spatial coordinate in \(B_\omega(b)\) and
\((a,V_{\rm post})\in E\). The lower bound is uniform as
\(\zeta\downarrow0\); no density of the terminal spatial coordinate
is used.

To construct the experiment, choose \(\ell\) small compared with
\(\omega\). One steering mark at age within \(\ell\) of \(1/8\)
places the velocity in a small ball about \(-2b\). A second mark at
age in \(J\) places it in \(Z\). Between the marks, the deterministic
displacement \(-(-2b)(5/8-1/8)=b\) has a strict margin to the
boundary of the desired patch. Choose \(\ell\), the steering-ball
radius, the allowed velocity-noise deviation, and \(\rho,\rho^\sigma\)
so small that the position at *every* allowed second age stays in the
patch. The velocity and position paths before that jump stay strictly
in their two half balls, and the two prescribed jump increments have
lengths bounded below. All choices are uniform for \(b\in P\).

Here is a realization with a genuinely independent proposed landing
coordinate for the second mark. Split at a fixed small radius
\(\delta>\zeta\). In each time window, while its prevelocity belongs
to the appropriate control neighborhood, extract from the
\(|w|>\delta\) kernel a fixed positive density in **postvelocity**
on the prescribed steering ball or on \(Z\), respectively. This
extraction is possible since the corresponding increments have
lengths bounded above and separated from zero. Use an independent
constant Poisson clock and a uniform postvelocity proposal for each
extraction. Off that neighborhood its clock is ignored. Generate the
remaining large kernel by thinning a separate dominating increment
proposal of intensity \(\Lambda 1_{|w|>\delta}|w|^{-d-\sigma}dw\).
These are finite uncompensated large-mark channels whose sum is the
original large row. The full large increment annulus is even; the
individual postvelocity channel does not need to be even.

Prescribe one clock ring in each of its windows, a second
(age,postvelocity) pair in \(E\), and no independent remaining large
proposals up to the end of \(J\). This independent proposal event has
probability \(c_\delta |E|/(|J||Z|)\). Conditional on its complete
configuration, the small-mark drivers are unchanged. Their
compensated sum in the state-dependent row has conditional maximal
second moment at most \(C\Lambda\delta^{2-\sigma}\), by the
martingale isometry and Doob's inequality. Realize it with additive
\(\lambda\)-stable small noise and finite residual thinnings above
\(\zeta\). The small annular compensating drift vanishes by evenness.
Choosing \(\delta\) small makes the conditional probability of
respecting all the geometric margins at least \(1/2\), uniformly in
the prescribed times and marks. On that event the distinguished
proposals are both actual jumps. This proves (2). The stopping test
can use the first successful distinguished second-window landing
before exit.

## 2. Deterministic one-sided patches imply a contraction

Normalize a classical extremal sandwich on \(C_1\) to \(|U|\le1\)
on the entire velocity receiving strip, with source at most
\(\epsilon\). Take a finite set of spatial centers \(b_j\in P\)
with \(B_\omega(b_j)\subset P\). For fixed \(0<\kappa\le1\), put
\[
 \begin{split}
 E_j^-&=\{(a,z)\in J\times Z:
       U(-a,y,z)\le1-\kappa\text{ for all }y\in B_\omega(b_j)\},\\
 E_j^+&=\{(a,z)\in J\times Z:
       U(-a,y,z)\ge-1+\kappa\text{ for all }y\in B_\omega(b_j)\}.
 \end{split}                                                        \tag{3}
\]
The sets are measurable, by continuity in \(y\) and a countable
dense test. If one set has relative volume \(\theta\), then
\[
             \operatorname{osc}_{C_\rho}U
                           \le 2-\kappa p_\omega\theta+\epsilon .    \tag{4}
\]

Indeed for \(E_j^-\) use \(G=\chi(z)(1-U)\), with smooth
\(0\le\chi\le1\) equal to one near \(\overline{B_{1/2}}\) and
supported inside \(B_{3/4}\). It is nonnegative at all receiving
velocities. The sending inequality on the half box reads
\((\partial_s+z\cdot\nabla_y)G-\mathcal M^-G\ge-\epsilon\).
Multiplication by the cutoff only decreases the velocity generators
there since \(1-U\ge0\). The cutoff makes the inequality continuous
and hence pointwise in the interior. Select its minimizing even row,
and replace the row on \(|w|\le\zeta\) by \(\lambda\). The error is
at most \(C_G\zeta^{2-\sigma}\) for this fixed classical test on
the compact comparison region. Its backward generator applied to
\(G\) is at most \(\epsilon+C_G\zeta^{2-\sigma}\). A spatial cutoff
outside this region leaves the stopped calculation unchanged. At
the genuine landing in (2), \(G\ge\kappa\). At every other stopping
outcome \(G\ge0\). Dynkin's formula up to the landing, box exit or
window end gives \(1-U\ge\kappa p_\omega\theta-\epsilon\) at all
starts after letting \(\zeta\downarrow0\). For \(E_j^+\) use
\(\chi(1+U)\). This proves (4).

More quantitatively, if the inner oscillation is at least \(2-h\),
*each* set in (3) has relative volume at most
\((h+\epsilon)/(\kappa p_\omega)\). This conclusion requires no
shape hypothesis. On a sequence with \(h,\epsilon\to0\), for each
fixed finite family of such balls and each fixed \(\kappa>0\),
outside a vanishing subset of the genuine time/velocity observation
window **every ball contains a spatial value above \(1-\kappa\) and
another below \(-1+\kappa\) at that same time and velocity**. The
window and constants depend on the spatial radius before these limits
are taken. This supplies a deterministic necessary condition for a
near-full classical oscillation at the two scales in (4).

## 3. Full iteration and classes of classical solutions

Suppose, uniformly over every sufficiently small box (1) centered in
the output, every affine normalization with \(|U|\le1\) in \(C_1\)
has the following property. With fixed \(\omega,\kappa,\theta>0\)
and a fixed finite family of centers, some set in (3) has relative
volume at least \(\theta\). Clipping exterior velocities outside the
box does not enter (3). Then the original Euclidean interior Hölder
conclusion holds with additional dependence on these fixed data.

Here are the receiving-tail details. First use the essential bound
on the original strip by clipping negligible exterior values, as in
CB7 and PSH. Under (1) the transport and both generators gain
\(r^\sigma\). Use half-widths \(a_k=\eta^{k\beta}\) for successive
nested intervals containing the function on \(C_{\eta^k}\), where
\(\eta=\rho\) (one may decrease \(\rho\)). On the whole receiving
strip of the \(k\)-th unit rescaling the centered and divided function
satisfies
\[
        |U_k(s,y,z)|\le 2\eta^{-\beta}
                                \max(1,|z|)^\beta-1.                 \tag{5}
\]
For each larger containing velocity ring use the corresponding
earlier interval and nesting, or use the original global bound
outside the initial velocity ring. The time and spatial coordinates
on the smaller box are contained in the earlier backward boxes
about the same Galilean center. Clipping \(U_k\) to \([-1,1]\) leaves
it unchanged throughout \(C_1\). On the comparison half box its
two-sided generator error from the exterior receivers is at most
\[
 C_{d,\sigma}\Lambda
 \left[\frac{\eta^{-\beta}}{\sigma-\beta}-\frac1\sigma\right].
\]
This tends to zero as \(\beta\downarrow0\). Apply the one-step proof
of (4) there; its cutoff and all paths only need the sandwich on the
half box. Choose \(\beta<\min(1,\sigma)\) such that the error is at
most \(\kappa p_\omega\theta/4\) and
\(2\eta^\beta\ge2-\kappa p_\omega\theta/2\). The initial amplitude
normalization can make the source at most
\(\kappa p_\omega\theta/4\); at later scales this source is multiplied
by \(\eta^{k(\sigma-\beta)}\). Thus the next interval of half-width
\(a_{k+1}\) can be chosen inside the preceding one. This proves
\(\operatorname{osc}_{C_r} f\le C(\|f\|_\infty+\|h\|_\infty)r^\beta\)
in normalized coordinates. A fixed initial physical box fits within
the original domain around every output top, using only a past
margin. Centering at the later physical time for a close pair bounds
its kinetic distance by a constant times the Euclidean distance to
power \(1/(1+\sigma)\), since \(|v_c|\le1/2\). We obtain the
Euclidean exponent \(\beta/(1+\sigma)\).

Each of the following classes supplies the patch property, with full
arbitrary time and velocity dependence and unrestricted original
exterior values. The slice conditions need only hold for almost
every \((t,v)\) throughout the local interior charts. A fixed
positive relative measure at the required observation windows also
suffices directly in (3). The regularity and amplitude constants
depend on the indicated complexity or aperture bound.

* Suppose on each spatial slice, at every threshold, the sublevel
  set or the superlevel set is convex on the spatial chart.
  Quasiconvex or quasiconcave spatial profiles are included, even
  when this choice varies with \((t,v)\). At the normalized midpoint
  take that convex set \(K\) within \(P=B_R(c)\). If it contains
  \(B_{R/4}(c)\) we have a one-sided ball. Otherwise take a point of
  that smaller ball outside \(K\); separation from the relatively
  closed convex set gives a supporting half space on the other side
  that contains a ball of radius \(R/8\) within \(P\). The empty-set
  case is immediate. Thus every slice has a fixed-size ball of one
  of the two signs. The same argument successively finds a ball
  on which membership in each of \(N\) convex primitives is constant.
  It therefore covers sublevel sets given by Boolean combinations of
  at most \(N\) convex sets. For a convex primitive with a nonclosed
  boundary convention, use a ball in its relative full-dimensional
  interior, a ball separated from its closure, or a ball away from its
  lower-dimensional affine hull. The sizes in successive choices
  cost only a constant depending on \(N\).
* A slice nondecreasing in an entire spatial cone of fixed nonzero
  aperture has the property. Its axis may depend arbitrarily on
  \((t,v)\). At the center of \(P\), use an increasing cone if its
  value is above the midpoint or a decreasing cone if it is below.
  A fixed-radius ball on that side is contained in \(P\).
* In one spatial dimension it suffices that
  \(\operatorname{Var}_I f(t,\cdot,v)\le N\operatorname{osc}_I
  f(t,\cdot,v)\) on all local intervals, with a common finite \(N\).
  This includes a uniform finite number of monotonicity intervals or
  a uniform finite bound on the number of preimages of almost every
  height, by the ordinary one-dimensional area formula. Divide \(P\)
  into more than \(4N\) equal intervals. The sum of their oscillations
  is at most the variation, bounded by \(2N\) in this normalization.
  Some interval has oscillation at most \(1/2\), so on the whole
  interval \(U\le1/2\) or \(U\ge-1/2\). Use a fixed smaller
  subinterval in it.
* Another class in every \(d\) consists of slices whose sublevel sets
  in a spatial chart are Boolean combinations of at most \(N\)
  polynomial sign conditions of degrees at most \(N\), with arbitrary
  real coefficients depending on the slice and threshold. On a ball,
  a nonzero polynomial of degree at most \(N\) has a fixed-relative-
  size subball with constant strict sign. To check this, rescale to
  the unit ball and divide by its supremum norm there. Finite
  dimensional norm equivalence gives a fixed positive lower bound
  for its supremum on the half ball and a uniform gradient upper
  bound on the unit ball. A small ball around a point in the half
  ball attaining a fixed lower height has constant strict sign.
  Identically zero polynomials have fixed status. Apply the
  subball choice successively for all the primitives.

In each case fit a strictly smaller ball from a finite preassigned
net inside every slice's asserted ball. The number of centers and
the remaining radius depend only on the displayed uniform data.
At least one sign and one center occur on relative
\((a,z)\)-volume at least the reciprocal of twice that number,
using the measurable sets (3). This proves the hypothesis of the
one-scale theorem at each normalization. No selection of measurable
axes, convex representations, or coefficients is required.

In the unrestricted problem the spatial slices can have arbitrarily
many interlacing upper and lower levels. Estimate (2) samples a
whole spatial patch with an ordinary mark, and (4) quantifies exactly
what this mechanism forces when such patches disappear.
