# Paying the native transverse crossing by actual spatial densities

**CCD30 v1, 18 November 2026.** This note proves an actual-law sufficient
criterion for the scalar crossing step. Uniform `L^p(dt dx)` spatial
densities of the two relevant genuine marginal populations, for `p>2`,
pay the crossing trace of bounded coarse receiving brackets. At the
endpoint, a uniform `L^2` bound together with uniform integrability of
the squared densities suffices. These density premises are not known
for the unrestricted original row class. The statement is a proved
conditional implication, not the original Hölder theorem.

Status: written proof and self-check; independent audit pending.

## 1. Exact native input and the bracket to be tested

Use the original one-dimensional rows, their genuine independently
joined marginal paths, and the transverse preparation in MST29:
`research/2026-11-18-morning-continuation/notes/geometry_transverse_secants_and_native_crossing_trace.md`,
blob `0aa5d0a42b20eeaff0d0aa3e517be3337a78e5d0`, matching review
`3e74dbb02eb21b62412d24105c44d4f23c12ee29`. The two original paths have
continuous positions `X^i`, cadlag velocities `V^i`, and `X'=V`. On a
positive-probability product of separate successful events, over a
fixed buffered strip `I`, their velocity ranges are compact and
disjoint, with

\[
       0<a\le V_t^0-V_t^1\le b<\infty.
 \tag{1}
\]

Their position difference crosses zero with fixed opposite margins
at the endpoints. Let `S` be the unique crossing on these events.
MST29 verifies that both velocities are continuous at `S` almost
surely and identifies the trace weight as a bounded positive factor
times `1/|V^0_S-V^1_S|`. The factor from the finite no-prior-tag
survival changes is bounded relative to the independent original
path laws. Neither an original jump at `S` nor a same-time tag density
is asserted.

Work first at a fixed classical native approximation and fixed sharp
parameter. Its two bounded receiving hinges `a_0,a_1` take values in
`[0,delta_h]`, have disjoint receiving supports at a common `(t,x,u)`,
and retain their own near-cap values on the successful senders except
for a marginal error paid by their original deficits. Let `J` be a
compact common receiving-velocity interval strictly separated from
the two successful sending velocity ranges. Choose bounded continuous
cutoffs `chi_i(t,x,v)` equal to one on these successful sending
phases, with compact support separated from `J` in velocity. Set

\[
 G_i(t,x,v)=\chi_i(t,x,v)
     \int_J |a_i(t,x,u)-a_i(t,x,v)|^2\,du.
 \tag{2}
\]

For continuous classical hinges, `G_i` is bounded and continuous,
including at the actual crossing. Uniformly,

\[
 0\le G_i\le C,\qquad
 G_i(t,x,v)\le C\Gamma_{q_i}(a_i)(t,x,v).
 \tag{3}
\]

The second inequality uses only the true lower landing density on
the compact separated pair of sending and receiving velocity sets.
It involves the actual full physical jump bracket, which includes
all receiving tails. No regularity of the row is required because
the continuous test (2) uses Lebesgue `du`, and (3) supplies its
comparison with the measurable true row.

Thus the original native bracket budget yields

\[
 \mathbb E_i\int_I G_i(t,Z^i_t)\,dt\le E,
 \qquad E=O(\alpha)+o_j(1).
 \tag{4}
\]

The trace lower bound of MST29 also survives this replacement: at a
successful crossing where both sending hinges are above
`delta_h-eta`, their receiving hinges are disjoint for every `u in J`.
For each such `u`, at least one squared sending-to-receiving
difference in (2) is at least `(delta_h-eta)^2`. Consequently the
crossing trace of `G_0+G_1` has a fixed positive lower bound after the
native limits. This is the same finite receiving interval used by
MST29, with the physical ellipticity factor in (3) kept explicit.

## 2. The trace as a genuine spatial coincidence current

Let `eta_epsilon` be a nonnegative smooth approximate identity on
the real line. On the successful product events, scalar change of
variables for the strictly monotone function
`D_t=X_t^0-X_t^1` gives, pathwise,

\[
 \lim_{\varepsilon\downarrow0}
 \int_I \eta_\varepsilon(D_t)
      [G_0(t,Z^0_t)+G_1(t,Z^1_t)]\,dt
 =\frac{G_0(S,Z^0_S)+G_1(S,Z^1_S)}{|V^0_S-V^1_S|}.
 \tag{5}
\]

Indeed the inverse of `D` is uniformly Lipschitz by (1), its
derivative at the crossing is the reciprocal of the nonzero continuous
relative velocity there, and the numerator is continuous at the
crossing. The same statement holds with the bounded survival weight
of MST29. For an upper bound, apply Fatou on the successful events,
then discard the events and dominate that survival weight by its
fixed constant. Hence the desired crossing trace is at most a fixed
multiple of

\[
 \liminf_{\varepsilon\downarrow0}
 \mathbb E_0\mathbb E_1\int_I\eta_\varepsilon(X_t^0-X_t^1)
             [G_0(t,Z_t^0)+G_1(t,Z_t^1)]\,dt.
 \tag{6}
\]

No joint optional sampling is used in this upper bound. It uses the
independent joining, the actual own-law ordinary-time budgets, and
the pathwise coarea identity at the already genuine crossing.

## 3. The `L^p`, `p>2`, criterion and its rate

Assume the actual spatial marginal measures have densities

\[
 \mathbb P_i(X_t^i\in dx)\,dt=\rho_i(t,x)\,dt\,dx,
 \qquad \|\rho_i\|_{L^p(I\times\mathbb R)}\le M,
 \quad p>2,
 \tag{7}
\]

uniformly along the native approximation and sharp-parameter family.
Only a fixed sufficiently large spatial compact is needed if the
cutoffs and coincidence mollifiers are confined to that compact.

The measures

\[
 \mathbb E_i[G_i(t,Z_t^i)\,\delta_{X_t^i}(dx)]\,dt
\]

then have densities `g_i(t,x)` satisfying

\[
 0\le g_i\le C\rho_i,\qquad
 \|g_i\|_1\le E,\qquad\|g_i\|_p\le CM.
 \tag{8}
\]

Independence and Tonelli rewrite the `G_0` summand in (6), before
taking the limit, as

\[
 \int g_0(t,x)(\eta_\varepsilon*\rho_1(t,\cdot))(x)\,dx\,dt.
 \tag{9}
\]

Spatial convolution is a contraction on spacetime `L^p`. With
`p'=p/(p-1)`, interpolation in (8) gives

\[
 \|g_0\|_{p'}\le E^{\theta}(CM)^{1-\theta},
 \qquad \theta=\frac{p-2}{p-1}>0.
 \tag{10}
\]

Hölder therefore bounds (9), uniformly in `epsilon`, by
`C M^{2-theta} E^theta`. The other summand has the same bound. Thus
the true bounded-coarse-bracket crossing trace obeys

\[
       \operatorname{Trace}(G_0+G_1)
                  \le C M^{2-\theta} E^\theta.
 \tag{11}
\]

Take the classical approximation limit at fixed `alpha`, then
`alpha` to zero, exactly in the order of MST29. Under the uniform
density premise, (11) tends to zero, contradicting its positive
native crossing lower bound. This closes the scalar native crossing
contradiction for any coefficient class for which (7) is available
uniformly on those actual populations.

Different exponents `p_0,p_1>1` are allowed provided
`1/p_0+1/p_1<1`. For the first summand use

\[
 \theta_0=
 \frac{1-1/p_0-1/p_1}{1-1/p_0}>0
\]

in the interpolation of `g_0`, and exchange the indices for the
second. Equality is the endpoint discussed next.

## 4. The critical `L^2` endpoint

Suppose instead that `||rho_i||_2<=M` and the squared densities are
uniformly integrable, uniformly along the entire native family:

\[
 \omega(R):=\sup_i\sup_{\rm native\ family}
     \int_{\{\rho_i>R\}}\rho_i^2\,dt\,dx\longrightarrow0
              \quad(R\to\infty).
 \tag{12}
\]

By (8),

\[
 \|g_i\|_2^2\le CR E+C^2\omega(R).
 \tag{13}
\]

First fix `R`, let `E` decrease to zero, and then let `R` increase.
The right side tends to zero. Cauchy–Schwarz in (9) now proves the
same vanishing crossing trace, with no density bound at an individual
time. For example a uniform bound

\[
 \int\rho_i^2[\log(e+\rho_i)]^a\,dt\,dx\le M_a,
                  \qquad a>0,
\]

implies (12). Choosing `R=E^{-1/2}` in (13) gives the explicit rate
`O(E^{1/4}+[log(1/E)]^{-a/2})` for the trace, up to fixed constants.

A uniform `L^2` bound alone does not yield this argument. For a
simple analytic calibration on `(t,x) in (0,1)^2`, let

\[
 \rho_n(x)=n\mathbf1_{(0,n^{-2})}(x)
    +\frac{1-n^{-1}}{1-n^{-2}}\mathbf1_{(n^{-2},1)}(x),
 \qquad g_n(x)=n\mathbf1_{(0,n^{-2})}(x).
\]

Then `rho_n` are probability densities with uniformly bounded squared
norm, `0<=g_n<=rho_n`, and `||g_n||_1=n^{-1}->0`, but
`int g_n rho_n=1`. This calibration only establishes the analytic
need for a uniform-integrability improvement at the endpoint. It is
not a family of genuine kinetic laws or a counterexample to the
original problem.

## 5. Outstanding original-class obligation

The input that is still missing is an actual spatial density estimate
such as (7) or (12), for the two native transverse populations with
their true histories and individual physical clocks. A first broad
mark supplies a smooth **birth forecast** and the actual two-scale
potential estimates of BCP30. It does not, on its own, supply (7):
its future row may depend measurably on the entire receiving phase,
and replacing that continuation by an independent translation
changes the law.

In particular, positive ordinary-time Riesz energy of order below one,
or the coarea density of `int delta_{X_t} dt` after physical time is
discarded, is insufficient for (9). The coincidence current keeps
the **same physical time** in its two factors. The next concrete
step is to obtain uniform integrability for this same-time product,
or another modulus controlling (9), from the original equation and
native bracket work. No such bound is assumed to have been proved here.
