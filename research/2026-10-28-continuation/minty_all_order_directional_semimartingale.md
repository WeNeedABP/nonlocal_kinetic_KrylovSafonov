# All-order convex directional semimartingale decomposition

Date: 2026-10-28. Authors: `/root` (derivation),
`/root/final_minty_audit` (source and interface check).
Status: exact auxiliary lemma; independent root reconstruction requested.
This strengthens BVD's scalar directional decomposition without requiring
finite total variation of velocity. It does not separate gradient components.

## ADS1. Statement in every spatial dimension

Let V be a cadlag locally square-integrable R^d-valued martingale and
`X_t=X_0+integral_0^t V_s ds`. Let U be a deterministic convex C1 function
of `(t,x)` on a neighborhood of the retained phase path. Define

    A_t=grad_x U(t,X_t),
    S_t=U_t(t,X_t)+V_t dot A_t.

Localize on a compact spacetime region and a bounded velocity region,
with a fixed compact buffer for the spatial arguments of U. Assume on
this stopped interval a deterministic bound for the expected trace
quadratic variation of V. Then

    S_t=S_0+integral_0^t A_s dot dV_s+K_t,             (ADS1.1)

where K is continuous, nondecreasing, and finite on the stopped interval.
There is a unique such K once the indicated stochastic integral is fixed.
In particular

    E K_t=E S_t-E S_0                                 (ADS1.2)

whenever the stopped terms have the stated integrability. The statement
holds for every stable order sigma in (0,2) in the actual bounded-jump
model, after the indicated localization. It does not assert that S has
finite total variation when V does not.

## ADS2. Smooth identity and convergence

On a buffered compact set let U_epsilon be a smooth convex convolution
of U. Its first derivatives converge uniformly to those of U. Since X
is absolutely continuous, the process
`A_epsilon(t)=grad_x U_epsilon(t,X_t)` is continuous and has finite
variation on each retained compact interval. Its quadratic covariation
with the martingale V is zero. The semimartingale product rule therefore
gives the EXACT identity

    S_epsilon(t)=S_epsilon(0)
       +integral_0^t A_epsilon(s) dot dV_s+K_epsilon(t),

    K_epsilon(t)=integral_0^t
       (1,V_s)^T D²U_epsilon(s,X_s) (1,V_s) ds >=0.    (ADS2.1)

Every K_epsilon is continuous and nondecreasing. With a stopping time
tau, all expressions are evaluated at stopped spacetime `(s∧tau,X_(s∧tau))`
and the last integral is stopped at tau; no artificial time derivative
after tau is inserted.

Uniform first-derivative convergence and bounded retained velocities
imply uniform convergence of S_epsilon to S on paths. More generally
boundedness in probability of the stopped velocity supremum suffices
for convergence uniformly in probability. A is continuous and adapted,
hence predictable. Ito isometry and the maximal L2 inequality give

    E sup_(s<=t) |integral_0^s (A_epsilon-A) dot dV|²
       <=4 ||grad_x U_epsilon-grad_x U||_infinity²
                          E trace[V]_t ->0.          (ADS2.2)

Consequently K_epsilon converges uniformly in probability to

    K=S-S_0-integral A dot dV.

Extract a subsequence converging uniformly almost surely. A uniform
limit of continuous nondecreasing functions is continuous and
nondecreasing. The right-hand expression is finite and cadlag, so this
identifies one continuous finite increasing version of K. Localization
and uniqueness patch these versions consistently. The stochastic
integral has mean zero under the retained L2 bounds, proving ADS1.2.

This argument uses only the smooth semimartingale identity and uniform
first-derivative convergence. It does not assume a chain rule for the
rough Hessian of U along the random path.

## ADS3. Actual bounded-jump stable scope

For an increment-even actual kernel retaining jumps with |w|<R and
stable upper bound Lambda |w|^(-d-sigma),

    E trace[V]_(t∧tau)
       <= C(d,sigma) Lambda t R^(2-sigma),            (ADS3.1)

apart from any separately specified initial square moment. The even
truncation has zero compensator drift, so the retained V is a true
square-integrable martingale on finite intervals after the standard
localization. At a velocity-exit jump, the overshoot is at most R;
enlarge the retained velocity bound by R when bounding S_epsilon.
Position is continuous, so a spacetime exit causes no spatial overshoot.

Thus ADS applies for all sigma in (0,2), including sigma>=1 where the
small-jump total variation need not be finite. If sigma<1, BVD additionally
gives finite expected total variation of S from finite expected TV(V).
The present all-order statement is instead a semimartingale decomposition
into the actual stochastic integral and a continuous increasing term.

For a one-dimensional actual call potential satisfying ACP, A=U_x lies
in [0,1]. The identity retains exactly this predictable multiplier of
the actual martingale, and hence its martingale cancellation; no
replacement velocity law is used.

## ADS4. What remains unpaid

In a formal whole-graph Airy representation, the ordinary Hessian kills
the direction `(1,b)`. This does not identify the weak limit of the
positive integrals K_epsilon with the integral of that ordinary zero
quadratic expression. A concentration/trace defect can survive.
ADS proves that this remaining scalar defect has continuous increasing
paths; it does not prove K=0.

Furthermore `S=U_t+V dot grad_x U` controls only the directional scalar.
It supplies neither separate BV bounds for U_t and grad_x U along the
path nor constancy of U_t along a normal-current curve. Therefore the
MTL finite tangential lift and the full spatial-label contradiction
remain unresolved. Even an eventual proof of K=0 would require a
separate argument connecting this actual-path identity to those source
and level-preservation obligations.
