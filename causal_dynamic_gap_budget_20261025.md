# A whole-solution dynamic gap budget along actual cutoff paths

**Status.** Author-checked auxiliary theorem. Unlike a contact-only ABP
premise, this uses the original differential inequality at every visited
phase point, including noncontact affine branches. It does not prove
projected occupation nonconcentration or the target estimate. The nonsmooth
causal envelope is handled directly along finite-jump paths; no missing
normal-cone source is filled in by interpolation.

## CDG1 — Setup and finite-jump process

Write `sigma=2s`, and let `u>=0` be a bounded smooth obstacle, compactly
supported in velocity in `B_r`, where

\[
 0<r\le\kappa R,\qquad
 \kappa=\tfrac18\sqrt{\lambda/\Lambda}.
\]

Let `Gamma` be its least causal velocity-concave majorant on `B_R`, with
zero velocity boundary values, extended by zero outside `B_R`. Thus
`D=Gamma-u>=0` everywhere. Both functions are taken on a spatial region
large enough to contain all paths until the stated stop.

Suppose the original, full, increment-even kernel `k(t,x,v,w)` satisfies
the target ellipticity bounds, and suppose the pointwise inequality

\[
 Tu-L_k u\le h(t,x,v)
 \tag{CDG1.1}
\]

holds throughout the stopped region. The interpretation of an essential
source, and a constant-source alternative, are stated in CDG4.

Fix `0<epsilon<(1-kappa)R`. From a starting point
`z_0=(t_0,x_0,v_0)` with `|v_0|<kappa R`, run the backward kinetic
process with physical time `t_q=t_0-q`, position derivative `X'_q=-V_q`,
and jump intensity

\[
 k(t_q,X_q,V_{q-},w)\mathbf1_{|w|>\epsilon}
       |w|^{-d-\sigma}\,dw\,dq.
 \tag{CDG1.2}
\]

The rate is bounded by `C Lambda epsilon^{-sigma}`, so this is a
finite-activity process, constructed for example by independent Poisson
proposals and measurable thinning. Stop at a bounded stopping time `tau`
before physical time zero and spatial exit, and no later than the first
velocity exit from `B_(kappa R)`. The exit jump, if any, is included in
the terminal value. Before that jump the velocity is central, so all
generator estimates below apply. Arbitrary Borel extensions outside the
stopped region do not affect the stopped construction.

## CDG2 — Exact loss decomposition for a nonsmooth envelope

On every interval between velocity jumps, the path follows a backward
free characteristic. Causal monotonicity of `Gamma` therefore makes
`q -> Gamma(t_q,X_q,V_q)` nonincreasing on that interval. Define its
accumulated continuous loss `mathcal A_q>=0` by summing those decreases,
up to `q cap tau`.

Pathwise,

\[
 \Gamma(t_{q\wedge\tau},X_{q\wedge\tau},V_{q\wedge\tau})
 =\Gamma(z_0)-\mathcal A_q
       +\sum_{0<a\le q\wedge\tau}\Delta\Gamma_a.
 \tag{CDG2.1}
\]

There are finitely many jumps on bounded time intervals, and each free-flight
loss is nonnegative and bounded by the envelope's range. Thus all terms
are integrable for fixed `epsilon`. If `Gamma` is smooth, this loss is
exactly `integral_0^(q cap tau) T Gamma(t_a,X_a,V_a) da`. In general,
(CDG2.1) is its definition; no derivative trace of `Gamma` is chosen.

Define the truncated negative gap at a pre-jump point by

\[
 N_{\Gamma,\epsilon}(t,x,v)
 =\int_{|w|>\epsilon}(\delta_w^2\Gamma(t,x,v))_-
                         |w|^{-d-\sigma}\,dw.
\]

The same central-tail calculation as CNC2 gives

\[
 L_{k,>\epsilon}\Gamma(t,x,v)
 \le-\frac\lambda4N_{\Gamma,\epsilon}(t,x,v)
 \qquad (|v|\le\kappa R).
 \tag{CDG2.2}
\]

Indeed truncating removes only some nonpositive inner second differences;
the whole possible positive shell and the compensating negative far tail
remain, because `epsilon<(1-kappa)R`. The earlier ratio bound is
unchanged. Compensating the finite jump sum in (CDG2.1) yields

\[
 \mathbb E\Gamma(Z_\tau)
  =\Gamma(z_0)-\mathbb E\mathcal A_\tau
       +\mathbb E\int_0^\tau L_{k,>\epsilon}\Gamma(Z_a)\,da.
 \tag{CDG2.3}
\]

Here `Z_a` includes physical time, and the integral uses the pre-jump
state, immaterial at Lebesgue-almost every `a`.

## CDG3 — The whole-equation budget

The finite-jump Dynkin formula for the smooth original obstacle is

\[
 \mathbb E u(Z_\tau)
 =u(z_0)+\mathbb E\int_0^\tau
       [-Tu+L_{k,>\epsilon}u](Z_a)\,da.
\]

Combining it with (CDG1.1), (CDG2.2), and (CDG2.3) gives

\[
 \boxed{\begin{split}
  \mathbb E D(Z_\tau)
  +\mathbb E\mathcal A_\tau
  +\frac\lambda4\mathbb E\int_0^\tau
                  N_{\Gamma,\epsilon}(Z_a)\,da
  \le D(z_0)+\mathbb E\int_0^\tau h(Z_a)\,da
            +\mathbb E\int_0^\tau
                     L_{k,<\epsilon}u(Z_a)\,da.
 \end{split}}
 \tag{CDG3.1}
\]

Every term on the left is nonnegative. In particular, if the starting
point is a genuine contact, its initial defect is zero.

The cutoff error is explicit. If `M_2` bounds the local velocity Hessian
of `u` on all small-jump receiving points before the stop, evenness gives

\[
 |L_{k,<\epsilon}u|
 \le C_{d,\sigma}\Lambda M_2\epsilon^{2-\sigma}.
 \tag{CDG3.2}
\]

Thus for a fixed smooth obstacle the error tends to zero. This is not
a uniform Hessian estimate for a sequence of solutions and is not used
as one. If `h=g(t,x)`, the main right side is exactly the original
projected occupation of `g`, without any spatial thickening.

Since `tau` can be replaced by any earlier bounded stopping time,
(CDG3.1) also gives, for a pointwise upper source bound `H`,

\[
 \mathbb E D(Z_{a\wedge\tau})
 \le D(z_0)+Ha+C\Lambda M_2\epsilon^{2-\sigma}a.
 \tag{CDG3.3}
\]

Integrating this inequality in `a` supplies a bound on the time integral
of the defect along the stopped path. This is a true-path receiving
defect bound, rather than a statement about an unweighted contact-center
fan.

## CDG4 — Source representatives and scope

A finite-jump process can spend positive time on a deterministic free
characteristic before its first jump. Therefore an essential bound on a
merely measurable source is **not by itself** a pointwise bound along
these finite-jump paths. CDG3.1 uses the pointwise source in (CDG1.1), or
an already justified occupation representative. No essential-norm repair
is hidden in this theorem.

There is a useful constant-source version within the stipulated smooth,
compact-velocity setting. If the original equation implies
`Tu-M^+u<=H` almost everywhere, the left side is continuous, so the
inequality holds everywhere. The measurable even extremal realization

\[
 k^+(t,x,v,w)=
 \begin{cases}\Lambda,&\delta_w^2u(t,x,v)\ge0,\\
               \lambda,&\delta_w^2u(t,x,v)<0
 \end{cases}
\]

satisfies `L_(k^+)u=M^+u` pointwise. Applying CDG1--3 to this admissible
kernel gives (CDG3.3) with the essential constant `H`. These are paths
for the displayed selected extremal kernel, not a claim about the original
kernel's finite-cutoff occupation of null sets. The same argument works
for a continuous projected upper source `g(t,x)`. General measurable
projected sources still need the appropriate approximation or occupation
argument before this variant can be used.

## CDG5 — What the identity adds

On noncontact affine velocity faces, the causal envelope can have positive
transport caused by motion and expansion of the face. Curvature-only
normal-map budgets can omit that transport. CDG3.1 charges its actual
free-flight loss through `mathcal A`, because the original equation is
used at **all visited original phase points**. The bounded-source contact
counterexamples do not satisfy that whole-equation premise.

The remaining issue is quantitative spreading of paths for which the
defect stays small. Neither nonnegativity of the left side nor the
central negative gap alone turns the projected occupation on the right
into a bound by the Lebesgue measure of its support. Doing so would be
the still-missing nonconcentration step, not a consequence already proved
by this identity.
