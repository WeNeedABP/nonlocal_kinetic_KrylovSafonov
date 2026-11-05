# Exact reset excursions and the moving-target entrance issue

Written by `/root/uniform_switching`, 2026-10-25.
**Auxiliary calculation, author checked. No full kinetic contraction is claimed.**
This note addresses the renewal question posed by root and
`/root/backward_coupling`, after the first-phase-capture result in
`backward_coupling_20261025.md`. The reset/doubling marginal construction
is SCP2 in `scalar_coupling_probe.md` and KP6 in `coupling_probe.md`.

## FE1 — An exact pure reset/doubling excursion

Fix `0<sigma<2`, `lambda>0`, and a constant phase factor `a>0`.
Write `c_sigma=2^sigma/sigma`. Consider the scalar chain D which, from
each nonzero state d, jumps to zero and to 2d at equal rates

    c_sigma lambda a^sigma |d|^(-sigma),

and is absorbed at zero. There is no unmatched residual in this
subsection. This is exactly the difference chain of the baseline
coupling with an affine phase whose noise factor is constant.

Start at `0<|d|<R`, and stop at `tau_R`, the first absorption or first
exit from `(-R,R)`. Put `N=ceil(log_2(R/|d|))`. The successive possible
nonterminal states are `d,2d,...,2^(N-1)d`. At each event the chance of
continuing by doubling is one half, independently of its exponential
holding time. Therefore

\[
 \mathbb P\{|D_{\tau_R}|\ge R\}=2^{-N},
 \qquad { |d|\over2R}<2^{-N}\le {|d|\over R}.
 \tag{FE1.1}
\]

For every `p>=0`, including `p=0`, summing the expected holding time
at each state gives the EXACT formula

\[
 \mathbb E\int_0^{\tau_R}|D_t|^pdt
 ={ |d|^{p+\sigma}\over 2c_\sigma\lambda a^\sigma}
       \sum_{n=0}^{N-1}2^{n(p+\sigma-1)}.
 \tag{FE1.2}
\]

The convention in the p=0 integral is that the integrand is one before
the stop. The mean holding time at state `2^n d` is
`|2^n d|^sigma/(2c_sigma lambda a^sigma)`, and the probability of reaching
that state is `2^(-n)`, proving the formula without a limiting argument.

Consequently, with constants depending only on sigma and p,

\[
 \mathbb E\int_0^{\tau_R}|D_t|^pdt
 \le {C\over\lambda a^\sigma}
 \begin{cases}
 |d|^{p+\sigma},&p+\sigma<1,\\
 |d|[1+\log(R/|d|)],&p+\sigma=1,\\
 |d|R^{p+\sigma-1},&p+\sigma>1.
 \end{cases}
 \tag{FE1.3}
\]

In particular the accumulated absolute phase error obeys

    E int_0^tau_R |D_t|dt <= C_sigma |d| R^sigma/(lambda a^sigma).

This is linear in its small entrance amplitude. The apparently natural
untruncated estimate `C|d|^(1+sigma)` is false uniformly in R: rare
successive doublings dominate this first-area moment.

If the deterministic phase factor is time dependent and bounded between
positive `a_min,a_max`, the same formulas hold EXACTLY with physical
time replaced by the clock `q(t)=int_0^t a(r)^sigma dr`. Physical-time
integrals are bounded above and below by the corresponding clock
integrals divided by `a_min^sigma` and `a_max^sigma`. This statement
concerns the same pure chain, not a chain whose residual coefficients
have been frozen.

## FE2 — Why adding the entrance costs independently is insufficient

Suppose one tries to launch an independent copy of the FE1 excursion
at every unmatched residual jump of phase amplitude w near zero.
The residual envelope is a constant times `|w|^(-1-sigma)dw`.
The first-area cost in FE1.3 is of order `|w| R^sigma`, so its integral
over `0<|w|<R` is finite exactly when `sigma<1`. At sigma=1 it has a
logarithmic divergence; above one it has a power divergence.

Even below one, its finite bound is of order
`(Lambda/lambda) R` per unit clock time, with no small factor supplied
by sending the microscopic cutoff to zero. The expected *duration*
cost is worse: FE1.2 at p=0 gives a logarithmic divergence of the
integrated entrance costs for sigma<1, a squared-logarithmic divergence
at sigma=1, and a power divergence above one.

These statements are literal integrals of the displayed pure-excursion
costs. They do NOT identify the actual coupled process with a sum of
independent excursions: new residual jumps can occur during an existing
excursion, and the reset rate depends on the total current difference.
Thus the divergence obstructs this independent-cost bound, not the
existence of a better interacting renewal estimate or the target.

## FE3 — The nonlinear feedback target has a real entrance problem

In dimension one set

    p=1/(1+sigma),     r=|X|^p,
    q=V+b sign(X) r,   b>0,

where `(X,V)` denotes the difference of the two kinetic states.
On a deterministic interval with no difference jump, `Xdot=V`, and
for `X!=0`,

\[
 \dot q=bp\,r^{-\sigma}
                  [q-b\operatorname{sign}(X)r].
 \tag{FE3.1}
\]

At `q=0` this equals
`-b^2 p sign(X) r^(1-sigma)`, which is nonzero. Thus the feedback
manifold is not invariant under transport, even before unmatched
residual jumps are included.

If one attempts to use an ordinary next-event interlacing with reset
size q and rates `c_sigma lambda |q|^(-sigma)`, then immediately after
starting on this manifold the no-event flow has `|q(t)|~c t`, with
`c=b^2 p r^(1-sigma)>0`. For sigma>=1 the integrated proposed event
hazard on EVERY interval `(0,epsilon)` is infinite. Hence this literal
construction has no positive first waiting time and does not define
the process by the usual finite-event interlacing. A genuine entrance
or excursion construction is required; SCP4's argument for a phase
with zero deterministic drift does not apply.

For sigma<1 the integral is finite near zero, so this specific initial
hazard obstruction is absent. That fact alone supplies neither a
global construction through later accumulations nor a contraction.

At a nonzero q, the scalar small-power estimate still gives a useful
FORMAL local inequality. Choose gamma as in SCP3 for the actual pair
of kernels. Since the unmatched kernel is even,

\[
 \mathcal G|q|^\gamma
 \le bp\gamma r^{-\sigma}(q-b\operatorname{sign}(X)r)
            \operatorname{sign}(q)|q|^{\gamma-1}
       -\kappa |q|^{\gamma-\sigma}.
 \tag{FE3.2}
\]

It is a generator inequality away from q=0, not a constructed-process
estimate at q=0. On the negative-q side for X>0, the adverse drift and
negative reset term have ratio at most
`C gamma b(b+eta) eta^(sigma-1)/kappa` when `0<|q|<=eta r` and
sigma>1. Thus the negative reset term dominates sufficiently near the
manifold in that range. For sigma<1 the adverse drift is more singular
as q tends to zero, so this same local comparison cannot hold down to
the manifold. Neither fact resolves the entrance law or controls the
residual injection there.

## Remaining obligation

The complete first-phase capture is available, but using a nonlinear
infall manifold requires both an actual nonsticky coupling at its
singular reset rate and a finite-duration bound on the accumulated
transport error. FE1 quantifies the pure excursion exactly. FE2 and
FE3 identify the two terms that cannot be silently discarded. No
endpoint contraction or exact-target conclusion is claimed.
