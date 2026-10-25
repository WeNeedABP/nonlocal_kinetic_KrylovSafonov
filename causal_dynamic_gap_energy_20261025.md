# Maximal and receiving-jump control of the true-path envelope defect

**Status.** Author-checked extension of the whole-path theorem
`causal_dynamic_gap_budget_20261025.md`, frozen
`f1efd8ef3be57b90babd405c4ccd93058280146b`. All its finite-cutoff, stopped
domain, pointwise-source, and essential-source qualifications remain in
force. This is not a projected occupation estimate.

## DGE1 — A nonnegative semimartingale with paid total loss

Use the stopped process and `D=Gamma-u` of CDG, and suppose `0<=u<=M`.
Then `0<=D<=M`. Assume the upper source is nonnegative, and absorb the
explicit CDG cutoff error into

\[
 b_a=g(t_a,X_a)+e_\epsilon\ge0,
 \qquad e_\epsilon=C_{d,\sigma}\Lambda M_2\epsilon^{2-\sigma},
 \qquad B_q=\int_0^{q\wedge\tau}b_a\,da.
\]

There is an exact stopped decomposition

\[
 D_q=D_0+\mathcal M_q+B_q-\mathcal L_q,
 \tag{DGE1.1}
\]

where `mathcal M` is the compensated jump martingale and `mathcal L`
is continuous and nondecreasing. More explicitly, if `mathcal A` is
the free-flight envelope loss from CDG,

\[
 \mathcal L_q=\mathcal A_q+
 \int_0^{q\wedge\tau}
  [b_a-(Tu-L_{k,>\epsilon}u)(Z_a)
                         -L_{k,>\epsilon}\Gamma(Z_a)]\,da.
\]

The integrand is nonnegative by the whole-equation inequality and
`L_(k,>epsilon)Gamma<=0`. Thus, with

\[
 \mathfrak q=D_0+\mathbb E B_\tau,
\]

\[
 \mathbb E D_\tau+\mathbb E\mathcal L_\tau=\mathfrak q,
 \qquad
 \mathbb E\mathcal L_\tau\le\mathfrak q.
 \tag{DGE1.2}
\]

For a fixed cutoff all martingales and variations here are integrable;
the jump martingale is square-integrable because its jumps are bounded
and the proposal rate is finite.

## DGE2 — A maximal defect estimate and a square-jump budget

For every `a>0`,

\[
 \mathbb P\left(\sup_{0\le q\le\tau}D_q\ge a\right)
 \le\mathfrak q/a.
 \tag{DGE2.1}
\]

Stop (DGE1.1) at the first such crossing or at `tau`. On the crossing
event the terminal defect is at least `a`; it is nonnegative otherwise.
Optional expectation and monotonicity of `B` prove the inequality. This
controls isolated large receiving gaps, not merely a time average.

The jump square formula also gives

\[
 \mathbb E\int_0^\tau\int_{|w|>\epsilon}
  [D(t_q,X_q,V_q+w)-D(t_q,X_q,V_q)]^2
    k(Z_q,w)|w|^{-d-\sigma}\,dw\,dq
 \le2M\mathfrak q.
 \tag{DGE2.2}
\]

Indeed, applying the finite-jump square identity to (DGE1.1) and taking
expectations yields

\[
 \mathbb E\sum_{q\le\tau}(\Delta D_q)^2
 =\mathbb E D_\tau^2-D_0^2
       -2\mathbb E\int D_{q-}\,dB_q
       +2\mathbb E\int D_{q-}\,d\mathcal L_q.
\]

Use `0<=D<=M`, drop the nonpositive terms, and apply (DGE1.2):

\[
 \mathbb E\sum(\Delta D)^2
 \le M\mathbb E D_\tau+2M\mathbb E\mathcal L_\tau
 \le2M\mathfrak q.
\]

Compensation gives (DGE2.2). In particular the same unweighted jump
energy with density `|w|^{-d-sigma}` is bounded by `2M mathfrak q/lambda`.

## DGE3 — A stopped bad-receiver hazard

Assume `D_0<a`, and put
`tau_a=tau cap inf{q:D_q>=a}`. Count jumps, up to and including `tau_a`,
whose pre-jump defect is below `a` and whose post-jump defect is at least
`2a`. There is at most one. On the counted event the defect at `tau_a`
is at least `2a`. Optional expectation therefore bounds the expected
count by `mathfrak q/(2a)`. Its compensator gives

\[
 \mathbb E\int_0^{\tau_a}\int_{|w|>\epsilon}
  \mathbf1_{\{D(t_q,X_q,V_q+w)\ge2a\}}
      k(Z_q,w)|w|^{-d-\sigma}\,dw\,dq
 \le\frac{\mathfrak q}{2a}.
 \tag{DGE3.1}
\]

The integral is taken at pre-jump states before the stop; endpoint values
do not affect it. A continuous crossing of the threshold contributes no
jump to this count and does not invalidate the upper bound.

For a fixed receiving radius `rho>epsilon`, lower ellipticity and
`|w|^{-d-sigma}>=rho^{-d-sigma}` on `B_rho` imply

\[
 \mathbb E\int_0^{\tau_a}
 \frac{|\{w\in B_\rho:
             D(t_q,X_q,V_q+w)\ge2a\}|}{|B_\rho|}\,dq
 \le C_d\frac{\rho^\sigma\mathfrak q}{\lambda a}
       +C_d(\epsilon/\rho)^d\mathbb E\tau_a.
 \tag{DGE3.2}
\]

The final term is exactly the omitted small receiving ball. In particular,
if `D_0=0`, `g<=H`, and the horizon is `T`, then
`mathfrak q<=(H+e_epsilon)T`. On an intrinsic window `T` comparable to
`rho^sigma`, (DGE3.2) gives a normalized bad-fiber fraction bounded by
`C(H+e_epsilon)rho^sigma/(lambda a)`, plus the cutoff fraction, when
the left side is divided by the full window length `T` (not by the
possibly much smaller expected stopped duration). This is
a local velocity-fiber statement averaged along the **actual pre-jump
paths**, not an assertion of Lebesgue spacetime abundance.

## DGE4 — Remaining use of the whole solution

The bounds retain the original equation on noncontact affine branches:
their transport can enter the increasing loss `mathcal L` and cannot be
discarded because a curvature determinant vanishes there. They also rule
out treating an instantaneous large post-jump receiving defect as invisible
merely because it occupies zero time.

What remains open is a quantitative geometric implication from these
small-defect path and receiving-fiber bounds to overlap or nonconcentration
in `(t,x)`. The quantity `mathfrak q` still contains the actual projected
occupation of `g`. Replacing it by a small-set Lebesgue bound would require
the missing argument; it is not a conclusion of DGE1--3.
