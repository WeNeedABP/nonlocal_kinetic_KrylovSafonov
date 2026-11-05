# A moment-free normalized multi-copy crossing budget

Written 2026-10-25 by `compactness_rigidity`. This is a positive auxiliary
identity for actual full-kernel laws in one spatial and velocity dimension.
It removes the absolute velocity amplitude from one crossing weight by
using sufficiently many independent copies. It does not remove the missing
localization of the auxiliary copies to the crossing fiber.

## NMR1 — Large-copy inverse velocity moments after positive time

Let `(X_i,V_i)`, `i=1,...,N`, be independent actual whole-space kinetic
processes with the full increment-even bounds `lambda, Lambda`, exponent
`0<sigma<2`, and bounded-test Dynkin formulas. No velocity moment is assumed.
Fix `0<t_*<T`. The terminal velocity slab bound in
`terminal_affine_barrier.md`, TAB1 with zero spatial covector, gives

\[
 \sup_a\mathbb P(|V_i(t)-a|<\rho)\le K\rho^\kappa,
 \qquad t\in[t_*,T],\quad0<\rho\le1, \tag{NMR1.1}
\]

for structural `kappa>0` and `K` also depending on `t_*`. The bound is
uniform in the initial point, so arbitrary initial distributions are
allowed. The copies need not have identical laws, but they must be
independent. This note assumes the same actual-process scope as TAB and
does not construct a new rough martingale problem.

Set

\[
 \bar V=N^{-1}\sum_iV_i,\qquad
 R^2=\sum_i(V_i-\bar V)^2,
\]

and let `B_i` be the analogous Euclidean spread of the other `N-1`
velocities about their own mean. If `B_i<rho`, all those velocities are
within `2rho` of any one of them. Conditioning on that reference velocity
and using independence therefore gives

\[
 \mathbb P(B_i<\rho)\le C_N K^{N-2}\rho^{\kappa(N-2)}.
\]

Layer cake implies a uniform bound on `E B_i^(-q)` for every
`q<kappa(N-2)`. Choose and fix N so large that

\[
 \kappa(N-2)>1+\sigma. \tag{NMR1.2}
\]

Then all `E B_i^(-1-sigma)` and `E R^(-1)` are bounded uniformly on
`[t_*,T]`. The constant may be large and depends on N and `t_*`, but not
on a small-jump approximation scale or on the initial velocity moments.

## NMR2 — Exact normalized crossing estimate

Let eta_delta be any nonnegative smooth even probability density on the
spatial line and let

\[
 S_\delta(y)=2\int_{-\infty}^y\eta_\delta(z)\,dz-1.
\]

For `epsilon>0`, use the bounded smooth test

\[
 H_{\epsilon,\delta}(X,V)
 =-\frac{\displaystyle\sum_{i<j}
     S_\delta(X_i-X_j)(V_i-V_j)}{\epsilon^2+R^2}. \tag{NMR2.1}
\]

At fixed positions its numerator is a linear form `sum_i a_i(X)V_i`
whose coefficients sum to zero and have absolute values bounded by `N-1`.
Consequently

\[
 |H_{\epsilon,\delta}|\le C_N R^{-1}
\]

away from `R=0`, a set of probability zero at every positive time by
NMR1. The deterministic transport derivative is exactly

\[
 T H_{\epsilon,\delta}
 =-2\sum_{i<j}\eta_\delta(X_i-X_j)
              \frac{|V_i-V_j|^2}{\epsilon^2+R^2}. \tag{NMR2.2}
\]

There is no transport derivative of R because it depends only on the
velocities. The sum-zero numerator also removes the common absolute
velocity from the potentially unbounded transport terms.

For each velocity-coordinate jump generator, the pointwise absolute bound

\[
 |L_iH_{\epsilon,\delta}|
 \le C_N\Lambda(\epsilon^2+B_i^2)^{-(1+\sigma)/2} \tag{NMR2.3}
\]

is uniform in all positions and the jumping velocity. To verify it, fix
the other velocities and write their mean as m and `u=V_i-m`. Then

\[
 R^2=B_i^2+\frac{N-1}{N}u^2,
\]

and the numerator is `a_i u+l`, with `|l|<=C_N B_i`. For
`b=(epsilon^2+B_i^2)^(1/2)`, the resulting scalar test has the form
`b^(-1)h(u/b)`, where h and its first two derivatives are bounded by
constants depending only on N. Split its centered jump integral at b;
the Hessian bound handles small increments and boundedness handles the
tail. This proves NMR2.3 for the actual merely measurable even coefficient.

The expectation of its right side is uniformly bounded by NMR1. Dynkin's
formula and NMR2.2 therefore yield

\[
 \boxed{\quad
 \mathbb E\int_{t_*}^T\sum_{i<j}
 \eta_\delta(X_i-X_j)\frac{|V_i-V_j|^2}{R^2}\,dt
 \le C(t_*,T,N,\sigma,\lambda,\Lambda).
 \quad} \tag{NMR2.4}
\]

For rigor first keep epsilon positive and localize by increasing compact
phase-space exits. At this fixed epsilon the test is globally bounded by
`C_N/epsilon`. For an arbitrary smooth probability density eta_delta its
transport derivative need not be globally bounded, but the negative of
that derivative is nonnegative and is locally bounded. Its jump generator
is controlled as above, with a time-integrable expectation. Thus remove
localization at fixed epsilon by bounded convergence on the endpoints,
the integrable jump-generator bound, and monotone convergence on the
nonnegative transport integral. At the now deterministic endpoints `t_*`
and T, NMR1 supplies the
uniform-in-epsilon bound by `E R^(-1)`. Let epsilon decrease to zero by
monotone convergence on the nonnegative transport term. No inverse-moment
estimate at arbitrary localization stopping times is being inferred from
the deterministic-time Frostman estimate. For usual bounded mollifiers,
one can instead use the globally bounded-test Dynkin formula directly at
each epsilon.
The proof uses an absolute jump bound, not an unproved favorable sign
of the normalized rank test.

The constant is independent of delta and of the shape of its normalized
nonnegative spatial mollifier. No spatial density or crossing trace is
assumed; the displayed mollified integral is the conclusion. A bounded
potential killing can be handled with its additional absolute endpoint
cost, but arbitrary boundary killing is not asserted here.

## NMR3 — Why high-dimensional radial positivity is not a shortcut

A tempting alternative is to add a large multiple of `-R^(-1)` and
declare its coordinate-stable generator positive in sufficiently large
dimension. This fails pointwise. If all velocities except one are equal,
the jump line of the outlying coordinate passes through `R=0`. The
negative singularity along that one-dimensional jump line makes the
uncapped `-R^(-1)` generator negatively divergent. Increasing N does not
remove that alignment.

The expectation argument in NMR1--2 avoids this mistake: it pays the
near-alignment using the inverse spread of the other independent copies.
It does not assert a uniform pointwise extremal inequality.

## NMR4 — The unresolved spatial localization is essential

At an interface `X_i=X_j`, the other `N-2` copies are not forced to be at
that spatial point. Their velocities can keep R macroscopic even when the
two velocities in the crossing fiber are almost equal. Thus NMR2.4 does
not bound the unweighted spatial collision density.

A fixed-time diagnostic makes the distinction exact. Take a smooth
compactly supported spatial density rho and the monokinetic measure
`mu(dx,dv)=rho(x)dx delta_x(dv)`. Independent velocities have a bounded
density, so with large N the inverse-spread moments in NMR1 are finite.
At a coincident pair position, however, its relative velocity is zero,
while the remaining velocities are almost surely not all equal. The
normalized pair trace therefore vanishes, whereas the ordinary spatial
collision density is `integral rho^2`. This measure is only an algebraic
diagnostic; it is not claimed to solve the positive-noise kinetic equation.

To use NMR2.4 for projected occupation, a new argument must localize the
auxiliary copies to the same spatial fiber, or pay the extra transport
terms caused by such localization. Neither independence of the copies
nor the terminal velocity Frostman bound provides that missing step.

Status: author-checked auxiliary theorem and method diagnostic; independent
whole review pending. The original target remains unresolved.
