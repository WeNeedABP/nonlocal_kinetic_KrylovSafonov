# Conditional variance, actual center tracking, and a local expansion charge

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: author-checked auxiliary identities and estimates. These calculations
develop the explicit tracking defect in `annular_emission_budget_20261025.md`.
They do not bound that defect uniformly for the raw conditional mean and do
not prove projected uniform integrability or the target Holder estimate.

## MCT1 — Exact center derivatives from the first two moment equations

Work in `d=1`. Let positive measures `mu_t(dx,dv)` have mass one and finite
second velocity moment, and let

\[
 m_t(dx)=\int\mu_t(dx,dv),\quad
 j_t(dx)=\int v\mu_t(dx,dv),\quad
 q_t(dx)=\int v^2\mu_t(dx,dv).
\]

For this section assume the exact distributional equations

\[
 \partial_t m+\partial_x j=0,
 \qquad \partial_t j+\partial_xq=0.
 \tag{MCT1.1}
\]

These equations hold for actual kinetic processes whose velocity is a
square-integrable zero-drift martingale. Removing jumps larger than a fixed
size gives a useful finite-second-moment diagnostic family. The original
full stable law has infinite second moment in general; this extra assumption
must not be silently asserted for that law. Killed or velocity-localized
moments have source terms, which are retained explicitly below.

Choose a positive smooth probability kernel `phi_delta` with

\[
 |\phi_\delta'|\le C_\phi\delta^{-1}\phi_\delta.
\]

For example one can use the normalized rescaling of
`(1+x^2)^(-p)`, `p>1/2`. Convolve the three moments in **space only** and set

\[
 m_\delta=m*\phi_\delta,\quad j_\delta=j*\phi_\delta,
 \quad q_\delta=q*\phi_\delta,
\]
\[
 u_\delta={j_\delta\over m_\delta},\qquad
 S_\delta={q_\delta\over m_\delta}-u_\delta^2,
 \qquad p_\delta=m_\delta S_\delta.
\]

The denominator is strictly positive. Under moment-continuity hypotheses
which make `m_delta,j_delta` continuously differentiable in time, the formulas
below are ordinary identities; otherwise they first hold as moment identities
and require a chain-rule justification before evaluation on paths. Actual
bounded-jump martingales with bounded initial moments and uniform fourth-moment
bounds give one adequate setting, by moment uniform integrability and the
smoothed equations. No path chain rule for a merely measurable raw mean is
being asserted.

At each `(t,x)` the probability measure
`phi_delta(x-y) mu_t(dy,dv)/m_delta(t,x)` has mean `u_delta` and variance
`S_delta`. Direct differentiation gives

\[
 \partial_xu_\delta
 ={1\over m_\delta}\int(v-u_\delta)\phi_\delta'(x-y)\mu_t(dy,dv),
\]
\[
 \partial_xp_\delta
 =\int(v-u_\delta)^2\phi_\delta'(x-y)\mu_t(dy,dv).
 \tag{MCT1.2}
\]

Thus

\[
 |\partial_xu_\delta|
 \le {C_\phi\over\delta}\sqrt{S_\delta},\qquad
 {|\partial_xp_\delta|\over m_\delta}
 \le {C_\phi\over\delta}S_\delta,
 \qquad |\partial_x\log m_\delta|\le C_\phi/\delta.
 \tag{MCT1.3}
\]

The moment equations give the exact acceleration identity

\[
 (\partial_t+u_\delta\partial_x)u_\delta
 =-{\partial_xp_\delta\over m_\delta}.
 \tag{MCT1.4}
\]

Consequently, along an actual absolutely continuous kinetic path `dX=Vdt`,

\[
 \left|{d\over dt}u_\delta(t,X_t)\right|
 \le {C_\phi\over\delta}
 \bigl(S_\delta(t,X_t)
       +|V_t-u_\delta(t,X_t)|\sqrt{S_\delta(t,X_t)}\bigr).
 \tag{MCT1.5}
\]

For sourced moment equations `m_t+j_x=g_0`, `j_t+q_x=g_1`, the right side of
MCT1.4 has the **additional exact term**

\[
 {g_{1,\delta}-u_\delta g_{0,\delta}\over m_\delta}.
 \tag{MCT1.6}
\]

It must be added in absolute value to MCT1.5 and in every later tracking
estimate. Source measures cannot be dropped merely because their total mass
is finite.

## MCT2 — An all-shell bound for the actual tracking defect

Use the same single center `u=u_delta` at every scale in AEB, and assume the
chain rule of MCT1 applies. Fix an anchor `s` in shell `r=r_j`. Let `gamma_s`
be the first failure of its post-jump good event, capped at `s+h_j`. Let
`a_s` be the first time before `gamma_s` at which

\[
 |u_\delta(t,X_t)-u_\delta(s,X_s)|=\eta r_j.
\]

Before `a_s wedge gamma_s`, the original core condition, the anchor mark and
the good velocity increment imply

\[
 (1-3\eta)r_j\le |V_t-u_\delta(t,X_t)|\le(2+3\eta)r_j.
 \tag{MCT2.1}
\]

The center is continuous on the path, so if it tracks by the stated threshold,
MCT1.5 yields

\[
 \eta r_j\le {C_\phi\over\delta}
 \int_s^{a_s}
 (S_\delta+3r_j\sqrt{S_\delta})(t,X_t)\,dt.
 \tag{MCT2.2}
\]

Every anchor contributes at most `h_j` to `D_j`. Therefore its contribution is
bounded by `C h_j/(eta r_j delta)` times the displayed nonnegative integral
over the **pretracking good segment**. Those segments satisfy exactly the
annulus disjointness and last-anchor uniqueness of AEB3: at a fixed observation
point there is at most one surviving pretracking segment across all shells.

Writing `e_delta=|V-u_delta(t,X)|`, summation gives

\[
 \boxed{\quad
 \sum_{j=0}^{N-1}D_j\le
 {C\epsilon\over\eta\delta}\,
 \mathbb E\int_0^T
 \mathbf1_{\{c r_{N-1}\le e_\delta\le C r_0\}}
 \bigl(e_\delta^{\sigma-1}S_\delta(t,X_t)
       +e_\delta^\sigma\sqrt{S_\delta(t,X_t)}\bigr)dt.
 \quad}
 \tag{MCT2.3}
\]

Here `c,C` depend only on the fixed annulus geometry, `sigma` and the smoothing
kernel's logarithmic derivative bound. The factor `epsilon` comes from
`h_j=epsilon r_j^sigma`; the factor `eta^{-1}` comes from the tracking
threshold. There is **no factor N** hidden in this estimate.

At a failure time of the good event or a tracking time, endpoint conventions
do not change the time integrals. Equivalently one may first stop strictly
before those times and pass monotonically to them. The argument bounds the
original `D_j`, including its later good time after first tracking, by the
length `h_j`; it does not assume that tracking is irreversible.

If `sigma>=1`, MCT2.3 implies the simpler bound

\[
 \sum_jD_j\le {C\epsilon\over\eta\delta}
 \left[r_0^{\sigma-1}\mathbb E\int_0^T S_\delta(t,X_t)dt
       +r_0^\sigma\mathbb E\int_0^T\sqrt{S_\delta(t,X_t)}dt\right].
 \tag{MCT2.4}
\]

For `sigma<1`, the negative power in the first term must be retained. Replacing
it by a constant independent of the smallest shell would be false.

## MCT3 — Reverse posterior averaging costs no new concentration hypothesis

For the polynomial kernel above, the following elementary bound is uniform in
the underlying spatial probability measure `m` and in `delta`:

\[
 \int {\phi_\delta(x-y)\over(m*\phi_\delta)(x)}\,m(dx)
 \le C_p\qquad\hbox{for every }y.
 \tag{MCT3.1}
\]

Partition the line into intervals of length `delta`. For `x` in interval `I`,
the denominator is at least `c_p delta^{-1}m(I)`. The contribution of `I` is
then at most a constant times
`(1+dist(y,I)/delta)^(-2p)`. Intervals of zero mass contribute zero. Summing
this decaying series proves MCT3.1 because `2p>1`.

Since `S_delta<=q_delta/m_delta`, Tonelli gives

\[
 \mathbb E S_\delta(t,X_t)
 \le C_p\int v^2\mu_t(dx,dv),
 \qquad
 \mathbb E\sqrt{S_\delta(t,X_t)}
 \le C_p\left(\int v^2d\mu_t\right)^{1/2}.
 \tag{MCT3.2}
\]

This evaluates the smoothed conditional variance on the **original path**.
It does not replace that path by an independent spatially shifted process.
Combining MCT2.4 and MCT3.2 gives an `N`-independent tracking bound at any fixed
`delta`, in the finite-second-moment unsourced setting.

The remaining dependence `delta^{-1}` is material. AEB3 then bounds occupation
within radius `r_0 4^{-N}` of the **fixed smoothed center** by a constant of
order `(1+delta^{-1})/N`. It gives no uniform bound for the unsmoothed
conditional mean: the error `u_delta-u` need not be below `4^{-N}` while
`N delta` tends to infinity. Neither pointwise differentiation of measures nor
an arbitrary diagonal choice repairs these incompatible quantitative demands.

## MCT4 — A correct-sign tracking event forces local density expansion

This is a more geometric consequence, still at a fixed smoothing scale.
Write `m=m_delta`, `u=u_delta`, `S=S_delta`, `p=mS`, and fix an anchor with
post-jump velocity `b=V_s`. On a post-jump good segment put

\[
 E(t)=b-u(t,X_t),\qquad
 \zeta(t)=V_t-b.
\]

Assume `E` has one fixed sign and `a r<=|E|<=A r` on this segment, where
`a,A>0` are fixed. The good event gives `|zeta|<=eta r`. The exact identities
are

\[
 {d\over dt}\log|E|
 ={p_x\over mE}-u_x-{\zeta u_x\over E},
\]
\[
 {d\over dt}\log m(t,X_t)
 =-u_x+(E+\zeta)(\log m)_x.
 \tag{MCT4.1}
\]

Subtracting and using MCT1.3 yields

\[
 \left|{d\over dt}\bigl(\log|E|-\log m(t,X_t)\bigr)\right|
 \le {C\over\delta}
 \left({S\over r}+\eta\sqrt S+r\right),
 \tag{MCT4.2}
\]

where `C` also depends on `a,A`. If over a time at most `h=epsilon r^sigma`
one has `S<=A_0 r^2`, and if `delta>=L r^(1+sigma)`, then

\[
 \left|\Delta\log|E|-\Delta\log m\right|
 \le {C\epsilon\over L}(A_0+\eta\sqrt{A_0}+1).
 \tag{MCT4.3}
\]

In particular, if the center tracks the new velocity in the **correct sign**
so that `|E(t_1)|<=theta |E(s)|`, `0<theta<1`, while staying away from zero as
above, then

\[
 \log m(t_1,X_{t_1})-\log m(s,X_s)
 \le \log\theta+{C\epsilon\over L}
       (A_0+\eta\sqrt{A_0}+1).
 \tag{MCT4.4}
\]

For an error smaller than `-log(theta)/2`, the density along this actual
post-jump path drops by at least the factor `sqrt(theta)`. This rigorously
expresses the expansion sign of a fresh rarefaction-type tracking event. It
does not require differentiating the coefficients of the original jump
generator or replacing the post-jump path by a free characteristic.

The unsourced moment equations and the integrated conditional-variance cost
are essential. With sources, MCT1.6 contributes an additional term divided by
`E` in the first identity of MCT4.1. An arbitrary center change in `D_j` need
not have the correct sign, and opposite-sign tracking cannot be counted as
the density drop in MCT4.4.

## MCT5 — Exact open interface

AEB supplies a genuine all-shell emission count; MCT2 turns its tracking
defect into an actual variance integral at a fixed spatial smoothing scale;
MCT4 identifies a favorable density-expansion charge for correct-sign
tracking at compatible kinetic scales.

To close the projected occupation problem one would still need to organize
these estimates across changing smoothing scales, control the source terms
for the chosen actual cutoff laws, and charge possible later compression
without losing a factor proportional to the number of scales. The current
fixed-scale bound carries `delta^{-1}` and therefore does **not** close that
interface. The finite-moment counterexamples in `moment_bridge.md` remain
relevant: MCT1 alone cannot settle the full kinetic problem. The all-shell
actual jump count is the additional input, not an asserted cure for every
remaining transport defect.

Independent review of this file is pending. The separate AEB1--4 audit does
not cover the calculations here.
