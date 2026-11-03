# A continuous truncated lower kernel pays a local velocity posterior trace

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary estimate; independent audit requested.
Abbreviation: LRV. This gives an alpha-free trace for a velocity-only
observation and an adjacent-velocity color-conflict bound. Transport to a
mesoscopic spatial observation is not supplied.

## LRV1. Same-population hypotheses

Let mu be any finite positive measure on a hidden history, an immutable bit
I, and a current phase `(X,V)`. A probability law is the main case. Let
`0<=c(x,v)<=1` be one common deterministic receiving profile. It need not
be smooth. Each actual hidden source has a row satisfying

\[
 n(dw)\ge\lambda R^{\sigma-2}|w|^{-d-\sigma}
                         1_{\{|w|\le R\}}dw,
 \qquad0<\sigma<2,quad0<R\le1.                    \tag{LRV1}
\]

The upper row, its evenness and its state/history dependence do not enter
the following estimate. Define the ACTUAL receiving energy and error

\[
 \mathcal E=\int\!\int
       |c(X,V+w)-c(X,V)|^2 n(dw)d\mu,
 \qquad e=\int |c(X,V)-I|^2d\mu.                   \tag{LRV2}
\]

These quantities refer to exactly this positive population. If mu is
weighted or killed, its same source weight must also appear in LRV2.
No energy of an unweighted or different future law is substituted.

## LRV2. Compact velocity noise has a direct receiving payment

Let W_R be an independent velocity noise with a probability density eta_R
supported in `|w|<=R` and bounded by `C_eta R^(-d)`. Then the continuous
lower kernel gives the pointwise domination

\[
                       \eta_R(w)dw\le C R^2 n(dw).   \tag{LRV3}
\]

Indeed the minimum of the displayed lower density over this ball is
`lambda R^(-d-2)`. Use `c(X,V+W_R)` as a competitor for predicting I from
the observation `(X,V+W_R)`. Squared-error optimality of its true Bayes
posterior, followed by the two-term square inequality, yields

\[
 \boxed{\quad
 \int\operatorname{Var}(I\mid X,V+W_R)\,d\mu_{\rm obs}
                   \le2e+C R^2\mathcal E.
 \quad}                                                        \tag{LRV4}
\]

For a finite measure, the conditional variance is defined using its
normalization; the formula then scales by its total mass. If that mass
is zero the statement is empty. There is no need for a spatial density:
one can disintegrate mu with respect to its exact X marginal and convolve
only the conditional velocity measures.

The bound has no small profile exponent in a denominator, no classifier
threshold, no inverse observed density, and no transferred occupation.
It is also valid with c equal to a full-phase Bayes posterior, provided
its actual receiving energy in LRV2 has separately been established.
Posterior purity by itself is not that energy statement.

## LRV3. An exact Gaussian version with its true tail

Let W_r have centered Gaussian covariance `2a r^2 I`, with fixed `a>0`
and `0<r<=R`. On `|w|<=R`, comparison with LRV1 gives

\[
 g_{ar^2I}(w)\le C R^{2-\sigma}r^\sigma\,
              \lambda R^{\sigma-2}|w|^{-d-\sigma}.
                                                               \tag{LRV5}
\]

The constant absorbs the finite supremum of
`|w/r|^(d+sigma) exp(-|w/r|^2/(4a))`. Outside that ball, the bounded
color error costs the actual Gaussian tail. Thus, for `M=mu(all)`,

\[
 \boxed{\quad
 \int\operatorname{Var}(I\mid X,V+W_r)d\mu_{\rm obs}
   \le2e+C R^{2-\sigma}r^\sigma\mathcal E
                   +C M\exp(-cR^2/r^2).
 \quad}                                                        \tag{LRV6}
\]

The polynomial prefactor in the standard Gaussian tail can be absorbed
by decreasing c and increasing C when `R/r>=1`. In particular, at
`r=R/K` the energy coefficient is `C R^2 K^(-sigma)` and the remaining
tail is `C M exp(-cK^2)`.

All these estimates may be integrated over actual physical time, simply
by integrating e, E and M. If the new-law original-profile energy and
fidelity are known, this produces a valid local new-law trace directly.
It does not import an original-law budget into the new law.

## LRV4. Nearby opposite velocity populations have a paid conflict

For a probability law mu, disintegrate at `X=x`, and draw two conditionally
independent hidden sources `(I,V)` and `(J,W)` from that SAME conditional
law. Let their actual row energies be `Gamma_n c(X,V)` and the counterpart
at W, retaining each source's own history and row.

When `|V-W|<=R/2`, the ball of radius `R/4` centered at `(V+W)/2` lies
within distance R of both velocity sources. For every receiver y in this
ball,

\[
 |I-J|^2\le4\{ |I-c(x,V)|^2+|c(x,V)-c(x,y)|^2
                 +|c(x,y)-c(x,W)|^2+|c(x,W)-J|^2\}.
\]

Average over that common receiving ball. Its volume is a structural
multiple of `R^d`, and each actual row lower bound on it is a structural
multiple of `R^(-d-2)`. Consequently

\[
\begin{split}
 &P(I\ne J,\ |V-W|\le R/2\mid\text{same }X),
 \quad\hbox{averaged against the X marginal},\\
 &\hspace{30mm}\le C(e+R^2\mathcal E).             \tag{LRV7}
\end{split}
\]

This is a statement about two conditionally independent samples at one
exact spatial fiber. It is not an independent-path collision probability.
No equality of their conditional rows is required; the common receiving
function c and the pointwise continuous lower bound are sufficient.

## LRV5. The remaining spatial and mesoscopic mismatch

LRV4--7 exclude the invariant lattice-coset mechanism in LPT: a continuous
lower kernel can see receiving velocities between the cosets, and the
oscillatory lattice profile would have positive receiving energy there.
They also exhibit an actual alpha-free observable, as opposed to dividing
an original sharp-profile error by an alpha-sized threshold.

However, the exact observation here retains X and perturbs ONLY velocity
at a scale at most R. BMK's useful copy age `epsilon>>R^2` has velocity
width `sqrt(epsilon)>>R` and an accompanying spatial width
`epsilon^(3/2)`. LRV cannot be iterated by replacing its incoming population
with successive Gaussian convolutions: LRV2 pays the energy under the
original incoming population, not under those new populations. Nor can
nearby-velocity conflicts be summed through empty conditional velocity
cells without paying their intervening actual transport and source flux.

Thus the concrete remaining task is to propagate this local velocity
trace through the actual kinetic dynamics over a mesoscopic block, with
the same source clocks, common receiving profile and true exits. The
factor `R^-2` in the normalized local jump rate is visible in LRV3 and
may be useful in that calculation. No spatial posterior trace or target
Holder estimate is asserted here.

Sources: the normalized truncated kernel in BMK/CGL/DCG, recovered in
`defect_audit_bounded_jump_mesoscopic_krylov.md`; LPT
`defect_lattice_posterior_trace_obstruction.md`, frozen
`c6c3eb1e23428a3e9906957b20d746cca8a40ff1`, for the contrasting moment-only
scope. The same-population receiving domination, posterior estimates and
conditional-fiber conflict inequality are derived above.
